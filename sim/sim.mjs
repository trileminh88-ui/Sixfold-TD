// Element TD headless balance simulator. Usage: node sim/sim.mjs [ruleset...]
// data.json is built from the 4.3b map by tools/extract.py. Everything in ASSUME is an estimate.
import fs from 'node:fs';
const { towers, waves } = JSON.parse(fs.readFileSync(new URL('./data.json', import.meta.url)));

const ASSUME = {
  creeps: 30, engage: 20 /* s of fire per wave */, waveTime: 30 /* s, for interest */,
  slots: 40, splash: 2.0, difficultyHp: 0.75, bountyRate: 1.097, startGold: 70,
  kindHp: { undead: 1.33, mechanical: 1.33, _: 1 }, otherKindHp: 1.15,
};
// counter[attack] = [element it beats, element that resists it]
const CYCLE = { L: ['D', 'E'], D: ['W', 'L'], W: ['F', 'D'], F: ['N', 'W'], N: ['E', 'F'], E: ['L', 'N'] };
const mult = (atk, arm, hi, lo) =>
  arm === 'C' ? (atk === 'C' ? 1 : 0.8) : atk === 'C' ? 1 : CYCLE[atk][0] === arm ? hi : CYCLE[atk][1] === arm ? lo : 1;

// Effective DPS of one tower, including a rough value for its special ability.
function model(t) {
  const base = t.dmg / t.cd, n = parseFloat((t.ability.match(/(\d{2,})\s*(damage|per)/) || [])[1] ?? (t.ability.match(/\*(\d+)/) || [])[1] ?? 0);
  const fam = (re) => re.test(t.name);
  const r = { dps: base * (t.splash ? ASSUME.splash : 1), slow: 0, armor: 0, amp: 0, buff: 0, clone: 0 };
  if (fam(/Ice Tower|Freezing|Sub-Zero/)) r.dps = (n * 3) / t.cd;
  else if (fam(/Electricity|Lightning|Energy/)) r.dps = n * 3.3 / t.cd;
  else if (fam(/Gunpowder|Mortar|Vulcan/)) r.dps = (n * 3 * 2) / t.cd;
  else if (fam(/Vapor|Mist|Steam/)) r.dps = (n * 5) / t.cd;
  else if (fam(/Mushroom|Toadstool|Fungus/)) r.dps = (n * 3) / t.cd;
  else if (fam(/Flame Tower|Solar|Sun Tower/)) r.dps = (n * 2) / t.cd;
  else if (fam(/Disease|Decay|Death/)) r.dps = (n * 2) / t.cd;
  else if (fam(/Poison|Pollution|Pestilence/)) r.dps = 0; // damage not stated in the map text
  else if (fam(/Quark|Electron|Atom/)) r.dps = base * 2;
  else if (fam(/Magic|Sorcery|Wizardry/)) r.dps = base * 2.4;
  else if (fam(/Hydro|Spout|Geyser/)) r.dps = base * 1.66;
  else if (fam(/Zealot|Fanatic/)) r.dps = base * 2.5;
  else if (fam(/Quaker|Earthshaker/)) r.dps = base + (n * 0.33 * 3) / t.cd;
  else if (fam(/Laser|Phasor/)) r.dps = (n * 1.5) / t.cd;
  else if (fam(/Impulse|Velocity/)) r.dps = (n * 0.8) / t.cd;
  else if (fam(/Hail|Comet/)) r.dps = base * 3;
  else if (fam(/Tidal|Tsunami|Drowning|Kraken/)) r.dps = base * 1.5;
  else if (fam(/Oblivion|Necromancy/)) r.dps = base * 1.6;
  else if (fam(/Radius|Orbit/)) r.dps = (n * 6) / t.cd;
  else if (fam(/Flamethrower|Flamespewer/)) r.dps = base * 2 + n;
  else if (fam(/Muck|Mire/)) r.dps = base * 3;
  if (fam(/Muck|Mire|Roots|Thorns|Nova|Windstorm|Monsoon/)) {
    r.slow = /30%/.test(t.ability) ? 0.3 : 0.1;
    if (fam(/Roots|Thorns/)) r.dps = (n * 3) / t.cd;
    if (fam(/Nova/)) r.dps = (n * 5) / t.cd;
    if (fam(/Windstorm|Monsoon/)) r.dps = n * 4;
  }
  if (fam(/Corrosion|Hydrochloric/)) { r.armor = +t.ability.match(/armor by (\d+)/)[1]; r.dps = (n * 3) / t.cd; }
  if (fam(/Enchantment|Incantation/)) r.armor = +t.ability.match(/armor by (\d+)/)[1];
  if (fam(/Voodoo|Witchcraft/)) r.amp = /30%/.test(t.ability) ? 0.3 : 0.1;
  if (fam(/Polar|Ice Age/)) r.amp = /15%/.test(t.ability) ? 0.15 : 0.05;
  if (fam(/Blacksmith|Forge|Foundry|Well|Spring|Waterfall/)) r.buff = +t.ability.match(/by (\d+)%/)[1] / 100;
  if (fam(/Trickery|Mirage|Eidolon/)) r.clone = Math.min(1, +t.ability.match(/lasts (\d+)/)[1] / 30);
  r.dps *= t.noise ?? 1;
  return r;
}

