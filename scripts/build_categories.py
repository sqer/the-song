"""Build public/data/categories.json with verified iTunes 30s previews & Wikimedia MP3 anthems.

Strictly respects Apple's 20 req/min rate limit (~3.25s spacing) so we NEVER hit 403 walls:
  Phase A: Batch-resolve all Wikimedia Commons national anthems in ONE API call (iOS-safe MP3).
  Phase B: Fetch curated `limit=200` iTunes track pools (~4,000-5,000 tracks in ~80s).
  Phase C: Match catalog items against the local pool (0 API calls!).
  Phase D: Top up any category with <18 cards using targeted iTunes queries (3.25s pacing).
"""
from __future__ import annotations

import json
import re
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from catalog_data import CATEGORIES

ROOT = Path(__file__).resolve().parent.parent
CACHE_PATH = ROOT / "scripts" / ".cache_audio.json"
OUT_PATH = ROOT / "public" / "data" / "categories.json"

USER_AGENT = "TheSongAppBuilder/1.2 (https://github.com/sqer/the-song)"
ITUNES_MIN_INTERVAL = 3.25  # Apple iTunes Search API allows ~20 req/min -> 3.25s stays safely under!
_last_itunes_ts = 0.0

# Curated high-yield `limit=200` seed queries (26 seeds -> up to 5,200 tracks!)
POOL_SEEDS: list[tuple[str, str]] = [
    ("John Williams", "US"),
    ("Hans Zimmer", "US"),
    ("Movie Soundtracks Greatest Hits", "US"),
    ("Film Music Classics", "US"),
    ("Disney Greatest Hits", "US"),
    ("Disney Pixar DreamWorks Soundtrack", "US"),
    ("Disney Polska", "PL"),
    ("Bajki Piosenki Dla Dzieci", "PL"),
    ("TV Theme Songs Greatest", "US"),
    ("Video Game Soundtrack", "US"),
    ("Anime Opening Hits", "US"),
    ("Joe Hisaishi", "US"),
    ("Classical Music Greatest Hits", "US"),
    ("Beethoven Mozart Chopin Vivaldi", "US"),
    ("Tchaikovsky Bach Strauss Wagner", "US"),
    ("Polski Rock Klasyki", "PL"),
    ("Polskie Przeboje Hity", "PL"),
    ("Polski Rap Hip Hop", "PL"),
    ("Disco Polo Hity", "PL"),
    ("Akcent Boys Weekend Bayer Full", "PL"),
    ("Kolędy Polskie", "PL"),
    ("Kolędy i pastorałki", "PL"),
    ("Anna Jantar Czerwone Gitary Skaldowie", "PL"),
    ("Polskie Przeboje Lat 60 70", "PL"),
    ("Pop Greatest Hits", "US"),
    ("80s Greatest Hits", "US"),
    ("90s Greatest Hits", "US"),
    ("2000s Greatest Hits", "US"),
    ("Classic Rock Greatest Hits", "US"),
    ("Eurovision Song Contest", "PL"),
    ("Christmas Greatest Hits", "US"),
    ("EDM Dance Party Hits", "US"),
]

BAD_WORDS = (
    "karaoke",
    "tribute",
    "ringtone",
    "8-bit",
    "lullaby",
    "in the style of",
    "originally performed",
    "cover version",
    "music box",
    "workout remix",
    "instrumental cover",
)


def log(msg: str) -> None:
    print(msg, flush=True)


def slugify(text: str) -> str:
    norm = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    norm = re.sub(r"[^a-zA-Z0-9]+", "-", norm).strip("-").lower()
    return norm or "item"


def normalize_text(text: str) -> str:
    s = unicodedata.normalize("NFKD", text.lower())
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", s).strip()


