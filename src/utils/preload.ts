import { SongCard } from '../types/game';

export function shuffleCards<T>(items: T[]): T[] {
  const copy = [...items];
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

/**
 * Refresh a stale iTunes preview URL dynamically via Apple's free iTunes Lookup API.
 */
export async function refreshItunesPreviewUrl(trackId: number): Promise<string | null> {
  try {
    const res = await fetch(`https://itunes.apple.com/lookup?id=${trackId}&entity=song`);
    if (!res.ok) return null;
    const data = (await res.json()) as { results?: Array<{ previewUrl?: string }> };
    const url = data.results?.[0]?.previewUrl;
    return url || null;
  } catch {
    return null;
  }
}

/**
 * Search iTunes directly from the browser for the Custom Category editor.
 */
export interface ItunesSearchResult {
  trackId: number;
  trackName: string;
  artistName: string;
  collectionName?: string;
  previewUrl: string;
  artworkUrl?: string;
}

export async function searchItunesTracks(
  term: string,
  country = 'PL',
  limit = 10
): Promise<ItunesSearchResult[]> {
  const q = term.trim();
  if (!q) return [];
  const params = new URLSearchParams({
    term: q,
    country,
    media: 'music',
    entity: 'song',
    limit: String(limit),
  });
  const res = await fetch(`https://itunes.apple.com/search?${params.toString()}`);
  if (!res.ok) return [];
  const data = (await res.json()) as {
    results?: Array<{
      trackId?: number;
      trackName?: string;
      artistName?: string;
      collectionName?: string;
      previewUrl?: string;
      artworkUrl100?: string;
    }>;
  };
  return (data.results || [])
    .filter((r) => Boolean(r.previewUrl && r.trackId && r.trackName))
    .map((r) => ({
      trackId: r.trackId!,
      trackName: r.trackName!,
      artistName: r.artistName || '',
      collectionName: r.collectionName,
      previewUrl: r.previewUrl!,
      artworkUrl: r.artworkUrl100?.replace(/\/\d+x\d+bb\./, '/400x400bb.'),
    }));
}

function warmSingleAudio(url: string, timeoutMs: number): Promise<boolean> {
  return new Promise((resolve) => {
    if (!url) {
      resolve(false);
      return;
    }
    if (url.startsWith('data:') || url.startsWith('blob:')) {
      resolve(true);
      return;
    }

    let done = false;
    const audio = new Audio();
    audio.preload = 'metadata';

    const finish = (ok: boolean) => {
      if (done) return;
      done = true;
      window.clearTimeout(timer);
      audio.onloadedmetadata = null;
      audio.oncanplay = null;
      audio.onerror = null;
      audio.src = '';
      resolve(ok);
    };

    const timer = window.setTimeout(() => finish(false), timeoutMs);
    audio.onloadedmetadata = () => finish(true);
    audio.oncanplay = () => finish(true);
    audio.onerror = () => finish(false);
    audio.src = url;
    audio.load();
  });
}

async function preloadBatchWithConcurrency(
  cards: SongCard[],
  concurrency: number,
  timeoutMs: number,
  onEach?: (card: SongCard, ok: boolean) => void,
  isCancelled?: () => boolean
): Promise<Set<string>> {
  const okSet = new Set<string>();
  let cursor = 0;

  const worker = async () => {
    while (cursor < cards.length) {
      if (isCancelled?.()) return;
      const idx = cursor++;
      const card = cards[idx];
      const ok = await warmSingleAudio(card.audioUrl, timeoutMs);
      if (ok) okSet.add(card.id);
      onEach?.(card, ok);
    }
  };

  const workers = Array.from({ length: Math.min(concurrency, cards.length) }, () => worker());
  await Promise.all(workers);
  return okSet;
}

export interface PreloadResult {
  readyCards: SongCard[];
  failedCount: number;
}

/**
 * Fast startup audio preloader:
 * Verifies/warms metadata for the first `initialCount` songs so the duel starts quickly,
 * placing confirmed working tracks first and warming the rest silently in the background.
 */
export async function preloadCategoryAudio(
  cards: SongCard[],
  onProgress: (loaded: number, total: number) => void,
  options?: {
    initialCount?: number;
    concurrency?: number;
    timeoutMs?: number;
    isCancelled?: () => boolean;
  }
): Promise<PreloadResult> {
  const initialCount = Math.min(options?.initialCount ?? 5, cards.length);
  const concurrency = options?.concurrency ?? 3;
  const timeoutMs = options?.timeoutMs ?? 4500;
  const isCancelled = options?.isCancelled;

  if (cards.length === 0) {
    return { readyCards: [], failedCount: 0 };
  }

  const head = cards.slice(0, initialCount);
  const tail = cards.slice(initialCount);

  let settled = 0;
  let failed = 0;
  onProgress(0, head.length);

  const okHead = await preloadBatchWithConcurrency(
    head,
    concurrency,
    timeoutMs,
    (_card, ok) => {
      settled += 1;
      if (!ok) failed += 1;
      if (!isCancelled?.()) onProgress(settled, head.length);
    },
    isCancelled
  );

  const verifiedHead = head.filter((c) => okHead.has(c.id));
  const fallbackHead = head.filter((c) => !okHead.has(c.id));
  const readyCards = [...verifiedHead, ...tail, ...fallbackHead];

  if (tail.length > 0 && !isCancelled?.()) {
    void preloadBatchWithConcurrency(tail.slice(0, 8), 2, timeoutMs, undefined, isCancelled);
  }

  return {
    readyCards: readyCards.length > 0 ? readyCards : cards,
    failedCount: failed,
  };
}

export function formatTime(ms: number): string {
  const clamped = Math.max(0, ms);
  const totalSeconds = Math.ceil(clamped / 1000);
  const mins = Math.floor(totalSeconds / 60);
  const secs = totalSeconds % 60;
  if (mins > 0) {
    return `${mins}:${secs.toString().padStart(2, '0')}`;
  }
  return `0:${secs.toString().padStart(2, '0')}`;
}

export function formatPreciseTime(ms: number): string {
  const clamped = Math.max(0, ms);
  const secs = Math.floor(clamped / 1000);
  const tenths = Math.floor((clamped % 1000) / 100);
  if (clamped < 10000 && clamped > 0) {
    return `${secs}.${tenths}`;
  }
  return `${secs}`;
}

export function formatAudioClock(sec: number): string {
  if (!Number.isFinite(sec) || sec < 0) return '0:00';
  const total = Math.floor(sec);
  const m = Math.floor(total / 60);
  const s = total % 60;
  return `${m}:${s.toString().padStart(2, '0')}`;
}