// Element level needed, and tier index inside its own ladder.
function tiers(t) {
  if (t.els.length === 6) return { lvl: 1, tier: 1 };
  const costs = t.els.length === 1 ? [50, 125, 450, 1500, 9100] : t.els.length === 2 ? [325, 750, 1900] : [1000, 3500];
  const i = Math.max(0, costs.indexOf(t.cost));
  return { lvl: t.els.length === 1 ? [1, 1, 2, 3, 3][i] : i + 1, tier: i + 1 };
}

export const RULES = {
  current: {
    hi: 2, lo: 0.5, hp: (w) => waves[w].hp,
    scale: () => 1, buff: (b) => b, buffSelf: 1,
    interest: (gold, rate) => Math.floor(gold * rate) + Math.floor(gold * rate), baseRate: 0.02, step: 0.01,
  },
  proposed: {
    hi: 2, lo: 0.5, hp: (w) => 75 * 1.14 ** w,
    scale: (t, tier) => (t.els.length === 1 ? [1, 3.125 / 5, 14.06 / 25, 58.6 / 125, 444 / 1875] : t.els.length === 2 ? [1, 2.9 / 5, 9.1 / 25] : [1, 4.4 / 5])[tier - 1] ?? 1,
    buff: (b) => ({ 0.15: 0.15, 0.3: 0.16, 1.2: 0.18 })[b], buffSelf: 0.5,
    interest: (gold, rate, bounty) => Math.floor(Math.min(gold * rate, bounty * 0.25)), baseRate: 0.04, step: 0.02,
  },
};

RULES.budget = {
  ...RULES.proposed,
  budget: { eff: 1.73, alpha: 0.2, lines: [1, 1.1, 1.2], helper: 0.5, support: 0.6, amp: (a) => a, slow: (s) => s, armor: (a) => a },
};

const half = { amp: (a) => a / 2, slow: (v) => v / 2, armor: (a) => a / 2 };
RULES.halfSupport = { ...RULES.budget, budget: { ...RULES.budget.budget, ...half } };
RULES.noStack = { ...RULES.budget, noStack: true };
RULES.noStackHalf = { ...RULES.halfSupport, noStack: true };

RULES.arrow70 = { ...RULES.noStackHalf, arrow: 0.7, periodic: 0.7 };
RULES.arrow55 = { ...RULES.noStackHalf, arrow: 0.55, periodic: 0.7 };

