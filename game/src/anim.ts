// Tower animation: the sprite breathes and recoils, a shot flies, and an impact strip plays on the target.
// Everything here is cosmetic and runs on wall-clock time, so 4× speed stays readable.
import META from './flight/meta.json';
import { TOWERS } from './towers.ts';

const FX_FILES = import.meta.glob<string>('./fx/*.{png,webp}', { eager: true, query: '?inline', import: 'default' });
const strips = new Map<string, HTMLImageElement>();
function strip(key: string) {
  const url = FX_FILES[`./fx/${key}.png`] ?? FX_FILES[`./fx/${key}.webp`];
  if (!url) return undefined;
  let img = strips.get(key);
  if (!img) { img = new Image(); img.src = url; strips.set(key, img); }
  return img.complete ? img : undefined;
}
for (const path of Object.keys(FX_FILES)) strip(path.slice(5, path.lastIndexOf('.')));

// approved attacks in the air: [width, height, frames, mouth x, y, target x, y] in art pixels
const AIR = META as Record<string, number[]>;
const AIR_FILES = import.meta.glob<string>('./flight/*.webp', { eager: true, query: '?inline', import: 'default' });
const AURA_FILES = import.meta.glob<string>('./aura/*.webp', { eager: true, query: '?inline', import: 'default' });
const pictures = new Map<string, HTMLImageElement>();
function picture(files: Record<string, string>, path: string) {
  const url = files[path];
  if (!url) return undefined;
  let img = pictures.get(path);
  if (!img) { img = new Image(); img.src = url; pictures.set(path, img); }
  return img.complete ? img : undefined;
}
for (const path of Object.keys(AIR_FILES)) picture(AIR_FILES, path);
for (const path of Object.keys(AURA_FILES)) picture(AURA_FILES, path);

/** Plays the drawn attack from the tower to its target. Beams reach across; solid things fly at their own size. */
function travel(ctx: CanvasRenderingContext2D, s: Shot, key: string, u: number, cell: number, p: number) {
  const img = picture(AIR_FILES, `./flight/${key}.webp`);
  if (!img) return;
  const [w, h, n, mx, my, tx, ty, mode, ...mid] = AIR[key];
  const ax = (s.x - s.fromX) * cell, ay = (s.y - s.fromY) * cell;
  const f = Math.min(n - 1, Math.floor(u * n)), right = ax > 0;
  // drawn flying leftwards: mirrored, never upside down, when the target is to the right
  const turn = Math.atan2(ay, ax) - Math.atan2(ty - my, (tx - mx) * (right ? -1 : 1));
  ctx.save();
  ctx.imageSmoothingEnabled = false;
  if (mode === 0) {
    ctx.translate(s.fromX * cell, s.fromY * cell);
    ctx.rotate(turn);
    const reach = Math.max(p * 0.6, Math.min(p * 3, Math.hypot(ax, ay) / Math.hypot(tx - mx, ty - my)));
    ctx.scale(right ? -reach : reach, p);
    ctx.drawImage(img, f * w, 0, w, h, -mx, -my, w, h);
  } else {
    const at = (f + 0.5) / n;
    ctx.translate(s.fromX * cell + ax * at, s.fromY * cell + ay * at);
    if (mode === 2) ctx.rotate(turn);
    ctx.scale(right ? -p : p, p);
    ctx.drawImage(img, f * w, 0, w, h, -mid[f * 2], -mid[f * 2 + 1], w, h);
  }
  ctx.restore();
}

const AURA = 750; // ms the pure tower's emblem stands behind it
export function drawAura(ctx: CanvasRenderingContext2D, uid: number, id: string, x: number, y: number, cell: number, size: number, now: number) {
  const img = picture(AURA_FILES, `./aura/${id}.webp`), u = (now - (last.get(uid)?.at ?? -1e9)) / AURA;
  if (!img || u >= 1) return;
  const p = (cell * size) / 64, n = img.naturalWidth / SIZE;
  ctx.imageSmoothingEnabled = false;
  ctx.drawImage(img, Math.floor(u * n) * SIZE, 0, SIZE, SIZE, (x + 0.5) * cell - 48 * p, (y + 0.15) * cell - 48 * p, SIZE * p, SIZE * p);
}

const FLIGHT = 230, FRAME = 65, SIZE = 96; // ms, ms, px of one impact frame (its centre is the target)
const PAL: Record<string, [string, string, string]> = {
  L: ['#c8820c', '#ffcc34', '#fff8c8'], D: ['#1c0c38', '#8454d0', '#e0c8ff'], W: ['#0c3a6a', '#48c0f0', '#e8fcff'],
  F: ['#9a1a10', '#f05a18', '#ffec80'], N: ['#14401c', '#5cbc3c', '#c8f070'], E: ['#3a1c0a', '#b8823c', '#fff0c0'], X: ['#3a3f4a', '#b9c0cc', '#ffffff'],
};

