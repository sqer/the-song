export type PlayerSide = 'challenger' | 'challenged';
export type GameMode = 'duel' | 'solo';

export interface SongCard {
  id: string;
  answer: string;
  aliases?: string[];
  subtitle?: string;
  audioUrl: string;
  itunesTrackId?: number;
  artworkUrl?: string;
  startOffsetSec?: number;
  fallbackEmoji?: string;
}

export interface Category {
  id: string;
  name: string;
  description: string;
  guessPrompt: string;
  icon: string;
  group?: string;
  isCustom?: boolean;
  cards: SongCard[];
}

export interface GameSettings {
  gameMode: GameMode; // 'duel' (2 players) | 'solo' (1 player, untimed)
  initialTimeSec: number; // 30 | 45 | 60
  penaltySec: number; // 3 | 2 | 0
  sfxEnabled: boolean;
  musicVolume: number; // 0.2 .. 1.0
  challengerBoostSec: number; // 0 | 5
  challengedBoostSec: number; // 0 | 5
}

export const DEFAULT_SETTINGS: GameSettings = {
  gameMode: 'duel',
  initialTimeSec: 45,
  penaltySec: 3,
  sfxEnabled: true,
  musicVolume: 0.9,
  challengerBoostSec: 0,
  challengedBoostSec: 0,
};

export interface PlayerConfig {
  challengerName: string;
  challengedName: string;
}

export type DuelPhase =
  | 'loading'
  | 'countdown'
  | 'playing'
  | 'verifying'
  | 'penalty'
  | 'paused'
  | 'finished';

export interface DuelHistoryEntry {
  card: SongCard;
  player: PlayerSide;
  outcome: 'correct' | 'wrong' | 'pass' | 'timeout' | 'skipped_error';
}