function catalogue(rules) {
  const arrows = [{ id: 'arrow', name: 'Arrow', cost: 7, els: [], type: 'C', m: { dps: 18, slow: 0, armor: 0, amp: 0, buff: 0, clone: 0 }, lvl: 0, plain: true }];
  for (const [c, d] of [[13, 54], [37, 162]]) arrows.push({ ...arrows[0], id: 'arrow' + c, cost: c, m: { ...arrows[0].m, dps: d } });
  const list = towers.filter((t) => t.cost !== 111).map((t) => {
    const { lvl, tier } = tiers(t), m = model(t), k = rules.scale(t, tier);
    m.dps *= k;
    if (m.buff) { m.buff = rules.buff(m.buff); m.dps *= rules.buffSelf; }
    if (rules.budget) {
      const B = rules.budget, role = m.buff || m.clone ? B.helper : m.slow || m.armor || m.amp ? B.support : 1;
      m.dps = t.cost * B.eff * (t.cost / 50) ** B.alpha * B.lines[Math.min(t.els.length, 3) - 1] * role * (t.ability ? t.noise ?? 1 : 1);
      if (m.amp) m.amp = B.amp(m.amp);
      if (m.slow) m.slow = B.slow(m.slow);
      if (m.armor) m.armor = B.armor(m.armor);
    }
    return { ...t, m, lvl, tier };
  });
  if (rules.arrow) for (const a of arrows) a.m = { ...a.m, dps: a.m.dps * rules.arrow };
  for (const t of list) if (t.els.length === 6) t.m.dps *= rules.periodic ?? 1;
  return [...arrows, ...list];
}

// Damage per second of the whole board against one armor type.
function power(board, armor, rules) {
  let total = 0, amp = 0, shred = 0, slow = 0; const dmg = [], buffs = []; let clones = 0;
  for (const t of board) {
    const d = t.m.dps * (t.plain ? 1 : mult(t.type, armor, rules.hi, rules.lo));
    total += d;
    if (t.m.buff) buffs.push(t.m.buff); else dmg.push(d);
    amp = Math.max(amp, t.m.amp); shred = Math.max(shred, t.m.armor); slow = Math.max(slow, t.m.slow);
    clones = Math.max(clones, t.m.clone);
  }
  dmg.sort((a, b) => b - a); buffs.sort((a, b) => b - a);
  buffs.slice(0, Math.ceil(dmg.length / 5)).forEach((b, i) => { for (const d of dmg.slice(i * 5, i * 5 + 5)) total += d * b; });
  total += (dmg[0] ?? 0) * clones;
  const boosts = [1 + amp, 2 - 0.94 ** shred, 1 / (1 - slow)];
  return total * (rules.noStack ? Math.max(...boosts) : boosts[0] * boosts[1] * boosts[2]);
}

function pickOrder(els) {
  const order = [];
  for (let lvl = 1; lvl <= 3; lvl++) for (const e of els) order.push(e);
  return order.slice(0, 11);
}

// Greedy player: buy whatever adds the most damage per gold against the next three waves.
function spend(state, cat, w, rules, need) {
  const next = waves.slice(w, w + 3).map((x) => x.armor);
  const score = (b) => next.reduce((s, a) => s + power(b, a, rules), 0) / next.length;
  const unlocked = cat.filter((t) => t.els.every((e) => (state.levels[e] ?? 0) >= t.lvl));
  for (let guard = 0; guard < 200; guard++) {
    const now = score(state.board);
    let best = null, dream = 0;
    const consider = (board, price) => {
      if (price <= 0) return;
      const ratio = (score(board) - now) / price;
      if (price > state.gold) { dream = Math.max(dream, ratio); return; }
      if (ratio > 0 && (!best || ratio > best.ratio)) best = { board, price, ratio };
    };
    // weakest tower per id is enough to evaluate upgrades and replacements
    const owned = [...new Map(state.board.map((t, i) => [t.id, i])).values()];
    for (const t of unlocked) {
      if (state.board.length < ASSUME.slots) { consider([...state.board, t], t.cost); }
      for (const i of owned) {
        const old = state.board[i];
        const upgrade = !old.plain && !t.plain && old.els.join() === t.els.join() && t.cost > old.cost;
        const price = upgrade ? t.cost - old.cost : t.cost - Math.floor(old.cost * (old.plain ? 1 : 0.75));
        if (t.cost > old.cost) { const b = state.board.slice(); b[i] = t; consider(b, price); }
      }
    }
    if (!best) return;
    const safe = need.every((n) => power(state.board, n.armor, rules) * ASSUME.engage > n.hp * 1.15);
    if (safe && dream > best.ratio * 1.25) return;
    state.board = best.board; state.gold -= best.price;
  }
}

// Returns the number of waves cleared without a leak when creep HP is multiplied by k.
export function play(els, k, rules, cat) {
  const a = playOrder(els, k, rules, cat);
  if (a.cleared === 60) return a;
  const b = playOrder([...els].reverse(), k, rules, cat);
  return b.cleared > a.cleared ? b : a;
}