def load_cache() -> dict:
    if CACHE_PATH.exists():
        try:
            return json.loads(CACHE_PATH.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def save_cache(cache: dict) -> None:
    CACHE_PATH.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")


def wait_itunes_slot() -> None:
    global _last_itunes_ts
    now = time.monotonic()
    elapsed = now - _last_itunes_ts
    if _last_itunes_ts > 0 and elapsed < ITUNES_MIN_INTERVAL:
        time.sleep(ITUNES_MIN_INTERVAL - elapsed)
    _last_itunes_ts = time.monotonic()


def http_json(url: str, timeout: float = 12.0) -> tuple[dict | None, bool]:
    """Returns (json_data, rate_limited)."""
    is_itunes = "itunes.apple.com" in url
    headers = {"User-Agent": USER_AGENT} if ("wikimedia.org" in url or "wikipedia.org" in url) else {}
    req = urllib.request.Request(url, headers=headers)

    for attempt in range(2):
        if is_itunes:
            wait_itunes_slot()
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8")), False
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                log(f"    [RATE {e.code}] waiting 62s for full window reset...")
                time.sleep(62.0)
                continue
            if e.code in (500, 502, 503):
                time.sleep(2.5)
                continue
            return None, False
        except Exception as ex:
            log(f"    [ERR] {ex}")
            time.sleep(1.5)
    return None, True


def http_head_ok(url: str, timeout: float = 6.0) -> bool:
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return 200 <= resp.status < 300
    except Exception:
        return False


def batch_resolve_wikimedia_mp3(filenames: list[str], cache: dict) -> dict[str, str | None]:
    """Resolve up to 50 Wikimedia Commons audio files to iOS-safe MP3 URLs in ONE API call."""
    missing = [f for f in filenames if f"wiki:{f}" not in cache]
    if missing:
        log(f"[Phase A] Resolving {len(missing)} national anthems via Wikimedia Commons batch API...")
        for start in range(0, len(missing), 40):
            batch = missing[start : start + 40]
            titles = "|".join(f"File:{f}" for f in batch)
            params = urllib.parse.urlencode({
                "action": "query",
                "titles": titles,
                "prop": "videoinfo",
                "viprop": "url|derivatives",
                "format": "json",
            })
            data, _ = http_json(f"https://commons.wikimedia.org/w/api.php?{params}")
            title_map: dict[str, str] = {}
            if data and "query" in data:
                norm_to_orig: dict[str, str] = {}
                for n in data["query"].get("normalized") or []:
                    norm_to_orig[n["to"]] = n["from"]

                for page in (data["query"].get("pages") or {}).values():
                    page_title = page.get("title", "")
                    vinfo = (page.get("videoinfo") or [None])[0]
                    if not vinfo:
                        continue
                    mp3_url = None
                    for deriv in vinfo.get("derivatives") or []:
                        src = deriv.get("src", "")
                        if src.lower().endswith(".mp3"):
                            mp3_url = src if src.startswith("http") else f"https:{src}"
                            break
                    if not mp3_url:
                        direct = vinfo.get("url", "")
                        if direct.lower().endswith(".mp3"):
                            mp3_url = direct
                        elif direct.lower().endswith((".ogg", ".oga", ".wav")):
                            m = re.match(
                                r"^(https://upload\.wikimedia\.org/wikipedia/commons)/([0-9a-f]/[0-9a-f]{2}/(.+))$",
                                direct,
                            )
                            if m:
                                candidate = f"{m.group(1)}/transcoded/{m.group(2)}/{m.group(3)}.mp3"
                                if http_head_ok(candidate):
                                    mp3_url = candidate
                    if mp3_url:
                        orig_title = norm_to_orig.get(page_title, page_title)
                        clean_name = orig_title.replace("File:", "", 1)
                        title_map[clean_name] = mp3_url
                        title_map[page_title.replace("File:", "", 1)] = mp3_url

            for f in batch:
                resolved = title_map.get(f) or title_map.get(f.replace("_", " "))
                cache[f"wiki:{f}"] = resolved
        save_cache(cache)

    resolved_count = sum(1 for f in filenames if cache.get(f"wiki:{f}"))
    log(f"[Phase A] Resolved {resolved_count}/{len(filenames)} Wikimedia MP3 anthems!")
    return {f: cache.get(f"wiki:{f}") for f in filenames}


def fetch_itunes_search(term: str, country: str, limit: int, cache: dict, cache_prefix: str) -> list[dict] | None:
    ck = f"{cache_prefix}:{country}:{term}"
    if ck in cache and isinstance(cache[ck], list) and len(cache[ck]) > 0:
        return cache[ck]

    params = urllib.parse.urlencode({
        "term": term,
        "country": country,
        "media": "music",
        "entity": "song",
        "limit": limit,
    })
    data, rate_limited = http_json(f"https://itunes.apple.com/search?{params}")
    if rate_limited or data is None:
        return None
    results = data.get("results") or []
    compact = [
        {
            "trackId": r.get("trackId"),
            "trackName": r.get("trackName", ""),
            "artistName": r.get("artistName", ""),
            "collectionName": r.get("collectionName", ""),
            "previewUrl": r.get("previewUrl", ""),
            "artworkUrl100": r.get("artworkUrl100", ""),
            "kind": r.get("kind", ""),
        }
        for r in results
        if r.get("previewUrl")
    ]
    if compact:
        cache[ck] = compact
    return compact


def score_track(track: dict, query: str, match_tokens: list[str] | None, strict_pool: bool = False) -> float:
    if not track.get("previewUrl"):
        return -9999.0
    raw_hay = " ".join([
        str(track.get("artistName", "")),
        str(track.get("trackName", "")),
        str(track.get("collectionName", "")),
    ])
    hay_l = raw_hay.lower()
    hay_n = normalize_text(raw_hay)
    q_l = query.lower()
    q_n = normalize_text(query)

    s = 0.0
    if match_tokens:
        hits = 0
        for tok in match_tokens:
            tl = tok.lower()
            tn = normalize_text(tok)
            if tl in hay_l or (tn and tn in hay_n):
                hits += 1
        if hits == 0:
            return -5000.0
        s += hits * 18.0

    q_words = [
        w for w in re.split(r"[^a-z0-9]+", q_n)
        if len(w) >= 3 and w not in ("the", "and", "from", "with", "for", "main", "theme")
    ]
    if q_words:
        word_hits = sum(1 for w in q_words if w in hay_n)
        ratio = word_hits / len(q_words)
        if strict_pool and ratio < 0.48:
            return -5000.0
        s += word_hits * 5.0 + ratio * 20.0

    for bw in BAD_WORDS:
        if bw in hay_l and bw not in q_l:
            s -= 60.0

    if track.get("kind") == "song":
        s += 2.0
    return s


def pick_best(candidates: list[dict], query: str, match_tokens: list[str] | None, strict_pool: bool = False) -> dict | None:
    if not candidates:
        return None
    best = None
    best_score = -1000.0
    for tr in candidates:
        sc = score_track(tr, query, match_tokens, strict_pool=strict_pool)
        if sc > best_score:
            best_score = sc
            best = tr
    if best is None or best_score < (24.0 if strict_pool else 5.0):
        return None
    return best


def upgrade_artwork(url: str | None) -> str | None:
    if not url:
        return None
    return re.sub(r"/\d+x\d+bb\.", "/400x400bb.", url)


def build() -> None:
    cache = load_cache()

    # Phase A: Resolve all Wikimedia audio files (anthems, sounds, jingles) in ONE fast batch!
    wiki_files = []
    wiki_pages = []
    for cat in CATEGORIES:
        for item in cat["items"]:
            if item.get("wiki"):
                wiki_files.append(item["wiki"])
            if item.get("wikiPage"):
                wiki_pages.append(item["wikiPage"])
    wiki_map = batch_resolve_wikimedia_mp3(wiki_files, cache)

    # Batch-fetch Wikipedia thumbnail images for wiki_audio categories (e.g. animal photos on reveal!)
    wiki_thumbs: dict[str, str] = {}
    missing_pages = [p for p in wiki_pages if f"wikithumb:{p}" not in cache]
    if missing_pages:
        log(f"[Phase A2] Fetching {len(missing_pages)} Wikipedia thumbnails for reveal artwork...")
        for start in range(0, len(missing_pages), 40):
            batch = missing_pages[start : start + 40]
            params = urllib.parse.urlencode({
                "action": "query",
                "titles": "|".join(batch),
                "prop": "pageimages",
                "pithumbsize": 400,
                "redirects": 1,
                "format": "json",
            })
            data, _ = http_json(f"https://en.wikipedia.org/w/api.php?{params}")
            if data and "query" in data:
                norm_map = {n["to"]: n["from"] for n in (data["query"].get("normalized") or [])}
                redir_map = {r["to"]: r["from"] for r in (data["query"].get("redirects") or [])}
                for page in (data["query"].get("pages") or {}).values():
                    src = (page.get("thumbnail") or {}).get("source")
                    if not src:
                        continue
                    t = page.get("title", "")
                    keys = {t, t.replace(" ", "_")}
                    if t in redir_map:
                        keys.add(redir_map[t])
                        keys.add(redir_map[t].replace(" ", "_"))
                    for k in list(keys):
                        if k in norm_map:
                            keys.add(norm_map[k])
                    for k in keys:
                        cache[f"wikithumb:{k}"] = src
        save_cache(cache)
    for p in wiki_pages:
        thumb = cache.get(f"wikithumb:{p}") or cache.get(f"wikithumb:{p.replace('_', ' ')}")
        if thumb:
            wiki_thumbs[p] = thumb

    # Phase B: Build broad iTunes track pool
    log(f"[Phase B] Warming broad iTunes pool ({len(POOL_SEEDS)} seeds, 3.25s spacing)...")
    pool_by_id: dict[int, dict] = {}
    for k, v in cache.items():
        if (k.startswith("itunes:") or k.startswith("pool:")) and isinstance(v, list):
            for r in v:
                tid = r.get("trackId")
                if tid and r.get("previewUrl"):
                    pool_by_id[tid] = r

    for i, (term, country) in enumerate(POOL_SEEDS, 1):
        ck = f"pool:{country}:{term}"
        if ck in cache and isinstance(cache[ck], list) and len(cache[ck]) > 0:
            rows = cache[ck]
            log(f"  [{i}/{len(POOL_SEEDS)}] cached '{term}' ({len(rows)} tracks)")
        else:
            rows = fetch_itunes_search(term, country, 200, cache, "pool")
            log(f"  [{i}/{len(POOL_SEEDS)}] fetched '{term}' -> {len(rows or [])} tracks")
            save_cache(cache)
        if rows:
            for r in rows:
                tid = r.get("trackId")
                if tid and r.get("previewUrl"):
                    pool_by_id[tid] = r

    pool_tracks = list(pool_by_id.values())
    log(f"[Phase B] Local track pool ready: {len(pool_tracks)} unique tracks!")

    # Phase C: First pass — match everything from cache + pool (0 live API calls!)
    cat_results: list[tuple[dict, list[dict], list[tuple[int, dict]]]] = []
    for cat in CATEGORIES:
        cat_id = cat["id"]
        cat_type = cat.get("type")
        is_anthem = cat_type == "anthems"
        is_wiki_audio = cat_type == "wiki_audio"
        cards: list[dict] = []
        misses: list[tuple[int, dict]] = []
        seen_audio: set[str] = set()
        seen_answers: set[str] = set()

        for idx, item in enumerate(cat["items"]):
            ans = item["answer"]
            ans_key = ans.strip().lower()
            if ans_key in seen_answers:
                continue

            card_id = f"{cat_id}-{idx}-{slugify(ans)}"
            audio_url = None
            artwork_url = None
            itunes_track_id = None
            subtitle = item.get("subtitle")

            if is_anthem or is_wiki_audio or item.get("wiki"):
                iso = item.get("iso", "")
                if iso:
                    artwork_url = f"https://flagcdn.com/w320/{iso.lower()}.png"
                elif item.get("wikiPage") and item["wikiPage"] in wiki_thumbs:
                    artwork_url = wiki_thumbs[item["wikiPage"]]
                wiki_file = item.get("wiki")
                if wiki_file:
                    audio_url = wiki_map.get(wiki_file)
            else:
                query = item["query"]
                match_tokens = item.get("match")
                # Check exact cached search first
                country = item.get("country", "PL")
                cached_rows = cache.get(f"itunes:{country}:{query}") or cache.get(f"itunes:US:{query}")
                track = pick_best(cached_rows, query, match_tokens, strict_pool=False) if cached_rows else None
                if not track:
                    track = pick_best(pool_tracks, query, match_tokens, strict_pool=True)
                if track:
                    audio_url = track["previewUrl"]
                    itunes_track_id = track.get("trackId")
                    artwork_url = upgrade_artwork(track.get("artworkUrl100"))
                    if not subtitle:
                        artist = track.get("artistName", "").strip()
                        title = track.get("trackName", "").strip()
                        subtitle = f"{artist} — {title}" if artist and title else (title or artist)

            if audio_url and audio_url not in seen_audio:
                seen_audio.add(audio_url)
                seen_answers.add(ans_key)
                card: dict = {"id": card_id, "answer": ans, "audioUrl": audio_url}
                if item.get("aliases"):
                    card["aliases"] = item["aliases"]
                if subtitle:
                    card["subtitle"] = subtitle
                if artwork_url:
                    card["artworkUrl"] = artwork_url
                if itunes_track_id:
                    card["itunesTrackId"] = itunes_track_id
                cards.append(card)
            else:
                misses.append((idx, item))

        cat_results.append((cat, cards, misses))
        log(f"  [Pool] {cat['icon']} {cat['name']}: {len(cards)}/{len(cat['items'])} matched (misses={len(misses)})")

    # Phase D: Top up categories with < 16 cards via targeted iTunes queries (capped to stay fast)
    import sys
    MIN_CARDS_TARGET = 16
    MAX_LIVE_TOPUP = 0 if "--no-topup" in sys.argv else 30
    only_cats = None
    for arg in sys.argv[1:]:
        if arg.startswith("--topup="):
            only_cats = set(arg.split("=", 1)[1].split(","))
    live_used = 0
    log(f"\n[Phase D] Topping up categories below {MIN_CARDS_TARGET} cards (budget={MAX_LIVE_TOPUP} queries)...")

    for cat, cards, misses in cat_results:
        if only_cats and cat["id"] not in only_cats:
            continue
        if len(cards) >= MIN_CARDS_TARGET or not misses or live_used >= MAX_LIVE_TOPUP:
            continue
        cat_id = cat["id"]
        is_anthem = cat.get("type") == "anthems"
        seen_audio = {c["audioUrl"] for c in cards}

        for idx, item in misses:
            if len(cards) >= MIN_CARDS_TARGET or live_used >= MAX_LIVE_TOPUP:
                break
            ans = item["answer"]
            query = item.get("query")
            if not query:
                continue
            country = "US" if is_anthem else item.get("country", "PL")
            rows = fetch_itunes_search(query, country, 8, cache, "itunes")
            live_used += 1
            if live_used % 5 == 0:
                save_cache(cache)

            tokens = ["anthem"] if is_anthem else item.get("match")
            track = pick_best(rows or [], query, tokens, strict_pool=False)
            if not track or track["previewUrl"] in seen_audio:
                continue

            seen_audio.add(track["previewUrl"])
            card_id = f"{cat_id}-{idx}-{slugify(ans)}"
            artwork_url = (
                f"https://flagcdn.com/w320/{item['iso'].lower()}.png"
                if is_anthem and item.get("iso")
                else upgrade_artwork(track.get("artworkUrl100"))
            )
            subtitle = item.get("subtitle")
            if not subtitle:
                artist = track.get("artistName", "").strip()
                title = track.get("trackName", "").strip()
                subtitle = f"{artist} — {title}" if artist and title else (title or artist)

            card = {
                "id": card_id,
                "answer": ans,
                "audioUrl": track["previewUrl"],
                "itunesTrackId": track.get("trackId"),
            }
            if item.get("aliases"):
                card["aliases"] = item["aliases"]
            if subtitle:
                card["subtitle"] = subtitle
            if artwork_url:
                card["artworkUrl"] = artwork_url
            cards.append(card)

        log(f"  [TopUp] {cat['icon']} {cat['name']}: now {len(cards)} cards (live_used={live_used})")

    save_cache(cache)

    built_categories = []
    total_cards = 0
    for cat, cards, _ in cat_results:
        if cards:
            built_categories.append({
                "id": cat["id"],
                "name": cat["name"],
                "description": cat["description"],
                "guessPrompt": cat["guessPrompt"],
                "icon": cat["icon"],
                "group": cat["group"],
                "cards": cards,
            })
            total_cards += len(cards)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(
        json.dumps(built_categories, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    log(f"\nDONE! {len(built_categories)} categories, {total_cards} cards written to {OUT_PATH}.")


if __name__ == "__main__":
    build()