interface Shot { id: string; fromX: number; fromY: number; x: number; y: number; at: number }
const last = new Map<number, { tick: number; at: number }>(); // per tower: last attack seen
let shots: Shot[] = [];

export function resetAnim() { last.clear(); shots = []; seen.clear(); dying = []; grown.clear(); }

/** Note a new attack. Positions are in cells. */
export function seeAttack(uid: number, id: string, tick: number, x: number, y: number, aim: { x: number; y: number }, now: number) {
  const seen = last.get(uid);
  if (seen && seen.tick === tick) return;
  // a fast tower would stutter if every attack restarted the pose
  const restart = !seen || now - seen.at > 240;
  last.set(uid, { tick, at: restart ? now : seen.at });
  if (restart && shots.length < 120) shots.push({ id, fromX: x + 0.5, fromY: y - 0.1, x: aim.x, y: aim.y, at: now });
}

/** Draws the sprite in three horizontal parts: the base stays, the body bobs and leans, the sides flap. */
export function drawPosed(ctx: CanvasRenderingContext2D, img: HTMLImageElement, uid: number, x: number, y: number, cell: number, size: number, now: number) {
  const k = (cell * size) / 64, w = img.naturalWidth, h = img.naturalHeight;
  const left = (x + 0.5) * cell - (w * k) / 2, top = (y + 1) * cell - h * k;
  const cut = Math.round(h * 0.77), side = Math.round(w * 0.28);
  const age = now - (last.get(uid)?.at ?? -1e9);
  const phase = (now / 80 + uid * 3) % 8;
  let dy = phase >= 2 && phase < 6 ? -1 : 0, dx = 0, flap = [0, 0, 1, 0, 0, 0, -1, 0][Math.floor(phase)];
  if (age < 100) { dy = 1; flap = 2; } // wind up
  else if (age < 260) { dy = -2; dx = 1; flap = -2; } // release, away from nothing in particular
  ctx.imageSmoothingEnabled = false;
  ctx.drawImage(img, 0, cut, w, h - cut, left, top + cut * k, w * k, (h - cut) * k);
  const part = (sx: number, sw: number, move: number) =>
    ctx.drawImage(img, sx, 0, sw, cut, left + (sx + dx) * k, top + move * k, sw * k + 0.4, cut * k + 0.4);
  // a lifted body would leave a gap above the base: the row under the cut fills it
  if (dy < 0) ctx.drawImage(img, 0, cut + dy, w, -dy, left, top + (cut + dy) * k, w * k, -dy * k + 0.4);
  part(0, side, dy + flap);
  part(side, w - 2 * side, dy);
  part(w - side, side, dy + flap);
}

const bit = (ctx: CanvasRenderingContext2D, x: number, y: number, r: number, color: string) => {
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.arc(x, y, r, 0, Math.PI * 2);
  ctx.fill();
};

/** One projectile at `u` (0 to 1) of its flight; `p` is one art pixel on screen. */
/** Towers with no drawn projectile: an arrow, a rolling rock, or an orb in their colour. */
function flight(ctx: CanvasRenderingContext2D, s: Shot, u: number, cell: number, p: number) {
  const attack = TOWERS[s.id].attack, pal = PAL[attack === 'C' ? 'X' : attack];
  const at = (v: number) => ({ x: (s.fromX + (s.x - s.fromX) * v) * cell, y: (s.fromY + (s.y - s.fromY) * v) * cell });
  const head = at(u);
  if (s.id.startsWith('arrow')) {
    const tail = at(Math.max(0, u - 0.22));
    ctx.strokeStyle = '#f0e0b8';
    ctx.lineWidth = 1.6 * p;
    ctx.beginPath();
    ctx.moveTo(tail.x, tail.y);
    ctx.lineTo(head.x, head.y);
    ctx.stroke();
    bit(ctx, head.x, head.y, 2 * p, '#c9d2dc');
    bit(ctx, tail.x, tail.y, 1.8 * p, '#e0453a');
    return;
  }
  if (s.id.startsWith('cannon')) {
    const y = head.y - Math.sin(u * Math.PI) * 14 * p;
    bit(ctx, head.x, y, 5 * p, '#1e1a24');
    bit(ctx, head.x, y, 4 * p, '#7c8a96');
    bit(ctx, head.x - 1.4 * p, y - 1.4 * p, 1.6 * p, '#b8c6d0');
    return;
  }
  for (let i = 3; i >= 1; i--) if (u - i * 0.09 > 0) { const q = at(u - i * 0.09); bit(ctx, q.x, q.y, (4 - i * 0.7) * p, pal[1]); }
  bit(ctx, head.x, head.y, 4.2 * p, pal[1]);
  bit(ctx, head.x, head.y, 2.1 * p, pal[2]);
}

