/**
 * Synthesized UI / game-show sound effects (Web Audio API) +
 * persistent HTMLAudioElement music player with iOS/mobile unlock & iTunes refresh fallback.
 */

class SoundEngine {
  private ctx: AudioContext | null = null;
  private enabled = true;

  setEnabled(enabled: boolean) {
    this.enabled = enabled;
  }

  private getContext(): AudioContext | null {
    if (!this.enabled) return null;
    if (typeof window === 'undefined') return null;
    if (!this.ctx) {
      const AudioCtx =
        window.AudioContext ||
        (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
      if (!AudioCtx) return null;
      this.ctx = new AudioCtx();
    }
    if (this.ctx.state === 'suspended') {
      this.ctx.resume().catch(() => {});
    }
    return this.ctx;
  }

  unlock() {
    this.getContext();
  }

  private playTone(
    freq: number,
    duration: number,
    type: OscillatorType = 'sine',
    volume = 0.2,
    delay = 0,
    endFreq?: number
  ) {
    const ctx = this.getContext();
    if (!ctx) return;

    const now = ctx.currentTime + delay;
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();

    osc.type = type;
    osc.frequency.setValueAtTime(freq, now);
    if (endFreq !== undefined) {
      osc.frequency.exponentialRampToValueAtTime(endFreq, now + duration);
    }

    gain.gain.setValueAtTime(0.001, now);
    gain.gain.linearRampToValueAtTime(volume, now + 0.015);
    gain.gain.exponentialRampToValueAtTime(0.001, now + duration);

    osc.connect(gain);
    gain.connect(ctx.destination);

    osc.start(now);
    osc.stop(now + duration + 0.02);
  }

  playCountdown(isGo: boolean) {
    if (isGo) {
      this.playTone(880, 0.28, 'triangle', 0.24, 0, 1174.66);
    } else {
      this.playTone(523.25, 0.14, 'triangle', 0.18);
    }
  }

  playReveal() {
    this.playTone(440, 0.08, 'sine', 0.12, 0, 620);
  }

  playCorrect() {
    this.playTone(587.33, 0.12, 'triangle', 0.22, 0);
    this.playTone(880, 0.22, 'triangle', 0.24, 0.08);
  }

  playPenalty() {
    this.playTone(220, 0.16, 'sawtooth', 0.16, 0, 175);
    this.playTone(175, 0.24, 'sawtooth', 0.16, 0.14, 140);
  }

  playUrgentTick() {
    this.playTone(980, 0.05, 'square', 0.07);
  }

  playPenaltyTick() {
    this.playTone(330, 0.07, 'triangle', 0.12);
  }

  playBuzzer() {
    this.playTone(145, 0.75, 'sawtooth', 0.26, 0, 118);
    this.playTone(138, 0.75, 'square', 0.14, 0, 112);
  }
}

export const soundEngine = new SoundEngine();

// Tiny silent WAV used to unlock HTMLAudioElement inside a user click gesture on iOS/Android
const SILENT_WAV =
  'data:audio/wav;base64,UklGRigAAABXQVZFZm10IBIAAAABAAEARKwAAIhYAQACABAAAABkYXRhAgAAAAEA';

class MusicPlayer {
  private audio: HTMLAudioElement | null = null;
  private unlocked = false;
  private volume = 0.9;

  getElement(): HTMLAudioElement {
    if (!this.audio) {
      this.audio = new Audio();
      this.audio.preload = 'auto';
      this.audio.loop = true;
      this.audio.volume = this.volume;
    }
    return this.audio;
  }

  setVolume(vol: number) {
    this.volume = Math.max(0, Math.min(1, vol));
    if (this.audio) {
      this.audio.volume = this.volume;
    }
  }

  /** Must be called synchronously inside a user click/tap handler before a duel starts. */
  unlock() {
    if (this.unlocked || typeof window === 'undefined') return;
    const el = this.getElement();
    try {
      el.src = SILENT_WAV;
      const p = el.play();
      if (p) {
        p.then(() => {
          el.pause();
          el.currentTime = 0;
          this.unlocked = true;
        }).catch(() => {});
      }
    } catch {
      // ignore
    }
  }

  stop() {
    if (!this.audio) return;
    try {
      this.audio.pause();
      this.audio.currentTime = 0;
    } catch {
      // ignore
    }
  }
}

export const musicPlayer = new MusicPlayer();
