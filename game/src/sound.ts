// All sound is made in the browser: folk-instrument colours (plucked string, flute, wooden block, bronze drum)
// over a soft water bed. Placeholders until real recordings replace them.
const R = 22050, TAU = Math.PI * 2;
let ctx: AudioContext | null = null;
let master: GainNode;
let on = true;
try { on = localStorage.getItem('sixfold-sound') !== 'off'; } catch { /* storage can be blocked */ }

type Wave = Float32Array;
const make = (d: number, f: (t: number, i: number) => number): Wave => Float32Array.from({ length: Math.round(R * d) }, (_, i) => f(i / R, i));
const env = (t: number, d: number, k = 6, a = 0.005) => Math.min(1, t / a) * Math.exp((-k * t) / d);
const hz = (n: number) => 440 * 2 ** ((n - 69) / 12);
const noise = (d: number, w: number) => {
  const raw = make(d + w / R, () => Math.random() * 2 - 1), out = make(d, () => 0);
  let sum = 0;
  for (let i = 0; i < w; i++) sum += raw[i];
  for (let i = 0; i < out.length; i++) { out[i] = sum / w; sum += raw[i + w] - raw[i]; }
  return out;
};
const add = (to: Wave, at: number, x: Wave, g = 1) => { // wraps, so loops have no seam
  const s = Math.round(at * R);
  for (let i = 0; i < x.length; i++) to[(s + i) % to.length] += g * x[i];
};
const mix = (d: number, ...parts: [Wave, number, number?][]) => {
  const out = make(d, () => 0);
  for (const [x, g, at = 0] of parts) add(out, at, x.subarray(0, out.length - Math.round(at * R)), g);
  return out;
};
const sine = (f: number, d: number, k = 6) => make(d, (t) => Math.sin(TAU * f * t) * env(t, d, k));
const sweep = (a: number, b: number, d: number, k = 6, attack = 0.005) => {
  let p = 0;
  return make(d, (t) => { p += (TAU * (a + ((b - a) * t) / d)) / R; return Math.sin(p) * env(t, d, k, attack); });
};
const hiss = (d: number, w: number, k = 6, a = 0.005) => { const x = noise(d, w); return x.map((v, i) => v * env(i / R, d, k, a)); };
function pluck(f: number, d: number, damp = 0.996) {
  const n = Math.round(R / f), b = noise(n / R, 2);
  return make(d, (t, i) => {
    const j = i % n, v = b[j];
    b[j] = damp * 0.5 * (b[j] + b[(j + 1) % n]);
    return v * Math.min(1, (d - t) / 0.05);
  });
}
function flute(f: number, d: number) {
  let p = 0;
  const air = noise(d, 4);
  return make(d, (t, i) => {
    p += (TAU * f * (1 + 0.008 * Math.sin(TAU * 5.5 * t) * Math.min(1, t / 0.3))) / R;
    return (Math.sin(p) + 0.2 * Math.sin(2 * p) + 0.08 * air[i]) * Math.min(1, t / 0.07) * Math.min(1, (d - t) / 0.12);
  });
}
const wood = (f: number) => mix(0.12, [sine(f, 0.12, 8), 1], [sine(f * 2.4, 0.12, 12), 0.5]);
const drum = (f: number, d: number) => mix(d, [sweep(f, f * 0.45, d), 1], [hiss(d, 6, 30), 0.3]);
const bronze = (f: number, d: number) => mix(d, ...([[1, 1, 4], [2.76, 0.45, 7], [5.4, 0.2, 10], [8.9, 0.1, 14]] as const)
  .map(([m, g, k]): [Wave, number] => [sine(f * m, d, k), g]), [hiss(d, 10, 40), 0.4]);
const splash = (d = 0.16) => { const a = noise(d, 4), b = noise(d, 20); return a.map((v, i) => (v - b[i]) * env(i / R, d, 5, 0.03)); };

// Bamboo flute: breath at the attack, late vibrato, a quick grace note on long notes.
function sao(f: number, d: number, grace = 0) {
  let p = 0, last = 0;
  const air = noise(d, 3), chiff = noise(d, 2);
  return make(d, (t, i) => {
    const g = grace && t < 0.05 ? grace : f;
    const vib = Math.sin(TAU * 5.4 * t) * Math.min(1, Math.max(0, t - 0.1) / 0.25);
    p += (TAU * g * (1 + 0.01 * vib)) / R;
    const body = Math.sin(p) + 0.22 * Math.sin(2 * p) + 0.1 * Math.sin(3 * p) + 0.03 * Math.sin(4 * p);
    last += 0.5 * (body * (1 + 0.08 * vib) - last); // soften the edge
    return (last + (0.3 * air[i] + 0.5 * chiff[i] * Math.exp(-t * 40)) * (0.4 + 0.6 * Math.abs(Math.sin(p))))
      * Math.min(1, t / 0.04) * Math.min(1, (d - t) / 0.08);
  });
}