/** Shots in flight, then their impact from the approved strips; towers without one get a plain burst. */
export function drawShots(ctx: CanvasRenderingContext2D, cell: number, size: number, now: number) {
  const p = (cell * size) / 64;
  shots = shots.filter((s) => {
    const age = now - s.at - 90; // the wind-up comes first
    if (age < 0) return true;
    const key = s.id.replace(/4$/, '3');
    if (age < FLIGHT) {
      if (AIR[key]) travel(ctx, s, key, age / FLIGHT, cell, p);
      else if (s.id !== 'L5') flight(ctx, s, age / FLIGHT, cell, p); // the pure elephant strikes from the sky
      return true;
    }
    const img = strip(key);
    const i = Math.floor((age - FLIGHT) / FRAME);
    if (img) {
      if (i >= img.naturalWidth / SIZE) return false;
      ctx.imageSmoothingEnabled = false;
      // approved effects arrive from the right; turn them round when the tower stands on the left
      const flip = s.fromX < s.x && !/^(thachsung|sodua)|^[LDWFNE]5$/.test(s.id);
      ctx.save();
      ctx.translate(s.x * cell, s.y * cell);
      if (flip) ctx.scale(-1, 1);
      ctx.drawImage(img, i * SIZE, 0, SIZE, SIZE, -48 * p, -68 * p, SIZE * p, SIZE * p);
      ctx.restore();
      return true;
    }
    if (i >= 3) return false;
    const attack = TOWERS[s.id].attack;
    ctx.strokeStyle = PAL[attack === 'C' ? 'X' : attack][1];
    ctx.lineWidth = Math.max(1, (3 - i) * p);
    ctx.beginPath();
    ctx.arc(s.x * cell, s.y * cell, (5 + i * 5) * p, 0, Math.PI * 2);
    ctx.stroke();
    return true;
  });
}

// ---- creeps: strips of 96 px frames (8 moving, 1 hit, 10 dying), drawn from the approved aquatic set ----
const CREEP_FILES = import.meta.glob<string>('./creeps/*.png', { eager: true, query: '?inline', import: 'default' });
const creepImgs: Record<string, HTMLImageElement> = {};
for (const [path, url] of Object.entries(CREEP_FILES)) {
  const img = new Image();
  img.src = url;
  creepImgs[path.slice(9, -4)] = img;
}

interface Seen { key: string; x: number; y: number; dist: number; hp: number; hitAt: number; flip: boolean; frame: number; alpha: number }
const seen = new Map<number, Seen>();
let dying: (Seen & { at: number })[] = [];
const DIE_FRAME = 80;

function creepFrame(ctx: CanvasRenderingContext2D, key: string, frame: number, x: number, y: number, k: number, flip: boolean) {
  const img = creepImgs[key];
  if (!img?.complete) return false;
  const foot = key === 'B' ? 88 : 86;
  ctx.save();
  ctx.imageSmoothingEnabled = false;
  ctx.translate(x, y);
  if (flip) ctx.scale(-1, 1);
  ctx.drawImage(img, frame * 96, 0, 96, 96, -48 * k, -foot * k, 96 * k, 96 * k);
  ctx.restore();
  return true;
}

export interface CreepView { uid: number; key: string; x: number; y: number; dist: number; hp: number; maxHp: number; right: boolean; alpha: number }

