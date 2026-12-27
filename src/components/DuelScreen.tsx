import { useCallback, useEffect, useRef, useState } from 'react';
import {
  ArrowLeft,
  ArrowRight,
  Check,
  Eye,
  Flag,
  Headphones,
  Music,
  Pause,
  Play,
  RotateCcw,
  SkipForward,
  Square,
  Trophy,
  Volume2,
  VolumeX,
  X,
} from 'lucide-react';
import { Category, GameSettings, PlayerConfig, SongCard } from '../types/game';
import { useDuelEngine } from '../hooks/useDuelEngine';
import { musicPlayer, soundEngine } from '../utils/audio';
import { formatTime, refreshItunesPreviewUrl } from '../utils/preload';
import { PlayerClock } from './PlayerClock';
import { AudioVisualizer } from './AudioVisualizer';

interface DuelScreenProps {
  category: Category;
  players: PlayerConfig;
  settings: GameSettings;
  onToggleSfx: () => void;
  onChangeMusicVolume: (vol: number) => void;
  onExit: (markUsed: boolean) => void;
  onRematch: () => void;
}

export function DuelScreen({
  category,
  players,
  settings,
  onToggleSfx,
  onChangeMusicVolume,
  onExit,
  onRematch,
}: DuelScreenProps) {
  const { state, actions } = useDuelEngine(category, settings);
  const isSolo = settings.gameMode === 'solo';
  const [confirmExitOpen, setConfirmExitOpen] = useState(false);

  // Audio playback state
  const [isAudioPlaying, setIsAudioPlaying] = useState(false);
  const [isBuffering, setIsBuffering] = useState(false);
  const [audioBlocked, setAudioBlocked] = useState(false);
  const [audioError, setAudioError] = useState(false);
  const [audioTime, setAudioTime] = useState(0);
  const [audioDuration, setAudioDuration] = useState(30);
  const [previewPlayingId, setPreviewPlayingId] = useState<string | null>(null);

  const loadedCardIdRef = useRef<string | null>(null);
  const retriedItunesRef = useRef<Set<string>>(new Set());

  const challengerInitialMs = (settings.initialTimeSec + settings.challengerBoostSec) * 1000;
  const challengedInitialMs = (settings.initialTimeSec + settings.challengedBoostSec) * 1000;

  useEffect(() => {
    soundEngine.setEnabled(settings.sfxEnabled);
  }, [settings.sfxEnabled]);

  useEffect(() => {
    musicPlayer.setVolume(settings.musicVolume);
  }, [settings.musicVolume]);

  // Stop music cleanly on unmount
  useEffect(() => {
    return () => {
      const audio = musicPlayer.getElement();
      audio.onerror = null;
      audio.onended = null;
      musicPlayer.stop();
    };
  }, []);

  // Attach listeners to shared HTMLAudioElement
  useEffect(() => {
    const audio = musicPlayer.getElement();

    const onPlay = () => {
      setIsAudioPlaying(true);
      setAudioBlocked(false);
    };
    const onPause = () => setIsAudioPlaying(false);
    const onWaiting = () => setIsBuffering(true);
    const onCanPlay = () => {
      setIsBuffering(false);
      setAudioError(false);
    };
    const onTimeUpdate = () => {
      setAudioTime(audio.currentTime || 0);
      if (Number.isFinite(audio.duration) && audio.duration > 0) {
        setAudioDuration(audio.duration);
      }
    };
    const onLoadedMetadata = () => {
      if (Number.isFinite(audio.duration) && audio.duration > 0) {
        setAudioDuration(audio.duration);
      }
    };

    audio.addEventListener('play', onPlay);
    audio.addEventListener('playing', onCanPlay);
    audio.addEventListener('pause', onPause);
    audio.addEventListener('waiting', onWaiting);
    audio.addEventListener('canplay', onCanPlay);
    audio.addEventListener('timeupdate', onTimeUpdate);
    audio.addEventListener('loadedmetadata', onLoadedMetadata);

    return () => {
      audio.removeEventListener('play', onPlay);
      audio.removeEventListener('playing', onCanPlay);
      audio.removeEventListener('pause', onPause);
      audio.removeEventListener('waiting', onWaiting);
      audio.removeEventListener('canplay', onCanPlay);
      audio.removeEventListener('timeupdate', onTimeUpdate);
      audio.removeEventListener('loadedmetadata', onLoadedMetadata);
    };
  }, []);

  const attemptPlayCard = useCallback(
    async (card: SongCard, resetPosition: boolean) => {
      const audio = musicPlayer.getElement();
      audio.loop = true;
      audio.volume = settings.musicVolume;

      if (loadedCardIdRef.current !== card.id) {
        loadedCardIdRef.current = card.id;
        setAudioError(false);
        setAudioBlocked(false);
        setIsBuffering(true);
        setAudioTime(0);
        setAudioDuration(30);
        audio.src = card.audioUrl;
        audio.load();
      } else if (resetPosition) {
        audio.currentTime = card.startOffsetSec ?? 0;
      }

      const handleError = async () => {
        if (card.itunesTrackId && !retriedItunesRef.current.has(card.id)) {
          retriedItunesRef.current.add(card.id);
          const freshUrl = await refreshItunesPreviewUrl(card.itunesTrackId);
          if (freshUrl && loadedCardIdRef.current === card.id) {
            audio.src = freshUrl;
            audio.load();
            try {
              await audio.play();
              return;
            } catch {
              // fall through
            }
          }
        }
        if (loadedCardIdRef.current === card.id) {
          setIsBuffering(false);
          setIsAudioPlaying(false);
          setAudioError(true);
        }
      };

      audio.onerror = () => {
        void handleError();
      };

      try {
        if (resetPosition && card.startOffsetSec) {
          audio.currentTime = card.startOffsetSec;
        }
        await audio.play();
      } catch (err) {
        const name = err instanceof Error ? err.name : '';
        if (name === 'NotAllowedError') {
          setAudioBlocked(true);
          setIsBuffering(false);
        } else if (name !== 'AbortError') {
          void handleError();
        }
      }
    },
    [settings.musicVolume]
  );

  // Sync audio playback with duel phase & current card
  useEffect(() => {
    const audio = musicPlayer.getElement();

    if (state.phase === 'playing' && state.currentCard) {
      setPreviewPlayingId(null);
      const isNewCard = loadedCardIdRef.current !== state.currentCard.id;
      void attemptPlayCard(state.currentCard, isNewCard);
    } else if (
      state.phase === 'verifying' ||
      state.phase === 'penalty' ||
      state.phase === 'paused' ||
      state.phase === 'finished'
    ) {
      // Pause music cleanly so players can verify / hear buzzer / pause without noise
      audio.pause();
      if (state.phase === 'finished') {
        setPreviewPlayingId(null);
      }
    }
  }, [state.phase, state.currentCard, attemptPlayCard]);

  const handleRestartAudio = useCallback(() => {
    const audio = musicPlayer.getElement();
    if (!state.currentCard) return;
    audio.currentTime = state.currentCard.startOffsetSec ?? 0;
    audio.play().catch(() => {});
  }, [state.currentCard]);

  const handleSkipForward = useCallback(() => {
    const audio = musicPlayer.getElement();
    const dur = Number.isFinite(audio.duration) && audio.duration > 0 ? audio.duration : 30;
    const next = audio.currentTime + 5;
    audio.currentTime = next >= dur - 1 ? 0 : next;
    audio.play().catch(() => {});
  }, []);

  const handleManualPlay = useCallback(() => {
    if (!state.currentCard) return;
    void attemptPlayCard(state.currentCard, false);
  }, [state.currentCard, attemptPlayCard]);

  const toggleVerifyingPreview = useCallback(() => {
    const audio = musicPlayer.getElement();
    if (audio.paused) {
      audio.play().catch(() => {});
    } else {
      audio.pause();
    }
  }, []);

  const toggleSummaryPreview = useCallback(
    (card: SongCard) => {
      const audio = musicPlayer.getElement();
      if (previewPlayingId === card.id && !audio.paused) {
        audio.pause();
        setPreviewPlayingId(null);
        return;
      }
      loadedCardIdRef.current = card.id;
      audio.onerror = null;
      audio.loop = false;
      audio.volume = settings.musicVolume;
      audio.src = card.audioUrl;
      audio.currentTime = card.startOffsetSec ?? 0;
      audio.onended = () => setPreviewPlayingId(null);
      audio.play().catch(() => {});
      setPreviewPlayingId(card.id);
    },
    [previewPlayingId, settings.musicVolume]
  );

  const requestExit = () => {
    if (
      state.phase === 'playing' ||
      state.phase === 'verifying' ||
      state.phase === 'penalty' ||
      state.phase === 'paused'
    ) {
      if (state.phase === 'playing' || state.phase === 'penalty') {
        actions.togglePause();
      }
      setConfirmExitOpen(true);
    } else {
      musicPlayer.stop();
      onExit(false);
    }
  };

  // Keyboard shortcuts for laptop play
  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.repeat) return;
      if (e.target instanceof HTMLInputElement || e.target instanceof HTMLTextAreaElement) return;
      if (confirmExitOpen) {
        if (e.code === 'Escape') {
          e.preventDefault();
          setConfirmExitOpen(false);
        }
        return;
      }

      if (e.code === 'Space') {
        e.preventDefault();
        if (state.phase === 'playing') {
          actions.revealAnswer();
        } else if (isSolo && state.phase === 'verifying') {
          actions.markCorrect();
        } else if (state.phase === 'paused') {
          actions.togglePause();
        }
      } else if (e.code === 'Enter') {
        if (isSolo && state.phase === 'verifying') {
          e.preventDefault();
          actions.markCorrect();
        }
      } else if (e.code === 'ArrowRight') {
        if (state.phase === 'verifying') {
          e.preventDefault();
          actions.markCorrect();
        }
      } else if (e.code === 'ArrowLeft') {
        if (state.phase === 'verifying') {
          e.preventDefault();
          actions.markWrong();
        }
      } else if (
        e.code === 'KeyP' ||
        e.code === 'ArrowDown' ||
        e.code === 'Backspace' ||
        e.code === 'KeyS'
      ) {
        if (state.phase === 'playing') {
          e.preventDefault();
          actions.triggerPass();
        }
      } else if (e.code === 'KeyR') {
        if (state.phase === 'playing') {
          e.preventDefault();
          handleRestartAudio();
        }
      } else if (e.code === 'KeyF') {
        if (state.phase === 'playing') {
          e.preventDefault();
          handleSkipForward();
        }
      } else if (e.code === 'Escape') {
        if (state.phase === 'playing' || state.phase === 'penalty' || state.phase === 'paused') {
          e.preventDefault();
          actions.togglePause();
        }
      }
    };

    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [isSolo, state.phase, actions, confirmExitOpen, handleRestartAudio, handleSkipForward]);

  const activeName =
    state.activePlayer === 'challenger' ? players.challengerName : players.challengedName;

  const penaltyTotalMs = Math.max(1, settings.penaltySec * 1000);
  const penaltyProgress = (state.penaltyRemainingMs / penaltyTotalMs) * 100;
  const penaltySecsDisplay = Math.ceil(state.penaltyRemainingMs / 1000);

  const stageBorder =
    state.feedbackFlash === 'correct'
      ? 'border-emerald-400 shadow-[0_0_40px_rgba(52,211,153,0.45)]'
      : state.feedbackFlash === 'penalty' || state.phase === 'penalty'
        ? 'border-orange-500 shadow-[0_0_36px_rgba(249,115,22,0.38)]'
        : state.phase === 'verifying'
          ? 'border-indigo-400 shadow-[0_0_32px_rgba(129,140,248,0.35)]'
          : state.activePlayer === 'challenger'
            ? 'border-cyan-500/60 shadow-[0_0_32px_rgba(34,211,238,0.18)]'
            : 'border-amber-500/60 shadow-[0_0_32px_rgba(251,191,36,0.18)]';

  // Finished / Summary screen
  if (state.phase === 'finished') {
    const isDraw = state.winner === 'draw';
    const winnerName =
      state.winner === 'challenger'
        ? players.challengerName
        : state.winner === 'challenged'
          ? players.challengedName
          : 'Remis';
    const challengerCorrect = state.history.filter(
      (h) => h.player === 'challenger' && h.outcome === 'correct'
    ).length;
    const challengedCorrect = state.history.filter(
      (h) => h.player === 'challenged' && h.outcome === 'correct'
    ).length;
    const totalPasses = state.history.filter(
      (h) => h.outcome === 'pass' || h.outcome === 'wrong'
    ).length;
    const soloKnown = state.history.filter((h) => h.outcome === 'correct').length;
    const soloMissed = state.history.filter(
      (h) => h.outcome === 'wrong' || h.outcome === 'pass'
    ).length;
    const soloTotal = soloKnown + soloMissed;
    const soloPct = soloTotal > 0 ? Math.round((soloKnown / soloTotal) * 100) : 0;
    const isDeckExhausted = state.finishReason === 'deck_exhausted';
    const timeoutEntry = [...state.history].reverse().find((h) => h.outcome === 'timeout');
    const lastShownCard = timeoutEntry?.card ?? state.currentCard;

    return (
      <div className="floor-grid-bg flex h-[100dvh] flex-col overflow-hidden">
        <div className="mx-auto flex h-full w-full max-w-4xl flex-col p-3.5 sm:p-6">
          <div className="animate-pop-in rounded-3xl border border-amber-400/40 bg-slate-900/90 p-4 sm:p-6 text-center shadow-[0_0_50px_rgba(251,191,36,0.2)]">
            <div className="mx-auto mb-2 flex h-12 w-12 items-center justify-center rounded-2xl bg-amber-500/20 text-amber-300 ring-1 ring-amber-400/40">
              {isSolo ? <Headphones className="h-7 w-7 text-emerald-300" /> : <Trophy className="h-7 w-7" />}
            </div>
            <div className="text-xs font-bold tracking-widest uppercase text-amber-300">
              {isSolo
                ? `Tryb 1 osoby • ${category.name}`
                : isDeckExhausted
                  ? `Koniec utworów w kategorii • ${category.name}`
                  : `Koniec czasu • ${category.name}`}
            </div>
            <h1 className="mt-0.5 text-2xl sm:text-4xl font-black text-white">
              {isSolo
                ? isDeckExhausted
                  ? 'Przeszedłeś całą kategorię!'
                  : 'Podsumowanie sesji'
                : isDraw
                  ? 'Idealny remis!'
                  : `Wygrywa ${winnerName}!`}
            </h1>
            <p className="mt-1 text-xs sm:text-sm text-slate-300">
              {isSolo
                ? `Odsłuchano ${state.history.length} z ${state.totalCards} utworów w tej kategorii.`
                : isDeckExhausted
                  ? 'Wykorzystano wszystkie utwory — decyduje większa liczba pozostałych sekund!'
                  : 'Zwycięzca wygrywa muzyczny pojedynek.'}
            </p>

            {/* Prominent last song callout when time ran out */}
            {!isSolo && !isDeckExhausted && lastShownCard && (
              <div className="mt-3.5 flex items-center gap-3 rounded-2xl border border-red-500/40 bg-red-950/45 p-3 text-left">
                {lastShownCard.artworkUrl ? (
                  <img
                    src={lastShownCard.artworkUrl}
                    alt={lastShownCard.answer}
                    referrerPolicy="no-referrer"
                    className="h-16 w-16 sm:h-20 sm:w-20 shrink-0 rounded-xl bg-slate-950/80 object-cover"
                  />
                ) : (
                  <div className="flex h-16 w-16 shrink-0 items-center justify-center rounded-xl bg-slate-950/80 text-3xl">
                    {category.icon}
                  </div>
                )}
                <div className="min-w-0 flex-1">
                  <div className="text-[11px] font-extrabold tracking-widest text-red-300 uppercase">
                    Ostatni utwór (koniec czasu)
                  </div>
                  <div className="mt-0.5 text-xl sm:text-2xl font-black text-white leading-tight">
                    {lastShownCard.answer}
                  </div>
                  {lastShownCard.subtitle && (
                    <div className="mt-0.5 truncate text-xs text-slate-300">
                      🎵 {lastShownCard.subtitle}
                    </div>
                  )}
                  {lastShownCard.aliases && lastShownCard.aliases.length > 0 && (
                    <div className="mt-0.5 text-[11px] text-slate-400">
                      Też: {lastShownCard.aliases.join(', ')}
                    </div>
                  )}
                </div>
                <button
                  type="button"
                  onClick={() => toggleSummaryPreview(lastShownCard)}
                  title="Odsłuchaj fragment"
                  className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-red-500/30 text-white hover:bg-red-500/50"
                >
                  {previewPlayingId === lastShownCard.id ? (
                    <Square className="h-4 w-4 fill-current" />
                  ) : (
                    <Play className="h-5 w-5 fill-current" />
                  )}
                </button>
              </div>
            )}

            {/* Stats: Solo score vs 2-player remaining times */}
            {isSolo ? (
              <div className="mt-3.5 grid grid-cols-3 gap-2.5 sm:gap-3">
                <div className="rounded-2xl border border-emerald-500/40 bg-emerald-950/40 p-2.5 sm:p-3">
                  <div className="text-[11px] font-bold text-emerald-300 uppercase">Znałem</div>
                  <div className="mt-0.5 font-mono text-2xl font-black text-white">{soloKnown}</div>
                </div>
                <div className="rounded-2xl border border-orange-500/40 bg-orange-950/35 p-2.5 sm:p-3">
                  <div className="text-[11px] font-bold text-orange-300 uppercase">Nie znałem</div>
                  <div className="mt-0.5 font-mono text-2xl font-black text-white">{soloMissed}</div>
                </div>
                <div className="rounded-2xl border border-cyan-500/40 bg-cyan-950/40 p-2.5 sm:p-3">
                  <div className="text-[11px] font-bold text-cyan-300 uppercase">Skuteczność</div>
                  <div className="mt-0.5 font-mono text-2xl font-black text-white">{soloPct}%</div>
                </div>
              </div>
            ) : (
              <div className="mt-3.5 grid grid-cols-2 gap-2.5 sm:gap-3">
                <div
                  className={`rounded-2xl border p-2.5 sm:p-3 ${
                    state.winner === 'challenger'
                      ? 'border-cyan-400 bg-cyan-950/50'
                      : 'border-slate-800 bg-slate-800/50'
                  }`}
                >
                  <div className="text-xs font-bold text-cyan-300 truncate">
                    {players.challengerName}
                  </div>
                  <div className="mt-0.5 font-mono text-2xl font-black text-white">
                    {formatTime(state.timesMs.challenger)}
                  </div>
                  <div className="text-[11px] text-slate-400">
                    {challengerCorrect} odgadniętych
                  </div>
                </div>

                <div
                  className={`rounded-2xl border p-2.5 sm:p-3 ${
                    state.winner === 'challenged'
                      ? 'border-amber-400 bg-amber-950/50'
                      : 'border-slate-800 bg-slate-800/50'
                  }`}
                >
                  <div className="text-xs font-bold text-amber-300 truncate">
                    {players.challengedName}
                  </div>
                  <div className="mt-0.5 font-mono text-2xl font-black text-white">
                    {formatTime(state.timesMs.challenged)}
                  </div>
                  <div className="text-[11px] text-slate-400">
                    {challengedCorrect} odgadniętych • {totalPasses} pas/błąd
                  </div>
                </div>
              </div>
            )}

            <div className="mt-4 flex flex-col sm:flex-row gap-2.5 justify-center">
              <button
                type="button"
                onClick={() => {
                  musicPlayer.stop();
                  onExit(true);
                }}
                className="flex items-center justify-center gap-2 rounded-2xl bg-cyan-500 px-6 py-3 text-sm sm:text-base font-extrabold text-slate-950 shadow-lg hover:bg-cyan-400 active:scale-[0.98]"
              >
                <Check className="h-5 w-5" />
                Kolejna kategoria (oznacz jako użytą)
              </button>
              <button
                type="button"
                onClick={() => {
                  musicPlayer.stop();
                  onRematch();
                }}
                className="flex items-center justify-center gap-2 rounded-2xl border border-slate-700 bg-slate-800 px-5 py-3 text-sm sm:text-base font-bold text-white hover:bg-slate-700 active:scale-[0.98]"
              >
                <RotateCcw className="h-5 w-5" />
                {isSolo ? 'Zagraj ponownie' : 'Rewanż'}
              </button>
            </div>
          </div>

          {/* Review of songs played during the duel */}
          <div className="mt-3.5 flex min-h-0 flex-1 flex-col rounded-3xl border border-slate-800 bg-slate-900/70 p-3.5 sm:p-4">
            <h3 className="mb-2.5 text-xs font-bold tracking-widest uppercase text-slate-400">
              {isSolo ? 'Przegląd utworów z sesji' : 'Przegląd utworów z pojedynku'} ({state.history.length})
            </h3>
            <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-2.5 overflow-y-auto pr-1">
              {state.history.map((entry, idx) => {
                const isThisPlaying = previewPlayingId === entry.card.id;
                return (
                  <div
                    key={`${entry.card.id}-${idx}`}
                    className="flex items-center gap-2.5 overflow-hidden rounded-xl border border-slate-800 bg-slate-950/75 p-2"
                  >
                    <button
                      type="button"
                      onClick={() => toggleSummaryPreview(entry.card)}
                      title="Odsłuchaj fragment"
                      className="relative flex h-12 w-12 shrink-0 items-center justify-center overflow-hidden rounded-lg bg-slate-900 text-white hover:brightness-110"
                    >
                      {entry.card.artworkUrl ? (
                        <img
                          src={entry.card.artworkUrl}
                          alt={entry.card.answer}
                          referrerPolicy="no-referrer"
                          className="h-full w-full object-cover opacity-75"
                        />
                      ) : (
                        <Music className="h-5 w-5 text-slate-400" />
                      )}
                      <span className="absolute inset-0 flex items-center justify-center bg-slate-950/45">
                        {isThisPlaying ? (
                          <Square className="h-4 w-4 fill-cyan-300 text-cyan-300" />
                        ) : (
                          <Play className="h-4 w-4 fill-white text-white" />
                        )}
                      </span>
                    </button>

                    <div className="min-w-0 flex-1">
                      <div className="flex items-center justify-between gap-1">
                        <div className="truncate text-xs font-extrabold text-white">
                          {entry.card.answer}
                        </div>
                        <span
                          className={`shrink-0 rounded-md px-1.5 py-0.5 text-[9px] font-extrabold uppercase ${
                            entry.outcome === 'correct'
                              ? 'bg-emerald-500/90 text-slate-950'
                              : entry.outcome === 'timeout'
                                ? 'bg-red-500/90 text-white'
                                : entry.outcome === 'skipped_error'
                                  ? 'bg-slate-600 text-white'
                                  : 'bg-orange-500/90 text-slate-950'
                          }`}
                        >
                          {entry.outcome === 'correct'
                            ? 'OK'
                            : entry.outcome === 'timeout'
                              ? 'CZAS'
                              : entry.outcome === 'skipped_error'
                                ? 'BŁĄD AUDIO'
                                : entry.outcome === 'pass'
                                  ? 'PAS'
                                  : isSolo
                                    ? 'NIE'
                                    : 'BŁĄD'}
                        </span>
                      </div>
                      {entry.card.subtitle && (
                        <div className="truncate text-[10px] text-slate-400">
                          {entry.card.subtitle}
                        </div>
                      )}
                      {!isSolo && (
                        <div className="truncate text-[10px] text-slate-500">
                          {entry.player === 'challenger'
                            ? players.challengerName
                            : players.challengedName}
                        </div>
                      )}
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="floor-grid-bg relative flex h-[100dvh] flex-col overflow-hidden">
      {/* Top Bar */}
      <header className="flex shrink-0 items-center justify-between gap-2 border-b border-slate-800/80 bg-slate-950/75 px-3 py-2 sm:px-5 sm:py-2.5 backdrop-blur-md">
        <button
          type="button"
          onClick={requestExit}
          className="flex items-center gap-1.5 rounded-xl border border-slate-800 bg-slate-900/90 px-2.5 py-1.5 text-xs font-semibold text-slate-300 hover:bg-slate-800 hover:text-white"
        >
          <X className="h-4 w-4" />
          <span className="hidden sm:inline">Wyjdź</span>
        </button>

        <div className="flex min-w-0 items-center gap-2 text-center">
          <span className="text-lg sm:text-xl">{category.icon}</span>
          <div className="min-w-0">
            <div className="truncate text-sm sm:text-base font-extrabold tracking-wide text-white uppercase">
              {category.name}
            </div>
          </div>
        </div>

        <div className="flex items-center gap-1.5">
          {isSolo && state.history.length > 0 && (
            <button
              type="button"
              onClick={actions.finishSoloEarly}
              title="Pokaż podsumowanie sesji"
              className="flex h-9 items-center gap-1.5 rounded-xl border border-emerald-500/40 bg-emerald-950/50 px-2.5 text-xs font-bold text-emerald-300 hover:bg-emerald-900/60"
            >
              <Flag className="h-3.5 w-3.5" />
              <span className="hidden sm:inline">Podsumuj</span>
            </button>
          )}
          <button
            type="button"
            onClick={onToggleSfx}
            title={settings.sfxEnabled ? 'Wycisz efekty zegara' : 'Włącz efekty zegara'}
            className="flex h-9 w-9 items-center justify-center rounded-xl border border-slate-800 bg-slate-900/90 text-slate-300 hover:bg-slate-800 hover:text-white"
          >
            {settings.sfxEnabled ? <Volume2 className="h-4 w-4" /> : <VolumeX className="h-4 w-4" />}
          </button>
          <button
            type="button"
            onClick={actions.togglePause}
            disabled={
              state.phase === 'loading' ||
              state.phase === 'countdown' ||
              state.phase === 'verifying'
            }
            title="Pauza (Esc)"
            className="flex h-9 items-center gap-1.5 rounded-xl border border-slate-800 bg-slate-900/90 px-2.5 text-xs font-semibold text-slate-300 hover:bg-slate-800 hover:text-white disabled:opacity-40"
          >
            {state.phase === 'paused' ? (
              <Play className="h-4 w-4" />
            ) : (
              <Pause className="h-4 w-4" />
            )}
            <span className="hidden sm:inline">Pauza</span>
          </button>
        </div>
      </header>

      {/* Mobile Portrait Compact Timers Strip (< md, only in 2-player duel mode) */}
      {!isSolo && (
        <div className="grid shrink-0 grid-cols-2 gap-2 px-3 pt-2.5 md:hidden">
          <PlayerClock
            side="challenger"
            name={players.challengerName}
            timeMs={state.timesMs.challenger}
            initialMs={challengerInitialMs}
            penaltySec={settings.penaltySec}
            isActive={state.activePlayer === 'challenger'}
            phase={state.phase}
            compact
          />
          <PlayerClock
            side="challenged"
            name={players.challengedName}
            timeMs={state.timesMs.challenged}
            initialMs={challengedInitialMs}
            penaltySec={settings.penaltySec}
            isActive={state.activePlayer === 'challenged'}
            phase={state.phase}
            compact
          />
        </div>
      )}

      {/* Main Stage (3-column in 2-player duel, spacious centered stage in Solo mode) */}
      <main
        className={`mx-auto flex min-h-0 w-full flex-1 items-stretch gap-3 sm:gap-5 px-3 py-2.5 sm:px-5 sm:py-4 ${
          isSolo ? 'max-w-3xl' : 'max-w-7xl'
        }`}
      >
        {/* Left Clock (md+, duel mode only) */}
        {!isSolo && (
          <div className="hidden md:block md:w-48 lg:w-60 shrink-0">
            <PlayerClock
              side="challenger"
              name={players.challengerName}
              timeMs={state.timesMs.challenger}
              initialMs={challengerInitialMs}
              penaltySec={settings.penaltySec}
              isActive={state.activePlayer === 'challenger'}
              phase={state.phase}
            />
          </div>
        )}

        {/* Center Audio Visualizer Stage */}
        <div
          onContextMenu={(e) => {
            if (state.phase === 'playing') {
              e.preventDefault();
              actions.triggerPass();
            }
          }}
          className={`relative flex min-h-0 flex-1 flex-col items-center justify-center overflow-hidden rounded-3xl border-2 bg-slate-950/85 p-3 sm:p-5 transition-all duration-200 ${stageBorder}`}
        >
          {/* Active player / Solo stats banner inside card */}
          <div className="absolute top-2.5 left-3 right-3 z-10 flex items-center justify-between text-[11px] font-bold text-slate-400">
            {isSolo ? (
              <div className="flex items-center gap-1.5">
                <span className="inline-flex items-center gap-1 rounded-full bg-emerald-500/20 px-2.5 py-0.5 text-emerald-300">
                  <Headphones className="h-3 w-3" /> Solo • bez czasu
                </span>
                <span className="rounded-full bg-slate-900/90 px-2 py-0.5 font-mono text-slate-300">
                  ✓ {state.history.filter((h) => h.outcome === 'correct').length} • ✗{' '}
                  {state.history.filter((h) => h.outcome === 'wrong' || h.outcome === 'pass').length}
                </span>
              </div>
            ) : (
              <span
                className={`rounded-full px-2.5 py-0.5 ${
                  state.activePlayer === 'challenger'
                    ? 'bg-cyan-500/20 text-cyan-300'
                    : 'bg-amber-500/20 text-amber-300'
                }`}
              >
                Kolej: {activeName}
              </span>
            )}
            <span className="rounded-full bg-slate-900/80 px-2.5 py-0.5 font-mono text-slate-400">
              {state.cardNumber} / {state.totalCards}
            </span>
          </div>

          {/* Visualizer */}
          {state.currentCard && (
            <AudioVisualizer
              icon={category.icon}
              guessPrompt={category.guessPrompt}
              phase={state.phase}
              activePlayer={state.activePlayer}
              isPlaying={isAudioPlaying}
              isBuffering={isBuffering}
              audioBlocked={audioBlocked}
              audioError={audioError}
              currentTimeSec={audioTime}
              durationSec={audioDuration}
              musicVolume={settings.musicVolume}
              onRestart={handleRestartAudio}
              onSkipForward={handleSkipForward}
              onManualPlay={handleManualPlay}
              onSkipBroken={actions.skipBrokenCard}
              onChangeVolume={onChangeMusicVolume}
            />
          )}

          {/* Answer Reveal Overlay (during 'verifying' OR 'penalty') — artwork revealed ONLY here! */}
          {(state.phase === 'verifying' || state.phase === 'penalty') && state.currentCard && (
            <div
              className={`animate-pop-in absolute inset-x-3 bottom-3 z-20 rounded-2xl border p-3.5 sm:p-5 shadow-2xl backdrop-blur-md ${
                state.phase === 'penalty'
                  ? 'border-orange-400/70 bg-orange-950/94'
                  : 'border-indigo-400/70 bg-slate-900/95'
              }`}
            >
              <div className="flex flex-col sm:flex-row items-center gap-3 sm:gap-4 text-center sm:text-left">
                {state.currentCard.artworkUrl && (
                  <img
                    src={state.currentCard.artworkUrl}
                    alt={state.currentCard.answer}
                    referrerPolicy="no-referrer"
                    className="h-16 w-16 sm:h-20 sm:w-20 shrink-0 rounded-xl border border-slate-700/80 bg-slate-950 object-cover shadow-lg"
                  />
                )}

                <div className="min-w-0 flex-1">
                  <div
                    className={`text-[11px] font-extrabold tracking-widest uppercase ${
                      state.phase === 'penalty' ? 'text-orange-300' : 'text-indigo-300'
                    }`}
                  >
                    {state.phase === 'penalty'
                      ? `ZAMROŻENIE • KARA ${settings.penaltySec}s (CZAS DALEJ LECI!)`
                      : isSolo
                        ? 'PRAWIDŁOWA ODPOWIEDŹ • MUZYKA ZATRZYMANA'
                        : 'PRAWIDŁOWA ODPOWIEDŹ • ZEGAR ZATRZYMANY'}
                  </div>
                  <div className="mt-0.5 text-2xl sm:text-4xl font-black text-white tracking-tight leading-tight">
                    {state.currentCard.answer}
                  </div>
                  {state.currentCard.aliases && state.currentCard.aliases.length > 0 && (
                    <div className="mt-1 text-xs sm:text-sm text-slate-300">
                      Akceptowane też:{' '}
                      <span className="font-semibold text-white">
                        {state.currentCard.aliases.join(', ')}
                      </span>
                    </div>
                  )}
                  {state.currentCard.subtitle && (
                    <div className="mt-1 truncate text-xs text-slate-400">
                      🎵 {state.currentCard.subtitle}
                    </div>
                  )}
                </div>

                {state.phase === 'verifying' && !audioError && (
                  <button
                    type="button"
                    onClick={toggleVerifyingPreview}
                    title={isAudioPlaying ? 'Zatrzymaj podgląd' : 'Odsłuchaj jeszcze raz'}
                    className="flex shrink-0 items-center gap-1.5 rounded-xl border border-indigo-400/40 bg-indigo-500/20 px-3 py-2 text-xs font-bold text-indigo-200 hover:bg-indigo-500/35"
                  >
                    {isAudioPlaying ? (
                      <>
                        <Pause className="h-4 w-4" />
                        <span>Pauza</span>
                      </>
                    ) : (
                      <>
                        <Play className="h-4 w-4 fill-current" />
                        <span>Odsłuchaj</span>
                      </>
                    )}
                  </button>
                )}
              </div>

              {state.phase === 'penalty' && (
                <div className="mt-3 space-y-1.5">
                  <div className="flex items-center justify-between text-xs font-bold text-orange-200">
                    <span>Nowy utwór dla: {activeName}</span>
                    <span className="font-mono text-base font-black text-orange-300">
                      {penaltySecsDisplay}s
                    </span>
                  </div>
                  <div className="h-2.5 w-full overflow-hidden rounded-full bg-orange-950">
                    <div
                      className="h-full bg-gradient-to-r from-red-500 to-orange-400 transition-[width] duration-75"
                      style={{ width: `${penaltyProgress}%` }}
                    />
                  </div>
                </div>
              )}
            </div>
          )}
        </div>

        {/* Right Clock (md+, duel mode only) */}
        {!isSolo && (
          <div className="hidden md:block md:w-48 lg:w-60 shrink-0">
            <PlayerClock
              side="challenged"
              name={players.challengedName}
              timeMs={state.timesMs.challenged}
              initialMs={challengedInitialMs}
              penaltySec={settings.penaltySec}
              isActive={state.activePlayer === 'challenged'}
              phase={state.phase}
            />
          </div>
        )}
      </main>

      {/* Bottom Thumb-Friendly Action Dock */}
      <footer className="shrink-0 border-t border-slate-800/80 bg-slate-950/90 px-3 py-3 sm:px-5 sm:py-4 backdrop-blur-md pb-[max(0.75rem,env(safe-area-inset-bottom))]">
        <div className="mx-auto max-w-3xl">
          {state.phase === 'playing' && (
            <div className="flex items-stretch gap-2.5 sm:gap-3">
              <button
                type="button"
                onClick={actions.revealAnswer}
                className="flex min-h-[64px] sm:min-h-[72px] flex-1 items-center justify-center gap-2.5 rounded-2xl bg-gradient-to-r from-cyan-500 to-indigo-500 px-4 text-base sm:text-xl font-black text-white shadow-[0_0_24px_rgba(56,189,248,0.3)] hover:brightness-110 active:scale-[0.98]"
              >
                <Eye className="h-6 w-6 shrink-0" />
                <span>POKAŻ ODPOWIEDŹ</span>
                <kbd className="hidden md:inline-block rounded-lg bg-slate-950/40 px-2 py-0.5 font-mono text-xs font-bold text-cyan-100">
                  Spacja
                </kbd>
              </button>

              <button
                type="button"
                onClick={actions.triggerPass}
                className="flex min-h-[64px] sm:min-h-[72px] w-32 sm:w-44 flex-col items-center justify-center rounded-2xl border-2 border-orange-500/70 bg-orange-950/70 px-3 text-orange-100 hover:bg-orange-900/80 active:scale-[0.98]"
              >
                <div className="flex items-center gap-1.5 text-sm sm:text-base font-extrabold">
                  <SkipForward className="h-4 w-4 sm:h-5 sm:w-5" />
                  <span>{isSolo ? 'POMIŃ' : 'PAS / SKIP'}</span>
                </div>
                <span className="text-[11px] font-semibold text-orange-300/90">
                  {isSolo
                    ? 'Następny utwór'
                    : settings.penaltySec > 0
                      ? `Kara -${settings.penaltySec}s`
                      : 'Nowy utwór'}
                  <span className="hidden md:inline"> (P / ↓)</span>
                </span>
              </button>
            </div>
          )}

          {state.phase === 'verifying' && (
            <div className="grid grid-cols-2 gap-2.5 sm:gap-4">
              <button
                type="button"
                onClick={actions.markWrong}
                className="flex min-h-[68px] sm:min-h-[76px] flex-col items-center justify-center rounded-2xl border-2 border-red-500 bg-red-600/90 px-3 text-white shadow-[0_0_24px_rgba(239,68,68,0.35)] hover:bg-red-500 active:scale-[0.98]"
              >
                <div className="flex items-center gap-2 text-base sm:text-xl font-black">
                  <ArrowLeft className="h-5 w-5 sm:h-6 sm:w-6" />
                  <span>{isSolo ? 'NIE ZNAŁEM' : 'NIEPOPRAWNA'}</span>
                </div>
                <span className="mt-0.5 text-[11px] sm:text-xs font-semibold text-red-100">
                  {isSolo
                    ? 'Następny utwór'
                    : settings.penaltySec > 0
                      ? `Zamrożenie -${settings.penaltySec}s • ten sam gracz`
                      : 'Nowy utwór • ten sam gracz'}
                  <span className="hidden md:inline"> (←)</span>
                </span>
              </button>

              <button
                type="button"
                onClick={actions.markCorrect}
                className="flex min-h-[68px] sm:min-h-[76px] flex-col items-center justify-center rounded-2xl border-2 border-emerald-400 bg-emerald-500 px-3 text-slate-950 shadow-[0_0_24px_rgba(16,185,129,0.4)] hover:bg-emerald-400 active:scale-[0.98]"
              >
                <div className="flex items-center gap-2 text-base sm:text-xl font-black">
                  <span>{isSolo ? 'ZNAŁEM • DALEJ' : 'POPRAWNA'}</span>
                  <ArrowRight className="h-5 w-5 sm:h-6 sm:w-6" />
                </div>
                <span className="mt-0.5 text-[11px] sm:text-xs font-bold text-emerald-950/80">
                  {isSolo ? 'Następny utwór' : 'Brak kary • zmiana gracza'}
                  <span className="hidden md:inline"> {isSolo ? '(Spacja / →)' : '(→)'}</span>
                </span>
              </button>
            </div>
          )}

          {state.phase === 'penalty' && (
            <div className="flex min-h-[64px] sm:min-h-[72px] items-center justify-center gap-3 rounded-2xl border border-orange-500/50 bg-orange-950/50 px-4 text-center">
              <span className="text-sm sm:text-base font-extrabold tracking-wide text-orange-200 uppercase">
                🔒 Kara {settings.penaltySec}s — nowy utwór dla {activeName} za {penaltySecsDisplay}s...
              </span>
            </div>
          )}

          {(state.phase === 'loading' || state.phase === 'countdown' || state.phase === 'paused') && (
            <div className="flex min-h-[64px] sm:min-h-[72px] items-center justify-center text-xs sm:text-sm font-medium text-slate-500">
              Spacja = Pokaż odpowiedź • ← Niepoprawna • → Poprawna • P / ↓ / PPM = PAS • R = Od nowa • F = +5s
            </div>
          )}
        </div>
      </footer>

      {/* Loading Preloader Overlay */}
      {state.phase === 'loading' && (
        <div className="absolute inset-0 z-30 flex flex-col items-center justify-center bg-slate-950/92 p-6 text-center backdrop-blur-md">
          <div className="text-5xl mb-4">{category.icon}</div>
          <h2 className="text-2xl font-black text-white">{category.name}</h2>
          <p className="mt-1 text-sm text-cyan-300 font-bold">{category.guessPrompt}</p>
          <p className="mt-1 text-xs text-slate-400">
            Buforowanie pierwszych utworów do błyskawicznego startu...
          </p>
          <div className="mt-5 h-3 w-64 overflow-hidden rounded-full bg-slate-800">
            <div
              className="h-full bg-gradient-to-r from-cyan-400 to-indigo-500 transition-[width] duration-150"
              style={{
                width: `${
                  state.loadProgress.total > 0
                    ? (state.loadProgress.loaded / state.loadProgress.total) * 100
                    : 0
                }%`,
              }}
            />
          </div>
          <div className="mt-2 font-mono text-xs text-slate-400">
            {state.loadProgress.loaded} / {state.loadProgress.total}
          </div>
        </div>
      )}

      {/* Countdown Overlay (3 -> 2 -> 1 -> START!) */}
      {state.phase === 'countdown' && (
        <div className="absolute inset-0 z-30 flex flex-col items-center justify-center bg-slate-950/88 p-6 text-center backdrop-blur-md">
          <div className="rounded-full bg-cyan-500/20 px-4 py-1 text-xs font-extrabold tracking-widest text-cyan-300 uppercase ring-1 ring-cyan-400/40">
            Zaczyna Wyzywający: {players.challengerName}
          </div>
          <div
            key={state.countdownValue}
            className="animate-pop-in mt-6 font-mono text-8xl sm:text-9xl font-black text-white drop-shadow-[0_0_40px_rgba(56,189,248,0.7)]"
          >
            {state.countdownValue > 0 ? state.countdownValue : 'START!'}
          </div>
          <div className="mt-4 text-base font-bold text-slate-300">
            {category.icon} {category.name}
          </div>
          <div className="mt-1 text-xs font-extrabold uppercase tracking-wider text-amber-300">
            {category.guessPrompt}
          </div>
        </div>
      )}

      {/* Pause Overlay */}
      {state.phase === 'paused' && !confirmExitOpen && (
        <div className="absolute inset-0 z-30 flex items-center justify-center bg-slate-950/88 p-4 backdrop-blur-md">
          <div className="w-full max-w-sm rounded-3xl border border-slate-700 bg-slate-900 p-6 text-center shadow-2xl">
            <h2 className="text-2xl font-black text-white">Pauza</h2>
            <p className="mt-1 text-sm text-slate-400">
              {isSolo ? 'Muzyka została zatrzymana' : 'Zegary i muzyka zostały zatrzymane'}
            </p>

            {state.pauseRevealAnswer && state.currentCard && (
              <div className="mt-4 rounded-2xl border border-indigo-500/40 bg-indigo-950/40 p-3">
                <div className="text-[10px] font-bold tracking-widest text-indigo-300 uppercase">
                  Aktualne hasło
                </div>
                <div className="mt-1 text-lg font-extrabold text-white">
                  {state.currentCard.answer}
                </div>
                {state.currentCard.subtitle && (
                  <div className="mt-0.5 text-xs text-slate-400">
                    {state.currentCard.subtitle}
                  </div>
                )}
              </div>
            )}

            <div className="mt-5 flex flex-col gap-2.5">
              <button
                type="button"
                onClick={actions.togglePause}
                className="flex items-center justify-center gap-2 rounded-2xl bg-cyan-500 py-3.5 text-base font-black text-slate-950 hover:bg-cyan-400"
              >
                <Play className="h-5 w-5" />
                Wznów pojedynek
              </button>
              <button
                type="button"
                onClick={actions.togglePauseReveal}
                className="flex items-center justify-center gap-2 rounded-2xl border border-slate-700 bg-slate-800 py-3 text-sm font-bold text-slate-200 hover:bg-slate-700"
              >
                <Eye className="h-4 w-4" />
                {state.pauseRevealAnswer ? 'Ukryj hasło' : 'Podejrzyj aktualne hasło'}
              </button>
              <button
                type="button"
                onClick={() => setConfirmExitOpen(true)}
                className="rounded-2xl border border-red-500/30 bg-red-950/40 py-3 text-sm font-bold text-red-300 hover:bg-red-900/50"
              >
                Zakończ i wróć do kategorii
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Confirm Exit Modal */}
      {confirmExitOpen && (
        <div className="absolute inset-0 z-40 flex items-center justify-center bg-slate-950/90 p-4 backdrop-blur-md">
          <div className="w-full max-w-sm rounded-3xl border border-red-500/40 bg-slate-900 p-6 text-center shadow-2xl">
            <h2 className="text-xl font-black text-white">Przerwać pojedynek?</h2>
            <p className="mt-1.5 text-sm text-slate-400">
              Obecny postęp tej rundy zostanie utracony.
            </p>
            <div className="mt-5 grid grid-cols-2 gap-2.5">
              <button
                type="button"
                onClick={() => {
                  setConfirmExitOpen(false);
                  if (state.phase === 'paused') actions.togglePause();
                }}
                className="rounded-2xl border border-slate-700 bg-slate-800 py-3 text-sm font-bold text-white hover:bg-slate-700"
              >
                Zostań w grze
              </button>
              <button
                type="button"
                onClick={() => {
                  musicPlayer.stop();
                  onExit(false);
                }}
                className="rounded-2xl bg-red-600 py-3 text-sm font-black text-white hover:bg-red-500"
              >
                Tak, wyjdź
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