// The tune: four phrases of eight beats, as [MIDI note, beats]. It never drops below E5.
const TUNE: [number, number][][] = [
  [[81,.5],[81,.5],[81,1],[84,.5],[81,.5],[79,1],[76,.5],[79,.5],[81,.5],[84,.5],[81,2]],
  [[81,.5],[81,.5],[81,1],[86,.5],[84,.5],[81,1],[79,.5],[81,.5],[84,.5],[81,.5],[79,2]],
  [[84,.5],[84,.5],[84,1],[88,1],[86,1],[84,.5],[81,.5],[84,.5],[86,.5],[88,2]],
  [[81,.5],[81,.5],[81,1],[84,.5],[81,.5],[79,1],[76,.5],[79,.5],[81,.5],[79,.5],[81,1],[84,.5],[86,.5]],
];
const ZITHER = [[69, 76, 81, 76], [67, 74, 79, 74], [72, 76, 84, 76], [69, 76, 81, 79]]; // one figure per phrase
export type Mood = 'calm' | 'fight' | 'boss';
const BEAT = 60 / 132;

// Each note is made once and reused, so that building the loops does not stall a phone.
const notes = new Map<string, Wave>();
const note = (key: string, f: () => Wave) => notes.get(key) ?? notes.set(key, f()).get(key)!;

// The three moods have the same length, so they can play together and be faded one into another.
function music(mood: Mood) {
  const out = make(32 * BEAT, () => 0);
  const put = (beat: number, x: Wave, g: number) => add(out, beat * BEAT, x, g);
  TUNE.forEach((phrase, p) => {
    let at = p * 8;
    for (const [n, d] of phrase) {
      const x = note(`sao${n}/${d}`, () => sao(hz(n), d * BEAT * 0.95, d >= 1 ? hz(n + (n % 12 === 9 ? 3 : 2)) : 0));
      put(at, x, 0.28);
      put(at + 0.4, x, 0.05); // a little room around the flute
      put(at + 0.85, x, 0.025);
      at += d;
    }
    for (let k = 0; k < 8; k++) {
      const t = p * 8 + k;
      const zither = (i: number, d: number, damp?: number) => { const n = ZITHER[p][i % 4]; return note(`tranh${n}/${d}`, () => pluck(hz(n), d, damp)); };
      if (mood === 'calm') {
        put(t, zither(k, 0.9), 0.11);
        continue;
      }
      for (let q = 0; q < 2; q++) put(t + q / 2, zither(k * 2 + q, 0.35, 0.99), q ? 0.13 : 0.18);
      if (k % 2 === 0) put(t, drum(k % 4 ? 170 : 130, 0.18), k % 4 === 0 ? 0.2 : 0.11);
      put(t + 0.5, wood(900), 0.06);
      if (k === 3 || k === 7) put(t + 0.5, hiss(0.07, 2, 7), 0.09);
      if (mood === 'boss') {
        put(t + 0.5, drum(110, 0.24), 0.2);
        put(t + 0.75, drum(150, 0.14), 0.18);
        if (k === 0) put(t, bronze(147, 1.6), 0.18);
      }
    }
  });
  return out;
}
const water = () => { const x = noise(2 / 0.23, 15); return x.map((v, i) => v * (0.6 + 0.4 * Math.sin(TAU * 0.23 * (i / R)))); };

const recipes = {
  L: () => mix(0.22, [sine(hz(93), 0.22, 7), 1], [sine(hz(100), 0.22, 9), 0.5]),
  D: () => mix(0.22, [sweep(420, 150, 0.22, 6, 0.02), 1], [hiss(0.22, 12, 6), 0.3]),
  W: () => mix(0.16, [sweep(500, 1300, 0.09, 4), 1], [splash(), 0.8]),
  F: () => mix(0.2, [hiss(0.2, 2, 5, 0.03), 1.6], [sweep(220, 90, 0.2), 0.3]),
  N: () => mix(0.25, [pluck(hz(79), 0.25, 0.96), 1], [wood(700), 0.4]),
  E: () => mix(0.22, [drum(130, 0.22), 1], [wood(250), 0.3]),
  arrow: () => mix(0.16, [pluck(hz(86), 0.16, 0.95), 1], [hiss(0.08, 2), 0.3]),
  cannon: () => drum(100, 0.25),
  swim: () => splash(0.18),
  die: () => mix(0.3, [wood(285), 1], [splash(0.25), 1, 0.04]),
  build: () => mix(0.3, [wood(380), 1], [wood(520), 1, 0.15]),
  upgrade: () => mix(1.2, ...[74, 76, 79, 81, 86].map((n, k): [Wave, number, number] => [pluck(hz(n), 0.8), 0.6, k * 0.08])),
  leak: () => bronze(73, 1.2),
  boss: () => mix(2.4, [drum(90, 0.5), 1], [drum(90, 0.5), 1, 0.45], [drum(90, 0.5), 1, 0.9], [bronze(65, 1.1), 0.7, 1.3]),
};
export type Sound = keyof typeof recipes;

