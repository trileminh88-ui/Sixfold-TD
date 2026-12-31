// Writes the round-2 target stats (rule set "arrow70") per tower.
import fs from 'node:fs';
import { RULES, catalogue } from './sim.mjs';
const now = Object.fromEntries(catalogue(RULES.current).map((t) => [t.id, t.m]));
const pct = (v) => (v ? Math.round(v * 1000) / 10 + '%' : '');
const rows = catalogue(RULES.arrow70).map((t) => [t.name, t.els.join(''), t.cost, Math.round(now[t.id].dps), Math.round(t.m.dps), pct(t.m.slow), t.m.armor || '', pct(t.m.amp), pct(t.m.buff)].join(','));
fs.writeFileSync(new URL('./towers-round2.csv', import.meta.url), 'tower,elements,cost,effective_dps_4.3b_estimate,effective_dps_round2,slow,armor_reduction,amplify,buff\n' + rows.join('\n'));
console.log(rows.length);
for (const n of ['Death Tower', 'Wizardry Tower', 'Vapor Tower', 'Steam Tower', 'Pure Light']) console.log(rows.find((r) => r.startsWith(n + ',')));
