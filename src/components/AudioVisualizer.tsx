import { useEffect, useRef } from 'react';
import {
  AlertTriangle,
  FastForward,
  Loader2,
  Music2,
  Play,
  RotateCcw,
  SkipForward,
  Volume2,
} from 'lucide-react';
import { DuelPhase, PlayerSide } from '../types/game';
import { formatAudioClock } from '../utils/preload';

interface AudioVisualizerProps {
  icon: string;
  guessPrompt: string;
  phase: DuelPhase;
  activePlayer: PlayerSide;
  isPlaying: boolean;
  isBuffering: boolean;
  audioBlocked: boolean;
  audioError: boolean;
  currentTimeSec: number;
  durationSec: number;
  musicVolume: number;
  onRestart: () => void;
  onSkipForward: () => void;
  onManualPlay: () => void;
  onSkipBroken: () => void;
  onChangeVolume: (vol: number) => void;
}

const BAR_COUNT = 28;

export function AudioVisualizer({
  icon,
  guessPrompt,
  phase,
  activePlayer,
  isPlaying,
  isBuffering,
  audioBlocked,
  audioError,
  currentTimeSec,
  durationSec,
  musicVolume,
  onRestart,
  onSkipForward,
  onManualPlay,
  onSkipBroken,
  onChangeVolume,
}: AudioVisualizerProps) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const animStateRef = useRef({
    isPlaying,
    activePlayer,
    phase,
    bars: new Float32Array(BAR_COUNT).fill(0.14),
    phaseOffset: 0,
  });

  animStateRef.current.isPlaying = isPlaying;
  animStateRef.current.activePlayer = activePlayer;
  animStateRef.current.phase = phase;

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    let rafId = 0;
    let lastTs = performance.now();

    const render = (ts: number) => {
      const dt = Math.min((ts - lastTs) / 1000, 0.08);
      lastTs = ts;

      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const rect = canvas.getBoundingClientRect();
      const targetW = Math.max(1, Math.round(rect.width * dpr));
      const targetH = Math.max(1, Math.round(rect.height * dpr));
      if (canvas.width !== targetW || canvas.height !== targetH) {
        canvas.width = targetW;
        canvas.height = targetH;
      }

      const w = canvas.width;
      const h = canvas.height;
      ctx.clearRect(0, 0, w, h);

      const st = animStateRef.current;
      if (st.isPlaying) {
        st.phaseOffset += dt * 7.2;
      } else {
        st.phaseOffset += dt * 0.9;
      }

      const totalGap = w * 0.24;
      const gap = totalGap / (BAR_COUNT + 1);
      const barW = (w - totalGap) / BAR_COUNT;
      const maxBarH = h * 0.88;
      const radius = Math.max(2 * dpr, barW * 0.45);

      const isPenalty = st.phase === 'penalty';
      const isVerifying = st.phase === 'verifying';

      const grad = ctx.createLinearGradient(0, h, 0, 0);
      if (isPenalty) {
        grad.addColorStop(0, '#dc2626');
        grad.addColorStop(1, '#fb923c');
      } else if (isVerifying) {
        grad.addColorStop(0, '#4f46e5');
        grad.addColorStop(1, '#a5b4fc');
      } else if (st.activePlayer === 'challenger') {
        grad.addColorStop(0, '#4f46e5');
        grad.addColorStop(0.55, '#06b6d4');
        grad.addColorStop(1, '#67e8f9');
      } else {
        grad.addColorStop(0, '#ea580c');
        grad.addColorStop(0.55, '#f59e0b');
        grad.addColorStop(1, '#fde68a');
      }

      ctx.fillStyle = grad;

      for (let i = 0; i < BAR_COUNT; i++) {
        const normPos = i / (BAR_COUNT - 1);
        const centerWeight = 1 - Math.abs(normPos - 0.5) * 1.25;
        let target: number;

        if (st.isPlaying) {
          const w1 = Math.sin(st.phaseOffset + i * 0.55);
          const w2 = Math.sin(st.phaseOffset * 1.73 - i * 0.92);
          const w3 = Math.cos(st.phaseOffset * 0.65 + i * 1.41);
          const pulse = 0.5 + 0.5 * Math.sin(st.phaseOffset * 1.15);
          const energy = (w1 * 0.45 + w2 * 0.35 + w3 * 0.2 + 1) * 0.5;
          target = Math.max(0.14, Math.min(1, (0.24 + energy * 0.76) * (0.55 + centerWeight * 0.5) * (0.82 + pulse * 0.22)));
        } else {
          target = 0.1 + 0.05 * Math.sin(st.phaseOffset + i * 0.4) * centerWeight;
        }

        const lerpRate = st.isPlaying ? 14 : 6;
        st.bars[i] += (target - st.bars[i]) * Math.min(1, dt * lerpRate);

        const bh = Math.max(barW, st.bars[i] * maxBarH);
        const x = gap + i * (barW + gap);
        const y = (h - bh) * 0.5;

        ctx.beginPath();
        ctx.roundRect(x, y, barW, bh, radius);
        ctx.fill();
      }

      rafId = window.requestAnimationFrame(render);
    };

    rafId = window.requestAnimationFrame(render);
    return () => window.cancelAnimationFrame(rafId);
  }, []);

  const progressPct =
    durationSec > 0 ? Math.max(0, Math.min(100, (currentTimeSec / durationSec) * 100)) : 0;

  const ringColor =
    phase === 'penalty'
      ? 'border-orange-500/70 shadow-[0_0_40px_rgba(249,115,22,0.35)]'
      : phase === 'verifying'
        ? 'border-indigo-400/70 shadow-[0_0_36px_rgba(129,140,248,0.3)]'
        : activePlayer === 'challenger'
          ? 'border-cyan-400/70 shadow-[0_0_44px_rgba(34,211,238,0.32)]'
          : 'border-amber-400/70 shadow-[0_0_44px_rgba(251,191,36,0.32)]';

  const progressBarColor =
    activePlayer === 'challenger'
      ? 'from-cyan-400 to-indigo-400'
      : 'from-amber-400 to-orange-400';

  return (
    <div className="flex h-full w-full flex-col items-center justify-center gap-3 sm:gap-5 px-2 pt-8 pb-2 sm:px-6">
      {/* Guess Prompt Pill */}
      <div className="inline-flex items-center gap-1.5 rounded-full border border-slate-700/80 bg-slate-900/90 px-3.5 py-1 text-xs sm:text-sm font-extrabold tracking-wide text-slate-200">
        <Music2 className="h-3.5 w-3.5 text-cyan-400" />
        <span>{guessPrompt}</span>
      </div>

      {/* Spinning Studio Vinyl / Sound Orb */}
      <div className="relative flex items-center justify-center">
        <div
          className={`flex h-28 w-28 sm:h-36 sm:w-36 md:h-40 md:w-40 items-center justify-center rounded-full border-2 bg-gradient-to-br from-slate-900 via-slate-950 to-slate-900 transition-all duration-300 ${ringColor} ${
            isPlaying ? 'animate-spin-slow' : ''
          }`}
        >
          {/* Vinyl grooves */}
          <div className="flex h-[82%] w-[82%] items-center justify-center rounded-full border border-slate-700/50 bg-slate-950/90">
            <div className="flex h-[68%] w-[68%] items-center justify-center rounded-full border border-slate-700/40 bg-slate-900/90">
              {isBuffering ? (
                <Loader2 className="h-10 w-10 animate-spin text-cyan-400" />
              ) : (
                <span className="text-4xl sm:text-5xl select-none">{icon}</span>
              )}
            </div>
          </div>
        </div>
      </div>

      {/* Live Equalizer Canvas */}
      <div className="w-full max-w-lg">
        <canvas
          ref={canvasRef}
          className="h-20 sm:h-28 md:h-32 w-full"
          aria-label="Wizualizator dźwięku"
        />
      </div>

      {/* Audio Error or Autoplay Blocked Banner */}
      {audioError ? (
        <div className="flex flex-wrap items-center justify-center gap-2 rounded-2xl border border-red-500/50 bg-red-950/60 px-4 py-2.5 text-center">
          <AlertTriangle className="h-4 w-4 text-red-300 shrink-0" />
          <span className="text-xs sm:text-sm font-bold text-red-200">
            Nie udało się załadować tego fragmentu audio.
          </span>
          <button
            type="button"
            onClick={onSkipBroken}
            className="flex items-center gap-1 rounded-xl bg-red-500 px-3 py-1.5 text-xs font-black text-white hover:bg-red-400"
          >
            <SkipForward className="h-3.5 w-3.5" />
            Pomiń bez kary
          </button>
        </div>
      ) : audioBlocked ? (
        <button
          type="button"
          onClick={onManualPlay}
          className="flex items-center gap-2 rounded-2xl bg-cyan-500 px-5 py-2.5 text-sm font-black text-slate-950 shadow-lg hover:bg-cyan-400 active:scale-95"
        >
          <Play className="h-4 w-4 fill-current" />
          Kliknij, aby włączyć dźwięk utworu
        </button>
      ) : null}

      {/* Progress Bar + Quick Playback Controls (active while playing) */}
      <div className="w-full max-w-md space-y-2.5">
        <div className="flex items-center gap-2.5 font-mono text-[11px] font-bold text-slate-400">
          <span className="w-9 text-right">{formatAudioClock(currentTimeSec)}</span>
          <div className="h-2 flex-1 overflow-hidden rounded-full bg-slate-800">
            <div
              className={`h-full bg-gradient-to-r transition-[width] duration-100 ${progressBarColor}`}
              style={{ width: `${progressPct}%` }}
            />
          </div>
          <span className="w-9">{formatAudioClock(durationSec || 30)}</span>
        </div>

        {phase === 'playing' && !audioError && (
          <div className="flex flex-wrap items-center justify-center gap-2">
            <button
              type="button"
              onClick={onRestart}
              title="Od początku (R)"
              className="flex items-center gap-1.5 rounded-xl border border-slate-700/90 bg-slate-900/90 px-3 py-1.5 text-xs font-bold text-slate-200 hover:bg-slate-800 active:scale-95"
            >
              <RotateCcw className="h-3.5 w-3.5 text-cyan-400" />
              <span>Od nowa</span>
              <kbd className="hidden md:inline rounded bg-slate-800 px-1.5 py-0.5 font-mono text-[10px] text-slate-400">
                R
              </kbd>
            </button>

            <button
              type="button"
              onClick={onSkipForward}
              title="Przeskocz o 5 sekund dalej (F)"
              className="flex items-center gap-1.5 rounded-xl border border-slate-700/90 bg-slate-900/90 px-3 py-1.5 text-xs font-bold text-slate-200 hover:bg-slate-800 active:scale-95"
            >
              <FastForward className="h-3.5 w-3.5 text-amber-400" />
              <span>+5s dalej</span>
              <kbd className="hidden md:inline rounded bg-slate-800 px-1.5 py-0.5 font-mono text-[10px] text-slate-400">
                F
              </kbd>
            </button>

            <label
              title="Głośność muzyki"
              className="hidden sm:flex items-center gap-1.5 rounded-xl border border-slate-800 bg-slate-900/80 px-2.5 py-1.5 text-xs text-slate-400"
            >
              <Volume2 className="h-3.5 w-3.5 text-slate-300" />
              <input
                type="range"
                min={0.15}
                max={1}
                step={0.05}
                value={musicVolume}
                onChange={(e) => onChangeVolume(Number(e.target.value))}
                className="w-16 accent-cyan-400"
              />
            </label>
          </div>
        )}
      </div>
    </div>
  );
}
