// Usage: node sens.mjs <ruleset>. Shakes every ability tower by +-30% and varies the firing window.
import { RULES, catalogue, strength, combos, towers, ASSUME } from './sim.mjs';
const name = process.argv[2];
let seed = 7; const rnd = () => (seed = (seed * 48271) % 2147483647) / 2147483647;
const builds = [2, 3, 4, 5, 6].flatMap((n) => combos(['L', 'D', 'W', 'F', 'N', 'E'], n));
const spread = [], worst = [], byN = {}, top = {};
for (let i = 0; i < 6; i++) {
  towers.forEach((t) => (t.noise = t.ability ? 0.7 + 0.6 * rnd() : 1));
  ASSUME.engage = [14, 20, 28][i % 3];
  const cat = catalogue(RULES[name]);
  const rows = builds.map((els) => ({ b: els.join(''), n: els.length, s: strength(els, RULES[name], cat) })).sort((a, b) => b.s - a.s);
  const med = rows[Math.floor(rows.length / 2)].s;
  spread.push(+(rows[0].s / med).toFixed(2)); worst.push(+(rows.at(-1).s / med).toFixed(2));
  rows.slice(0, 8).forEach((r) => (top[r.b] = (top[r.b] ?? 0) + 1));
  [2, 3, 4, 5, 6].forEach((n) => (byN[n] = (byN[n] ?? 0) + rows.find((r) => r.n === n).s / med / 6));
}
console.log(`== ${name} == best/median:`, spread.join(' '), '| worst/median:', worst.join(' '));
console.log('best by element count:', Object.entries(byN).map(([n, v]) => `${n}: ${v.toFixed(2)}`).join('  '));
console.log('builds in top 8 (of 6 trials):', Object.entries(top).sort((a, b) => b[1] - a[1]).slice(0, 8).map(([b, c]) => `${b} ${c}`).join(', '));
