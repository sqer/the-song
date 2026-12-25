import { ChangeEvent, useEffect, useRef, useState } from 'react';
import {
  Download,
  FileAudio,
  Loader2,
  Play,
  Plus,
  Search,
  Square,
  Trash2,
  Upload,
  X,
} from 'lucide-react';
import { Category, SongCard } from '../types/game';
import { ItunesSearchResult, searchItunesTracks } from '../utils/preload';

interface CustomCategoryModalProps {
  initialCategory?: Category | null;
  onSave: (category: Category) => void;
  onClose: () => void;
}

function readAudioFileAsDataUrl(file: File): Promise<string> {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(reader.result as string);
    reader.onerror = reject;
    reader.readAsDataURL(file);
  });
}

export function CustomCategoryModal({
  initialCategory,
  onSave,
  onClose,
}: CustomCategoryModalProps) {
  const [name, setName] = useState(initialCategory?.name ?? '');
  const [icon, setIcon] = useState(initialCategory?.icon ?? '🎵');
  const [guessPrompt, setGuessPrompt] = useState(
    initialCategory?.guessPrompt ?? 'Podaj wykonawcę / tytuł'
  );
  const [description, setDescription] = useState(
    initialCategory?.description ?? 'Własna kategoria muzyczna'
  );
  const [cards, setCards] = useState<SongCard[]>(initialCategory?.cards ?? []);

  // iTunes live search state
  const [itunesQuery, setItunesQuery] = useState('');
  const [itunesResults, setItunesResults] = useState<ItunesSearchResult[]>([]);
  const [searchingItunes, setSearchingItunes] = useState(false);

  // Manual URL form
  const [newAnswer, setNewAnswer] = useState('');
  const [newAliases, setNewAliases] = useState('');
  const [newUrl, setNewUrl] = useState('');
  const [error, setError] = useState('');

  // Local preview audio player inside modal
  const previewAudioRef = useRef<HTMLAudioElement | null>(null);
  const [playingUrl, setPlayingUrl] = useState<string | null>(null);

  useEffect(() => {
    return () => {
      previewAudioRef.current?.pause();
    };
  }, []);

  const togglePreview = (url: string) => {
    if (!previewAudioRef.current) {
      previewAudioRef.current = new Audio();
      previewAudioRef.current.onended = () => setPlayingUrl(null);
    }
    const audio = previewAudioRef.current;
    if (playingUrl === url && !audio.paused) {
      audio.pause();
      setPlayingUrl(null);
      return;
    }
    audio.src = url;
    audio.currentTime = 0;
    audio.play().catch(() => {});
    setPlayingUrl(url);
  };

  const handleSearchItunes = async () => {
    const q = itunesQuery.trim();
    if (!q) return;
    setSearchingItunes(true);
    setError('');
    try {
      const results = await searchItunesTracks(q, 'PL', 8);
      setItunesResults(results);
      if (results.length === 0) {
        setError('Brak wyników w iTunes dla tej frazy.');
      }
    } catch {
      setError('Nie udało się połączyć z iTunes Search API.');
    } finally {
      setSearchingItunes(false);
    }
  };

  const addFromItunes = (track: ItunesSearchResult) => {
    setCards((prev) => [
      ...prev,
      {
        id: `c-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
        answer: track.artistName || track.trackName,
        subtitle: `${track.artistName} — ${track.trackName}`,
        audioUrl: track.previewUrl,
        itunesTrackId: track.trackId,
        artworkUrl: track.artworkUrl,
      },
    ]);
  };

  const addSingleCard = () => {
    const ans = newAnswer.trim();
    const url = newUrl.trim();
    if (!ans) {
      setError('Podaj odpowiedź dla utworu.');
      return;
    }
    if (!url) {
      setError('Wklej link do pliku audio (MP3/M4A) lub dodaj z iTunes / dysku.');
      return;
    }
    setError('');
    const aliases = newAliases
      .split(',')
      .map((s) => s.trim())
      .filter(Boolean);
    setCards((prev) => [
      ...prev,
      {
        id: `c-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
        answer: ans,
        aliases: aliases.length > 0 ? aliases : undefined,
        audioUrl: url,
      },
    ]);
    setNewAnswer('');
    setNewAliases('');
    setNewUrl('');
  };

  const handleBulkAudioFiles = async (e: ChangeEvent<HTMLInputElement>) => {
    const files = e.target.files;
    if (!files || files.length === 0) return;
    setError('');
    const added: SongCard[] = [];
    for (const file of Array.from(files)) {
      if (file.size > 12 * 1024 * 1024) {
        setError(`Plik "${file.name}" przekracza 12 MB — przytnij go do krótszego fragmentu.`);
        continue;
      }
      try {
        const dataUrl = await readAudioFileAsDataUrl(file);
        const cleanName = file.name.replace(/\.[^/.]+$/, '').replace(/[_-]+/g, ' ').trim();
        added.push({
          id: `c-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
          answer: cleanName || 'Utwór',
          subtitle: file.name,
          audioUrl: dataUrl,
        });
      } catch {
        // skip unreadable file
      }
    }
    setCards((prev) => [...prev, ...added]);
    e.target.value = '';
  };

  const handleImportJson = async (e: ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    try {
      const text = await file.text();
      const parsed = JSON.parse(text) as Partial<Category>;
      if (parsed.name) setName(parsed.name);
      if (parsed.icon) setIcon(parsed.icon);
      if (parsed.guessPrompt) setGuessPrompt(parsed.guessPrompt);
      if (parsed.description) setDescription(parsed.description);
      if (Array.isArray(parsed.cards)) {
        setCards(
          parsed.cards.map((c, idx) => ({
            id: c.id || `imp-${Date.now()}-${idx}`,
            answer: c.answer || 'Utwór',
            aliases: c.aliases,
            subtitle: c.subtitle,
            audioUrl: c.audioUrl || '',
            itunesTrackId: c.itunesTrackId,
            artworkUrl: c.artworkUrl,
            startOffsetSec: c.startOffsetSec,
          }))
        );
      }
      setError('');
    } catch {
      setError('Nie udało się wczytać pliku JSON.');
    }
    e.target.value = '';
  };

  const handleExportJson = () => {
    const payload: Category = {
      id: initialCategory?.id ?? `custom-${Date.now()}`,
      name: name.trim() || 'Własna kategoria',
      icon: icon.trim() || '🎵',
      guessPrompt: guessPrompt.trim() || 'Podaj odpowiedź',
      description: description.trim() || 'Własna kategoria muzyczna',
      isCustom: true,
      cards,
    };
    const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${payload.name.toLowerCase().replace(/[^a-z0-9ąćęłńóśźż]+/gi, '-')}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const handleSave = () => {
    if (!name.trim()) {
      setError('Podaj nazwę kategorii.');
      return;
    }
    if (cards.length < 3) {
      setError('Dodaj przynajmniej 3 utwory do kategorii.');
      return;
    }
    previewAudioRef.current?.pause();
    onSave({
      id: initialCategory?.id ?? `custom-${Date.now()}`,
      name: name.trim(),
      icon: icon.trim() || '🎵',
      guessPrompt: guessPrompt.trim() || 'Podaj odpowiedź',
      description: description.trim() || 'Własna kategoria muzyczna',
      isCustom: true,
      cards,
    });
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/85 p-3 sm:p-5 backdrop-blur-md">
      <div className="flex max-h-[92dvh] w-full max-w-2xl flex-col overflow-hidden rounded-3xl border border-slate-700 bg-slate-900 shadow-2xl">
        {/* Header */}
        <div className="flex items-center justify-between border-b border-slate-800 px-5 py-4">
          <h2 className="text-lg font-black text-white">
            {initialCategory ? 'Edytuj kategorię muzyczną' : 'Nowa własna kategoria'}
          </h2>
          <div className="flex items-center gap-2">
            <label className="flex cursor-pointer items-center gap-1 rounded-xl border border-slate-700 bg-slate-800 px-2.5 py-1.5 text-xs font-bold text-slate-200 hover:bg-slate-700">
              <Upload className="h-3.5 w-3.5" />
              Import JSON
              <input type="file" accept=".json" onChange={handleImportJson} className="hidden" />
            </label>
            {cards.length > 0 && (
              <button
                type="button"
                onClick={handleExportJson}
                className="flex items-center gap-1 rounded-xl border border-slate-700 bg-slate-800 px-2.5 py-1.5 text-xs font-bold text-slate-200 hover:bg-slate-700"
              >
                <Download className="h-3.5 w-3.5" />
                Eksport
              </button>
            )}
            <button
              type="button"
              onClick={() => {
                previewAudioRef.current?.pause();
                onClose();
              }}
              className="rounded-xl p-1.5 text-slate-400 hover:bg-slate-800 hover:text-white"
            >
              <X className="h-5 w-5" />
            </button>
          </div>
        </div>

        {/* Body */}
        <div className="flex-1 space-y-4 overflow-y-auto p-5">
          {error && (
            <div className="rounded-xl border border-red-500/40 bg-red-950/50 px-3.5 py-2.5 text-xs font-bold text-red-300">
              {error}
            </div>
          )}

          <div className="grid grid-cols-[72px_1fr] gap-3">
            <div>
              <label className="text-[11px] font-bold text-slate-400 uppercase">Ikona</label>
              <input
                type="text"
                value={icon}
                onChange={(e) => setIcon(e.target.value)}
                maxLength={4}
                className="mt-1 w-full rounded-xl border border-slate-700 bg-slate-950 px-3 py-2 text-center text-xl text-white"
              />
            </div>
            <div>
              <label className="text-[11px] font-bold text-slate-400 uppercase">
                Nazwa kategorii
              </label>
              <input
                type="text"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="np. Ulubione soundtracks, Polskie wesela..."
                className="mt-1 w-full rounded-xl border border-slate-700 bg-slate-950 px-3.5 py-2.5 text-sm font-bold text-white outline-none focus:border-cyan-400"
              />
            </div>
          </div>

          <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
            <div>
              <label className="text-[11px] font-bold text-slate-400 uppercase">
                Co odgadują gracze?
              </label>
              <input
                type="text"
                value={guessPrompt}
                onChange={(e) => setGuessPrompt(e.target.value)}
                placeholder="np. Podaj tytuł filmu / Podaj wykonawcę"
                className="mt-1 w-full rounded-xl border border-slate-700 bg-slate-950 px-3.5 py-2 text-sm text-cyan-200 outline-none focus:border-cyan-400"
              />
            </div>
            <div>
              <label className="text-[11px] font-bold text-slate-400 uppercase">Opis</label>
              <input
                type="text"
                value={description}
                onChange={(e) => setDescription(e.target.value)}
                className="mt-1 w-full rounded-xl border border-slate-700 bg-slate-950 px-3.5 py-2 text-sm text-slate-200 outline-none focus:border-cyan-400"
              />
            </div>
          </div>

          {/* Search & add directly from iTunes */}
          <div className="rounded-2xl border border-indigo-500/40 bg-indigo-950/20 p-3.5 space-y-2.5">
            <div className="text-xs font-extrabold text-indigo-200">
              Wyszukaj piosenkę w iTunes (30s podgląd jednym kliknięciem)
            </div>
            <div className="flex gap-2">
              <div className="relative flex-1">
                <Search className="pointer-events-none absolute top-1/2 left-3 h-3.5 w-3.5 -translate-y-1/2 text-slate-500" />
                <input
                  type="text"
                  value={itunesQuery}
                  onChange={(e) => setItunesQuery(e.target.value)}
                  onKeyDown={(e) => {
                    if (e.key === 'Enter') {
                      e.preventDefault();
                      void handleSearchItunes();
                    }
                  }}
                  placeholder="np. Hans Zimmer Interstellar, sanah, Queen..."
                  className="w-full rounded-xl border border-slate-700 bg-slate-950 py-2 pr-3 pl-8 text-xs text-white outline-none focus:border-indigo-400"
                />
              </div>
              <button
                type="button"
                onClick={() => void handleSearchItunes()}
                disabled={searchingItunes}
                className="flex items-center gap-1.5 rounded-xl bg-indigo-500 px-3.5 py-2 text-xs font-extrabold text-white hover:bg-indigo-400 disabled:opacity-50"
              >
                {searchingItunes ? (
                  <Loader2 className="h-3.5 w-3.5 animate-spin" />
                ) : (
                  <Search className="h-3.5 w-3.5" />
                )}
                Szukaj
              </button>
            </div>

            {itunesResults.length > 0 && (
              <div className="max-h-44 space-y-1.5 overflow-y-auto pr-1">
                {itunesResults.map((track) => {
                  const isPlayingThis = playingUrl === track.previewUrl;
                  return (
                    <div
                      key={track.trackId}
                      className="flex items-center gap-2 rounded-xl border border-slate-800 bg-slate-950/80 p-1.5"
                    >
                      <button
                        type="button"
                        onClick={() => togglePreview(track.previewUrl)}
                        className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-slate-800 text-cyan-300 hover:bg-slate-700"
                      >
                        {isPlayingThis ? (
                          <Square className="h-3.5 w-3.5 fill-current" />
                        ) : (
                          <Play className="h-3.5 w-3.5 fill-current" />
                        )}
                      </button>
                      <div className="min-w-0 flex-1">
                        <div className="truncate text-xs font-bold text-white">
                          {track.trackName}
                        </div>
                        <div className="truncate text-[10px] text-slate-400">
                          {track.artistName}
                        </div>
                      </div>
                      <button
                        type="button"
                        onClick={() => addFromItunes(track)}
                        className="flex shrink-0 items-center gap-1 rounded-lg bg-emerald-500/90 px-2.5 py-1 text-[11px] font-black text-slate-950 hover:bg-emerald-400"
                      >
                        <Plus className="h-3 w-3" /> Dodaj
                      </button>
                    </div>
                  );
                })}
              </div>
            )}
          </div>

          {/* Add multiple local MP3/audio files from device */}
          <div className="rounded-2xl border border-dashed border-cyan-500/40 bg-cyan-950/20 p-4">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div>
                <div className="text-sm font-bold text-cyan-200">
                  Wgraj własne pliki MP3 / M4A / WAV z dysku
                </div>
                <div className="text-xs text-slate-400">
                  Nazwy plików staną się odpowiedziami (możesz je edytować poniżej). Zapis lokalny w przeglądarce.
                </div>
              </div>
              <label className="flex cursor-pointer items-center gap-2 rounded-xl bg-cyan-500 px-3.5 py-2 text-xs font-extrabold text-slate-950 hover:bg-cyan-400">
                <FileAudio className="h-4 w-4" />
                Wybierz pliki audio
                <input
                  type="file"
                  accept="audio/*"
                  multiple
                  onChange={handleBulkAudioFiles}
                  className="hidden"
                />
              </label>
            </div>
          </div>

          {/* Add by direct URL */}
          <div className="rounded-2xl border border-slate-800 bg-slate-950/60 p-3.5 space-y-2.5">
            <div className="text-xs font-bold text-slate-300">Lub dodaj bezpośredni link URL do audio:</div>
            <div className="grid grid-cols-1 gap-2 sm:grid-cols-2">
              <input
                type="text"
                value={newAnswer}
                onChange={(e) => setNewAnswer(e.target.value)}
                placeholder="Odpowiedź (np. Król Lew)"
                className="rounded-xl border border-slate-700 bg-slate-900 px-3 py-2 text-xs text-white outline-none focus:border-cyan-400"
              />
              <input
                type="text"
                value={newAliases}
                onChange={(e) => setNewAliases(e.target.value)}
                placeholder="Synonimy po przecinku (opcjonalnie)"
                className="rounded-xl border border-slate-700 bg-slate-900 px-3 py-2 text-xs text-white outline-none focus:border-cyan-400"
              />
            </div>
            <div className="flex gap-2">
              <input
                type="url"
                value={newUrl}
                onChange={(e) => setNewUrl(e.target.value)}
                placeholder="https://.../utwor.mp3"
                className="flex-1 rounded-xl border border-slate-700 bg-slate-900 px-3 py-2 text-xs text-white outline-none focus:border-cyan-400"
              />
              <button
                type="button"
                onClick={addSingleCard}
                className="flex items-center gap-1 rounded-xl bg-indigo-500 px-3.5 py-2 text-xs font-extrabold text-white hover:bg-indigo-400"
              >
                <Plus className="h-4 w-4" /> Dodaj
              </button>
            </div>
          </div>

          {/* Cards list */}
          <div>
            <div className="mb-2 text-xs font-bold text-slate-400 uppercase">
              Utwory w kategorii ({cards.length}) — edytuj odpowiedź (to co gracz musi podać)
            </div>
            {cards.length === 0 ? (
              <div className="rounded-xl border border-slate-800 p-4 text-center text-xs text-slate-500">
                Brak dodanych utworów.
              </div>
            ) : (
              <div className="space-y-2">
                {cards.map((card, index) => {
                  const isPlayingThis = playingUrl === card.audioUrl;
                  return (
                    <div
                      key={card.id}
                      className="flex items-center gap-2.5 rounded-xl border border-slate-800 bg-slate-950/70 p-2"
                    >
                      <button
                        type="button"
                        onClick={() => togglePreview(card.audioUrl)}
                        className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-slate-800 text-cyan-300 hover:bg-slate-700"
                      >
                        {isPlayingThis ? (
                          <Square className="h-4 w-4 fill-current" />
                        ) : (
                          <Play className="h-4 w-4 fill-current" />
                        )}
                      </button>
                      <div className="min-w-0 flex-1 space-y-1">
                        <input
                          type="text"
                          value={card.answer}
                          onChange={(e) => {
                            const val = e.target.value;
                            setCards((prev) =>
                              prev.map((c, i) => (i === index ? { ...c, answer: val } : c))
                            );
                          }}
                          className="w-full rounded-lg border border-slate-800 bg-slate-900 px-2.5 py-1.5 text-xs font-bold text-white outline-none focus:border-cyan-400"
                        />
                        {card.subtitle && (
                          <div className="truncate px-1 text-[10px] text-slate-500">
                            {card.subtitle}
                          </div>
                        )}
                      </div>
                      <button
                        type="button"
                        onClick={() => setCards((prev) => prev.filter((_, i) => i !== index))}
                        className="rounded-lg p-1.5 text-slate-400 hover:bg-red-950 hover:text-red-300"
                      >
                        <Trash2 className="h-4 w-4" />
                      </button>
                    </div>
                  );
                })}
              </div>
            )}
          </div>
        </div>

        {/* Footer */}
        <div className="flex items-center justify-end gap-2 border-t border-slate-800 px-5 py-3.5">
          <button
            type="button"
            onClick={() => {
              previewAudioRef.current?.pause();
              onClose();
            }}
            className="rounded-xl border border-slate-700 bg-slate-800 px-4 py-2 text-sm font-bold text-slate-300 hover:bg-slate-700"
          >
            Anuluj
          </button>
          <button
            type="button"
            onClick={handleSave}
            className="rounded-xl bg-cyan-500 px-5 py-2 text-sm font-black text-slate-950 hover:bg-cyan-400"
          >
            Zapisz kategorię
          </button>
        </div>
      </div>
    </div>
  );
}
