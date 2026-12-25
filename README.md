# The Song – Pojedynki Muzyczne (PWA)

Aplikacja webowa (mobile-first + PWA, gotowa pod **GitHub Pages**) inspirowana **The Floor**, przeniesiona do świata muzyki! Zamiast obrazków gracze rywalizują na czas, odgadując krótkie hasła (tytuły filmów, bajek, seriali, gier, państwa po hymnach, kompozytorów, wykonawców i tytuły przebojów) na podstawie 30-sekundowych fragmentów audio.

## Zasady i sterowanie
- **Start:** Zawsze zaczyna **Wyzywający** (lewy zegar), pojedynek toczy się w kategorii **Wyzywanego** (prawy zegar).
- **Krótka odpowiedź:** Każda kategoria jasno określa jedną rzecz do odgadnięcia (np. *Podaj tytuł bajki*, *Podaj państwo*, *Podaj wykonawcę*).
- **Sprawdzenie odpowiedzi (`Spacja` / `Pokaż odpowiedź`):** Natychmiast pauzuje zegar i muzykę, ujawniając prawidłową odpowiedź (z synonimami, okładką/flagą oraz tytułem i wykonawcą utworu).
- **Poprawna (`→` / zielony przycisk):** Brak kary, przełączenie na drugiego gracza i natychmiastowy start kolejnego utworu.
- **Niepoprawna (`←` / czerwony przycisk):** Zamrożenie na **3 sekundy** z wyświetloną odpowiedzią i dalej lecącym zegarem tej samej osoby, a następnie kolejny utwór.
- **PAS (`P` / `↓` / `PPM`):** Natychmiastowe ujawnienie odpowiedzi + 3-sekundowe zamrożenie.
- **Odtwarzanie (`R` / `F`):** `R` = od początku fragmentu, `F` = przeskok o `+5s` dalej.
- **Pauza (`Esc`):** Zatrzymanie zegara i muzyki w dowolnym momencie.

## Własne kategorie
Wbudowany edytor pozwala tworzyć własne kategorie muzyczne na trzy sposoby:
- Wyszukiwanie utworów bezpośrednio z **iTunes Search API** (30s podgląd jednym kliknięciem),
- Wgrywanie własnych plików **MP3 / M4A / WAV** z telefonu lub komputera (zapis lokalny w IndexedDB),
- Dodawanie linków URL oraz import/eksport JSON.

## Uruchomienie lokalne
```bash
npm install
npm run dev
```

## Budowanie bazy kategorii
```bash
python scripts/build_categories.py
```

## Publikacja na GitHub Pages
Aplikacja jest publikowana na gałęzi `gh-pages` (folder `dist/` po `npm run build`).
Adres live: https://sqer.github.io/the-song/
