/** Small marks that stand for words in counters and buttons. Temporary art, drawn on a 12px grid. */
const ART = {
  wave: 'M2 1h1.5v10H2z M4 1.5h7L9 4l2 2.5H4z',
  lives: 'M2 2h3v1h2V2h3v1h1v3h-1v1H9v1H8v1H7v1H5V9H4V8H3V7H2V6H1V3h1z',
  gold: 'M4 1h4v1h2v2h1v4h-1v2H8v1H4v-1H2V8H1V4h1V2h2z M4.5 4.5v3h3v-3z',
  armor: 'M2 1h8v6H9v2H8v1H7v1H5v-1H4V9H3V7H2z',
  damage: 'M8 1h3v3L6.5 8.5l1 1-1 1-1.5-1.5L3 11 1 9l2-2L1.5 5.5l1-1 1 1z',
};
export type Mark = keyof typeof ART;
const NAMES: Record<Mark, [string, string]> = { wave: ['Đợt', 'Wave'], lives: ['Mạng', 'Lives'], gold: ['Vàng', 'Gold'], armor: ['Giáp', 'Armour'], damage: ['Sát thương', 'Damage'] };

export const mark = (m: Mark, vi: boolean) =>
  `<svg class="mk mk-${m}" viewBox="0 0 12 12" role="img" aria-label="${NAMES[m][vi ? 0 : 1]}"><path fill-rule="evenodd" d="${ART[m]}"/></svg>`;