// loudness, shortest gap in seconds, and how many may sound at once
const RULE: Record<Sound, [number, number, number]> = {
  L: [0.16, 0.08, 3], D: [0.18, 0.08, 3], W: [0.2, 0.08, 3], F: [0.16, 0.08, 3], N: [0.18, 0.08, 3], E: [0.2, 0.08, 3],
  arrow: [0.16, 0.08, 3], cannon: [0.18, 0.1, 3], swim: [0.09, 0.07, 4], die: [0.28, 0.07, 4],
  build: [0.45, 0, 2], upgrade: [0.4, 0, 2], leak: [0.5, 0.25, 2], boss: [0.6, 1, 1],
};
const made = new Map<string, AudioBuffer>();
const playing = new Map<Sound, number>();
const lastAt = new Map<Sound, number>();

function buffer(name: string, f: () => Wave) {
  let b = made.get(name);
  if (!b) {
    const x = f(), peak = x.reduce((m, v) => Math.max(m, Math.abs(v)), 1e-6);
    b = ctx!.createBuffer(1, x.length, R);
    b.getChannelData(0).set(x.map((v) => v / peak));
    made.set(name, b);
  }
  return b;
}
function source(b: AudioBuffer, gain: number) {
  const s = ctx!.createBufferSource(), g = ctx!.createGain();
  s.buffer = b;
  g.gain.value = gain;
  s.connect(g).connect(master);
  return s;
}

export function play(name: Sound) {
  if (!on || ctx?.state !== 'running') return;
  const [gain, gap, most] = RULE[name], now = ctx.currentTime;
  if (now - (lastAt.get(name) ?? -9) < gap || (playing.get(name) ?? 0) >= most) return;
  lastAt.set(name, now);
  playing.set(name, (playing.get(name) ?? 0) + 1);
  const s = source(buffer(name, recipes[name]), gain);
  s.onended = () => playing.set(name, playing.get(name)! - 1);
  s.start();
}

const MOODS: Mood[] = ['calm', 'fight', 'boss'];
let beds: AudioBufferSourceNode[] = [];
let faders = new Map<Mood, GainNode>();
let current: Mood = 'calm';
/** Music and water run only while a match is on screen; the music follows what is happening. */
export function ambience(match: boolean, mood: Mood = 'calm') {
  const want = match && on && ctx?.state === 'running';
  if (want && !beds.length) {
    const start = ctx!.currentTime + 0.1;
    current = mood;
    const loop = (b: AudioBuffer, gain: number) => {
      const s = ctx!.createBufferSource(), g = ctx!.createGain();
      s.buffer = b;
      s.loop = true;
      g.gain.value = gain;
      s.connect(g).connect(master);
      s.start(start);
      beds.push(s);
      return g;
    };
    faders = new Map(MOODS.map((m) => [m, loop(buffer(`music-${m}`, () => music(m)), m === mood ? MUSIC : 0)]));
    loop(buffer('water', water), 0.07);
  } else if (!want && beds.length) {
    for (const s of beds) s.stop();
    beds = [];
  } else if (want && mood !== current) {
    current = mood;
    for (const [m, g] of faders) g.gain.setTargetAtTime(m === mood ? MUSIC : 0, ctx!.currentTime, 0.3);
  }
}
const MUSIC = 0.2;

/** Browsers only allow sound after a touch or key press. */
export function unlock() {
  if (!ctx) {
    ctx = new AudioContext();
    master = ctx.createGain();
    master.connect(ctx.createDynamicsCompressor()).connect(ctx.destination);
  }
  if (ctx.state !== 'running' && !document.hidden) void ctx.resume();
  MOODS.forEach((m, i) => setTimeout(() => buffer(`music-${m}`, () => music(m)), 200 * (i + 1)));
}
export const soundOn = () => on;
export function setSound(value: boolean) {
  on = value;
  master?.gain.setValueAtTime(value ? 1 : 0, ctx!.currentTime);
  try { localStorage.setItem('sixfold-sound', value ? 'on' : 'off'); } catch { /* not kept */ }
}
document.addEventListener('visibilitychange', () => { if (document.hidden) void ctx?.suspend(); else void ctx?.resume(); });