function playOrder(els, k, rules, cat) {
  const state = { gold: ASSUME.startGold, board: [], levels: {} };
  const order = pickOrder(els); let rate = rules.baseRate, extra = 0;
  for (let w = 0; w < 60; w++) {
    if (w > 0 && w % 5 === 0) {
      const e = order.shift();
      if (e) state.levels[e] = (state.levels[e] ?? 0) + 1;
      else if (extra < 3) { rate += rules.step; extra++; }
    }
    const hpOf = (i) => rules.hp(i) * ASSUME.difficultyHp * (ASSUME.kindHp[waves[i].kind] ?? ASSUME.otherKindHp) * (i < 10 ? Math.min(k, 1) : k) * ASSUME.creeps;
    const hp = hpOf(w);
    spend(state, cat, w, rules, [w, w + 1].filter((i) => i < 60).map((i) => ({ armor: waves[i].armor, hp: hpOf(i) })));
    if (power(state.board, waves[w].armor, rules) * ASSUME.engage < hp) return { cleared: w, board: state.board };
    const bounty = Math.floor(ASSUME.bountyRate ** w) * ASSUME.creeps;
    state.gold += bounty;
    state.gold += rules.interest(state.gold, rate, bounty);
  }
  return { cleared: 60, board: state.board };
}

// Strength of a build = the largest creep HP multiplier it can still clear all 60 waves with.
export function strength(els, rules, cat) {
  let lo = 0.001, hi = 100;
  for (let i = 0; i < 16; i++) {
    const mid = Math.sqrt(lo * hi);
    if (play(els, mid, rules, cat).cleared === 60) lo = mid; else hi = mid;
  }
  return lo;
}

const combos = (arr, n) => (n === 0 ? [[]] : arr.flatMap((x, i) => combos(arr.slice(i + 1), n - 1).map((c) => [x, ...c])));

export { catalogue, combos, towers, ASSUME };

function run(name) {
  const rules = RULES[name], cat = catalogue(rules);
  const rows = [2, 3, 4, 5, 6].flatMap((n) => combos(['L', 'D', 'W', 'F', 'N', 'E'], n)).map((els) => {
    const s = strength(els, rules, cat);
    return { build: els.join(''), n: els.length, s, board: play(els, s, rules, cat).board, wall: play(els, s * 1.05, rules, cat).cleared + 1 };
  }).sort((a, b) => b.s - a.s);
  const med = rows[Math.floor(rows.length / 2)].s;
  console.log(`\n== ${name} ==  best/median = ${(rows[0].s / med).toFixed(2)}`);
  console.log('by element count (best, relative to median):', [2, 3, 4, 5, 6].map((n) => `${n}: ${(rows.find((r) => r.n === n).s / med).toFixed(2)}`).join('  '));
  console.log('top 8:', rows.slice(0, 8).map((r) => `${r.build} ${(r.s / med).toFixed(2)}`).join(', '));
  console.log('bottom 5:', rows.slice(-5).map((r) => `${r.build} ${(r.s / med).toFixed(2)}`).join(', '));
  const freq = {}; let slots = 0;
  for (const r of rows.slice(0, 15)) for (const t of r.board) { freq[t.name] = (freq[t.name] ?? 0) + 1; slots++; }
  console.log('most built in top 15:', Object.entries(freq).sort((a, b) => b[1] - a[1]).slice(0, 8).map(([n, c]) => `${n} ${Math.round((100 * c) / slots)}%`).join(', '));
  const walls = {}; rows.forEach((r) => (walls[r.wall] = (walls[r.wall] ?? 0) + 1));
  console.log('waves where builds fail first:', Object.entries(walls).sort((a, b) => b[1] - a[1]).slice(0, 5).map(([w, c]) => `wave ${w} (${c})`).join(', '));
  fs.writeFileSync(new URL(`./result-${name}.csv`, import.meta.url), 'build,elements,strength_vs_median,first_fail_wave\n' + rows.map((r) => `${r.build},${r.n},${(r.s / med).toFixed(3)},${r.wall}`).join('\n'));
}

if (process.argv[1]?.endsWith('sim.mjs')) (process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(RULES)).forEach(run);