/** Draws the living creeps and the ones that just died. Positions are in cells. */
export function drawCreeps(ctx: CanvasRenderingContext2D, list: CreepView[], cell: number, pathEnd: number, now: number) {
  const k = cell / 33;
  const alive = new Set<number>();
  for (const c of [...list].sort((a, b) => a.y - b.y)) {
    alive.add(c.uid);
    const old = seen.get(c.uid);
    let hitAt = old?.hitAt ?? -1e9;
    if (old && c.hp < old.hp && now - hitAt > 420) hitAt = now;
    const hit = now - hitAt < 90;
    const frame = hit ? 8 : Math.floor(now / 100 + c.uid * 3) % 8;
    seen.set(c.uid, { key: c.key, x: c.x, y: c.y, dist: c.dist, hp: c.hp, hitAt, flip: c.right, frame, alpha: c.alpha });
    const x = c.x * cell, y = (c.y + 0.4) * cell;
    // health is the ring under the feet
    const rx = cell * (c.key === 'B' ? 1.1 : 0.55), ry = rx * 0.4, part = Math.max(0, Math.min(1, c.hp / c.maxHp));
    ctx.lineWidth = Math.max(2, cell * 0.14);
    ctx.strokeStyle = '#0a1016aa';
    ctx.beginPath();
    ctx.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2);
    ctx.stroke();
    ctx.strokeStyle = part > 0.5 ? '#7ddc8a' : part > 0.25 ? '#ffd24a' : '#ff6a52';
    ctx.beginPath();
    ctx.ellipse(x, y, rx, ry, 0, Math.PI / 2, Math.PI / 2 + Math.PI * 2 * part);
    ctx.stroke();
    ctx.globalAlpha = c.alpha;
    creepFrame(ctx, c.key, frame, x, y, k, c.right);
    ctx.globalAlpha = 1;
  }
  for (const [uid, s] of seen) {
    if (alive.has(uid)) continue;
    seen.delete(uid);
    if (s.dist < pathEnd - 0.5 && dying.length < 60) dying.push({ ...s, at: now }); // it did not walk out
  }
  dying = dying.filter((s) => {
    const i = Math.floor((now - s.at) / DIE_FRAME);
    if (i >= 10) return false;
    ctx.globalAlpha = s.alpha;
    creepFrame(ctx, s.key, 9 + i, s.x * cell, (s.y + 0.4) * cell, k, s.flip);
    ctx.globalAlpha = 1;
    return true;
  });
}

// ---- level 4 motes, and the light that marks an upgrade ----
const grown = new Map<number, { id: string; at: number }>();
const UPGRADE = 700;

/** Notes a change of tower and returns how far it hops, in cells. */
export function upgradeHop(uid: number, id: string, now: number) {
  const old = grown.get(uid);
  if (!old) { grown.set(uid, { id, at: -1e9 }); return 0; }
  if (old.id !== id) grown.set(uid, { id, at: now });
  const u = (now - grown.get(uid)!.at) / UPGRADE;
  return u < 0.5 ? Math.sin(u * 2 * Math.PI) * 0.3 : 0;
}

export function drawUpgrade(ctx: CanvasRenderingContext2D, uid: number, x: number, y: number, cell: number, now: number) {
  const u = (now - (grown.get(uid)?.at ?? -1e9)) / UPGRADE;
  if (u >= 1) return;
  const cx = (x + 0.5) * cell, foot = (y + 0.9) * cell, w = cell * 1.1 * Math.sin(Math.min(1, u * 1.4) * Math.PI);
  ctx.globalAlpha = 0.45;
  ctx.fillStyle = '#ffd35a';
  ctx.fillRect(cx - w / 2, foot - cell * 3, w, cell * 3);
  ctx.globalAlpha = 0.8;
  ctx.fillStyle = '#fff8c8';
  ctx.fillRect(cx - w / 5, foot - cell * 3, w / 2.5, cell * 3);
  ctx.globalAlpha = 1;
  for (let i = 0; i < 8; i++) {
    const a = (i / 8) * Math.PI * 2, r = cell * (0.4 + u * 1.2), q = cell * 0.18 * (1 - u);
    const px = cx + Math.cos(a) * r, py = foot - cell * 0.6 + Math.sin(a) * r * 0.6;
    ctx.fillStyle = i % 2 ? '#ffd35a' : '#fff';
    ctx.fillRect(px - q, py - q / 3, q * 2, q * 0.66);
    ctx.fillRect(px - q / 3, py - q, q * 0.66, q * 2);
  }
}

/** Bits of the tower's element rising round a level 4 tower; half behind it, half in front. */
export function drawMotes(ctx: CanvasRenderingContext2D, id: string, x: number, y: number, cell: number, now: number, front: boolean) {
  const pal = PAL[id[0]] ?? PAL.X;
  for (let k = front ? 0 : 1; k < 8; k += 2) {
    const ph = (now / 1900 + k / 8) % 1;
    if (ph > 0.9) continue;
    const side = k % 4 < 2 ? -1 : 1;
    const px = (x + 0.5 + side * (0.45 + ((k * 7) % 5) * 0.07) + Math.sin(ph * 6.28 + k) * 0.08) * cell;
    const py = (y + 0.85 - ph * 1.4) * cell, r = cell * (ph < 0.55 ? 0.11 : 0.07);
    bit(ctx, px, py, r, pal[1]);
    bit(ctx, px, py, r * 0.45, pal[2]);
  }
}
