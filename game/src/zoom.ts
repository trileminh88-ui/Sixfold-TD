// Pinch to zoom the board, drag to look around. The board is redrawn at the new scale, so the pixels stay
// crisp and a frame costs no more than before. All numbers are CSS pixels inside the canvas.
export const MAX_ZOOM = 2.5;
/** Room below a zoomed board, so that its bottom lane can be pulled clear of the buttons. */
const SLACK = 140;

export interface View { k: number; x: number; y: number } // scale, then where the board's corner sits
export interface Point { x: number; y: number }
export const view: View = { k: 1, x: 0, y: 0 };
export const resetView = () => { view.k = 1; view.x = 0; view.y = 0; };

const within = (v: number, low: number) => Math.min(0, Math.max(low, v));
/** Keeps the board covering its canvas. */
export function clampView(width: number, height: number, v: View = view) {
  v.k = Math.min(MAX_ZOOM, Math.max(1, v.k));
  if (v.k < 1.02) { v.k = 1; v.x = 0; v.y = 0; return v; }
  v.x = within(v.x, width * (1 - v.k));
  v.y = within(v.y, height * (1 - v.k) - SLACK);
  return v;
}

/** The point of the unzoomed board that shows at this point of the canvas. */
export const onBoard = (p: Point, v: View = view): Point => ({ x: (p.x - v.x) / v.k, y: (p.y - v.y) / v.k });

/** The view after two fingers moved: what was between them stays between them. */
export function pinched(from: View, fromA: Point, fromB: Point, a: Point, b: Point): View {
  const mid0 = { x: (fromA.x + fromB.x) / 2, y: (fromA.y + fromB.y) / 2 }, mid = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
  const apart = Math.hypot(fromA.x - fromB.x, fromA.y - fromB.y) || 1;
  const k = Math.min(MAX_ZOOM, Math.max(1, (from.k * Math.hypot(a.x - b.x, a.y - b.y)) / apart));
  const at = onBoard(mid0, from);
  return { k, x: mid.x - at.x * k, y: mid.y - at.y * k };
}
