import type { Sprache } from '../lib/i18n';
import type { Texte } from './typ';
import { de } from './de';
import { en } from './en';
import { fr } from './fr';
import { uk } from './uk';
import { ru } from './ru';
import { zh } from './zh';

export const TEXTE: Record<Sprache, Texte> = { de, en, fr, uk, ru, zh };
