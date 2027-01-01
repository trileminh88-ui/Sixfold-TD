// Every tower: price, stats, what it needs and what it grows into.
// The tree, cooldowns and skills follow Element TD 4.3b. Damage follows the round-2 budget in sim/:
//   dps = cost * 1.73 * (cost/50)^0.2 * line * role   (line: single 1, double 1.1, triple 1.2; buff helpers 0.5, debuffers 0.6)
import { ELEMENTS, ELEMENT_INFO, type Attack, type Element } from './data.ts';

export type Skill =
  | { t: 'plain' }
  | { t: 'helix'; radius: number; width: number }
  | { t: 'chain'; bounces: number; gain: number; jump: number }
  | { t: 'ramp'; step: number; max: number }
  | { t: 'lives'; every: number }
  | { t: 'fragments'; radius: number; spread: number }
  | { t: 'buff'; stat: 'damage' | 'speed'; amount: number; every: number; lasts: number; range: number }
  | { t: 'clone'; every: number; lasts: number }
  | { t: 'growing'; base: number; step: number; max: number }
  | { t: 'aftershock'; radius: number; second: number }
  | { t: 'toss'; chance: number; radius: number }
  | { t: 'missing'; cap: number }
  | { t: 'burn'; radius: number; lasts: number }
  | { t: 'boomerang'; width: number; reach: number }
  | { t: 'frenzy'; step: number; max: number }
  | { t: 'quake'; chance: number; radius: number; bonus: number }
  | { t: 'near' }
  | { t: 'far' }
  | { t: 'reload'; shots: number; time: number; manual: number }
  | { t: 'polar'; cut: number; amp: number; lasts: number }
  | { t: 'kill'; cap: number }
  | { t: 'orbs'; radius: number; time: number }
  | { t: 'napalm'; radius: number; share: number; lasts: number }
  | { t: 'curse'; amp: number; radius: number; lasts: number }
  | { t: 'slow'; slow: number; radius: number; lasts: number }
  | { t: 'shred'; armor: number; radius: number; lasts: number; dot: boolean }
  | { t: 'roots'; slow: number; radius: number; lasts: number }
  | { t: 'bounty'; extra: number }
  | { t: 'tornado'; slow: number; radius: number; lasts: number }
  | { t: 'multi'; targets: number }
  | { t: 'charge'; every: number; radius: number; levels: number }
  | { t: 'move'; every: number };

export interface TowerDef {
  id: string;
  vi: string;
  en: string;
  elements: Element[];
  attack: Attack;
  cost: number; // total spent to reach this tower from an empty cell
  dps: number; // balanced damage per second
  cooldown: number;
  range: number; // map units, 128 = one cell
  splash?: [number, number]; // [full damage radius, half damage radius]
  share: number; // about how many creeps one attack catches; dps is split over them
  level: number; // element level needed in every element of the tower
  tier: number; // 1, 2, 3... inside its own line, for drawing
  skill?: Skill;
  desc?: { vi: string; en: string };
}

export const TOWERS: Record<string, TowerDef> = {};
/** from[id] = towers it can be upgraded to; '' = an empty cell */
export const UPGRADES: Record<string, string[]> = { '': [] };

// rounded, so that a difference in Math.pow between browsers cannot change a game
const budget = (cost: number, line: number, role = 1) => Math.round(cost * 1.73 * (cost / 50) ** 0.2 * line * role * 100) / 100;
const add = (def: TowerDef, from: string[]) => {
  TOWERS[def.id] = def;
  UPGRADES[def.id] ??= [];
  for (const f of from) (UPGRADES[f] ??= []).push(def.id);
};

// ---- Arrow and cannon ----
const BASIC = [
  { cost: 7, dps: 5.7 },
  { cost: 13, dps: 9.7 },
  { cost: 37, dps: 27 },
];
for (const [kind, vi, en] of [['arrow', 'Cung', 'Arrow'], ['cannon', 'Pháo', 'Cannon']] as const) {
  const cannon = kind === 'cannon';
  const splash: [number, number] | undefined = cannon ? [100, 200] : undefined;
  BASIC.forEach((b, i) => add({
    id: `${kind}${i + 1}`, vi, en, elements: [], attack: 'C', cost: b.cost, dps: b.dps, cooldown: 1, range: 700,
    splash, share: cannon ? 2 : 1, level: 0, tier: i + 1,
    desc: cannon ? { vi: 'Lăn đá, nổ lan.', en: 'Rolls a rock, splash damage.' } : { vi: 'Bắn đơn mục tiêu.', en: 'Single target.' },
  }, [i ? `${kind}${i}` : '']));
  // The dead-end element variants of the third basic tower (111 gold).
  for (const e of ELEMENTS) add({
    id: `${kind}-${e}`, vi: `${vi} ${ELEMENT_INFO[e].vi}`, en: `${ELEMENT_INFO[e].en} ${en}`, elements: [e], attack: e, cost: 111, dps: budget(111, 1, 0.75), cooldown: 1, range: 700,
    splash, share: cannon ? 2 : 1, level: 1, tier: 4,
  }, [`${kind}3`]);
}

// ---- Single element ----
type Single = { vi: string; en: string; cooldown: number; range: number; splash?: [number, number]; share: number; power: number; desc: { vi: string; en: string } };
const SINGLE: Record<Element, Single> = {
  L: { vi: 'Voi', en: 'Elephant', cooldown: 0.66, range: 1100, share: 1, power: 0.74, desc: { vi: 'Bắn đơn, tầm xa nhất.', en: 'Single target, longest range.' } },
  D: { vi: 'Cú', en: 'Owl', cooldown: 1.5, range: 1000, share: 1, power: 0.71, desc: { vi: 'Đòn rất đau, đánh chậm.', en: 'Hits very hard, slow.' } },
  W: { vi: 'Cá chép', en: 'Carp', cooldown: 0.31, range: 800, splash: [140, 220], share: 3, power: 1.19, desc: { vi: 'Đánh nhanh, nổ lan.', en: 'Fast splash.' } },
  F: { vi: 'Ngựa hồng mao', en: 'Red-maned horse', cooldown: 0.31, range: 700, splash: [200, 320], share: 4, power: 1.45, desc: { vi: 'Đánh nhanh, lan rộng nhất, tầm ngắn.', en: 'Fast, widest splash, short range.' } },
  N: { vi: 'Nghê', en: 'Nghe', cooldown: 0.66, range: 900, share: 1, power: 0.91, desc: { vi: 'Bắn đơn, tầm xa.', en: 'Single target, long range.' } },
  E: { vi: 'Gà', en: 'Rooster', cooldown: 1, range: 750, splash: [180, 300], share: 4, power: 1.23, desc: { vi: 'Lan rộng.', en: 'Wide splash.' } },
};
const SINGLE_TIERS = [
  { cost: 50, level: 1 },
  { cost: 125, level: 1 },
  { cost: 450, level: 2 },
  { cost: 1500, level: 3 },
  { cost: 9100, level: 3 },
];
for (const e of ELEMENTS) {
  const s = SINGLE[e];
  SINGLE_TIERS.forEach((t, i) => add({
    id: `${e}${i + 1}`, vi: i === 4 ? `${s.vi} thuần chủng` : s.vi, en: i === 4 ? `Pure ${s.en}` : s.en,
    elements: [e], attack: e, cost: t.cost, dps: Math.round(budget(t.cost, 1) * s.power * 100) / 100, cooldown: s.cooldown, range: s.range,
    splash: s.splash, share: s.share, level: t.level, tier: i + 1, desc: s.desc,
  }, [i ? `${e}${i}` : '']));
}

// ---- Doubles and triples ----
type Line = {
  id: string; els: string; attack: Attack; vi: string; en: string; cooldown: number; range: number; share: number;
  role?: number; splash?: [number, number]; skill: (tier: number) => Skill; desc: { vi: string; en: string };
};
const pick = <T>(tier: number, ...v: T[]) => v[tier - 1];
const DOUBLES: Line[] = [
  { id: 'hotinh', els: 'LD', attack: 'L', vi: 'Hồ Tinh', en: 'Fox Spirit', cooldown: 1, range: 800, share: 1, role: 0.5, skill: (t) => ({ t: 'clone', every: 12, lasts: pick(t, 10, 20, 80) }), desc: { vi: 'Phân thân một trụ khác.', en: 'Clones another tower.' } },
  { id: 'bachtri', els: 'WL', attack: 'L', vi: 'Bạch Trĩ', en: 'White Pheasant', cooldown: 1.5, range: 900, share: 4, skill: () => ({ t: 'helix', radius: 250, width: 96 }), desc: { vi: 'Băng xuyên cả hàng quái, cuối đường thì nổ.', en: 'Ice pierces the line, bursts at the end.' } },
  { id: 'chimlac', els: 'LF', attack: 'F', vi: 'Chim Lạc', en: 'Lac Bird', cooldown: 1, range: 1000, share: 3.5, skill: () => ({ t: 'chain', bounces: 3, gain: 0.1, jump: 400 }), desc: { vi: 'Sét chuyền thêm 3 con, con sau đau hơn 10%.', en: 'Lightning chains 3 more, +10% each.' } },
  { id: 'kylan', els: 'LE', attack: 'L', vi: 'Kỳ Lân', en: 'Qilin', cooldown: 0.31, range: 700, share: 1, skill: () => ({ t: 'ramp', step: 0.5, max: 4 }), desc: { vi: 'Bám một con, mỗi đòn thêm 50% sát thương.', en: 'Locks on, +50% damage per hit.' } },
  { id: 'vanganh', els: 'LN', attack: 'N', vi: 'Vàng Anh', en: 'Oriole', cooldown: 1.5, range: 1000, share: 1, skill: (t) => ({ t: 'lives', every: pick(t, 3, 2, 1) }), desc: { vi: 'Hạ đủ số quái thì thêm 1 mạng.', en: 'Enough kills give +1 life.' } },
  { id: 'linhmieu', els: 'FD', attack: 'D', vi: 'Linh Miêu', en: 'Spirit Lynx', cooldown: 0.31, range: 900, share: 1, skill: () => ({ t: 'plain' }), desc: { vi: 'Đánh rất đau một mục tiêu.', en: 'Very high single-target damage.' } },
  { id: 'thoho', els: 'ED', attack: 'E', vi: 'Thổ Hổ', en: 'Earth Tiger', cooldown: 0.66, range: 1100, share: 5, skill: () => ({ t: 'fragments', radius: 250, spread: 250 }), desc: { vi: 'Bom nổ văng thêm 2 bom con.', en: 'Bomb splits into 2 more.' } },
  { id: 'trauvang', els: 'FE', attack: 'F', vi: 'Trâu Vàng', en: 'Golden Buffalo', cooldown: 1, range: 800, share: 1, role: 0.5, skill: (t) => ({ t: 'buff', stat: 'damage', amount: pick(t, 0.15, 0.16, 0.18), every: 12, lasts: 60, range: 700 }), desc: { vi: 'Tăng sát thương cho trụ khác.', en: 'Boosts another tower\'s damage.' } },
  { id: 'coctia', els: 'WD', attack: 'W', vi: 'Cóc Tía', en: 'Purple Toad', cooldown: 0.66, range: 1000, share: 3, skill: () => ({ t: 'growing', base: 150, step: 40, max: 400 }), desc: { vi: 'Bám một con, vũng độc to dần.', en: 'Locks on, poison pool keeps growing.' } },
  { id: 'ngutinh', els: 'WF', attack: 'W', vi: 'Ngư Tinh', en: 'Fish Demon', cooldown: 1, range: 900, share: 6, skill: () => ({ t: 'aftershock', radius: 450, second: 0.5 }), desc: { vi: 'Nổ rộng, rồi nổ thêm một phát nhỏ.', en: 'Wide blast, then a small one.' } },
  { id: 'kimquy', els: 'WE', attack: 'E', vi: 'Rùa Kim Quy', en: 'Golden Turtle', cooldown: 1, range: 800, share: 1.7, skill: () => ({ t: 'toss', chance: 1 / 3, radius: 250 }), desc: { vi: '3 đòn có 1 đòn hất tung quái, rơi xuống thì nổ.', en: '1 in 3 hits launches creeps; they blow up on landing.' } },
  { id: 'doi', els: 'DN', attack: 'D', vi: 'Dơi', en: 'Bat', cooldown: 0.31, range: 700, share: 1, skill: () => ({ t: 'missing', cap: 6 }), desc: { vi: 'Quái càng ít máu càng đau.', en: 'Less creep HP, more damage.' } },
  { id: 'phuonglua', els: 'FN', attack: 'F', vi: 'Phượng Lửa', en: 'Fire Phoenix', cooldown: 0.66, range: 800, share: 4, skill: () => ({ t: 'burn', radius: 250, lasts: 2 }), desc: { vi: 'Đốt cả nhóm quái.', en: 'Burns the whole group.' } },
  { id: 'moctinh', els: 'EN', attack: 'N', vi: 'Mộc Tinh', en: 'Tree Demon', cooldown: 1.5, range: 900, share: 5, skill: () => ({ t: 'boomerang', width: 128, reach: 900 }), desc: { vi: 'Phi vòng lá bay đi rồi vòng về.', en: 'Leaf ring flies out and back.' } },
  { id: 'bachxa', els: 'WN', attack: 'W', vi: 'Bạch Xà', en: 'White Snake', cooldown: 1, range: 800, share: 1, role: 0.5, skill: (t) => ({ t: 'buff', stat: 'speed', amount: pick(t, 0.15, 0.16, 0.18), every: 12, lasts: 60, range: 700 }), desc: { vi: 'Tăng tốc đánh cho trụ khác.', en: 'Boosts another tower\'s attack speed.' } },
];
const DOUBLE_COSTS = [325, 750, 1900];
for (const d of DOUBLES) {
  const els = [...d.els] as Element[];
  DOUBLE_COSTS.forEach((cost, i) => add({
    id: `${d.id}${i + 1}`, vi: d.vi, en: d.en, elements: els, attack: d.attack, cost, dps: budget(cost, 1.1, d.role), cooldown: d.cooldown, range: d.range,
    splash: d.splash, share: d.share, level: i + 1, tier: i + 1, skill: d.skill(i + 1), desc: d.desc,
  }, i ? [`${d.id}${i}`] : els.map((e) => `${e}2`)));
}

// parents: the three doubles a triple grows from, as in the original
const TRIPLES: (Line & { from: string[] })[] = [
  { id: 'giong', els: 'FEN', attack: 'E', vi: 'Thánh Gióng', en: 'Saint Giong', cooldown: 0.66, range: 700, share: 2, from: ['trauvang', 'phuonglua', 'moctinh'], skill: () => ({ t: 'quake', chance: 1 / 3, radius: 500, bonus: 1.5 }), desc: { vi: '3 đòn có 1 đòn dậm đất, trúng cả vùng.', en: '1 in 3 hits stomps the area.' } },
  { id: 'sontinh', els: 'LEN', attack: 'N', vi: 'Sơn Tinh', en: 'Mountain Lord', cooldown: 0.31, range: 900, share: 2, role: 0.6, splash: [100, 200], from: ['kylan', 'vanganh', 'moctinh'], skill: (t) => ({ t: 'shred', armor: pick(t, 1.5, 4), radius: 200, lasts: 3, dot: false }), desc: { vi: 'Phá giáp, trụ nào đánh vào cũng đau hơn.', en: 'Breaks armour for all towers.' } },
  { id: 'thangio', els: 'WLF', attack: 'W', vi: 'Thần Gió', en: 'Wind God', cooldown: 1, range: 800, share: 5, role: 0.6, from: ['bachtri', 'chimlac', 'ngutinh'], skill: (t) => ({ t: 'tornado', slow: pick(t, 0.05, 0.15), radius: 700, lasts: 3 }), desc: { vi: 'Lốc xoáy vừa gây đau vừa làm chậm.', en: 'Tornado damages and slows.' } },
  { id: 'thienloi', els: 'LFD', attack: 'D', vi: 'Thiên Lôi', en: 'Thunder God', cooldown: 1.5, range: 900, share: 6, from: ['hotinh', 'chimlac', 'linhmieu'], skill: () => ({ t: 'orbs', radius: 450, time: 1.4 }), desc: { vi: '2 cầu sét quay quanh trụ.', en: '2 lightning orbs circle the tower.' } },
  { id: 'truthoi', els: 'WED', attack: 'E', vi: 'Thần Trụ Trời', en: 'Sky Pillar God', cooldown: 1, range: 800, share: 4, role: 0.6, splash: [200, 320], from: ['thoho', 'coctia', 'kimquy'], skill: (t) => ({ t: 'slow', slow: pick(t, 0.05, 0.15), radius: 500, lasts: 3 }), desc: { vi: 'Làm chậm cả đám.', en: 'Slows the whole group.' } },
  { id: 'caolo', els: 'LED', attack: 'L', vi: 'Cao Lỗ', en: 'Cao Lo', cooldown: 0.31, range: 900, share: 1, from: ['hotinh', 'kylan', 'thoho'], skill: () => ({ t: 'near' }), desc: { vi: 'Quái càng gần càng đau.', en: 'Closer creeps take more.' } },
  { id: 'langlieu', els: 'WFE', attack: 'F', vi: 'Lang Liêu', en: 'Lang Lieu', cooldown: 1, range: 900, share: 1, from: ['trauvang', 'ngutinh', 'kimquy'], skill: () => ({ t: 'frenzy', step: 0.11, max: 2 }), desc: { vi: 'Đánh càng lâu càng nhanh.', en: 'Ramps up attack speed.' } },
  { id: 'thuytinh', els: 'WDN', attack: 'W', vi: 'Thủy Tinh', en: 'Water Lord', cooldown: 0.66, range: 800, share: 1, from: ['coctia', 'doi', 'bachxa'], skill: () => ({ t: 'kill', cap: 0.08 }), desc: { vi: 'Có tỉ lệ hạ luôn, quái yếu càng dễ dính.', en: 'Chance to kill outright, higher on weak creeps.' } },
  { id: 'longquan', els: 'WLN', attack: 'W', vi: 'Lạc Long Quân', en: 'Dragon Lord', cooldown: 0.31, range: 800, share: 2, from: ['bachtri', 'vanganh', 'bachxa'], skill: () => ({ t: 'charge', every: 10, radius: 300, levels: 10 }), desc: { vi: 'Đủ 10 đòn thì tung sóng lớn.', en: 'Big wave every 10 hits.' } },
  { id: 'chudongtu', els: 'WLE', attack: 'E', vi: 'Chử Đồng Tử', en: 'Chu Dong Tu', cooldown: 1, range: 900, share: 1, role: 0.6, from: ['bachtri', 'kylan', 'kimquy'], skill: (t) => ({ t: 'polar', cut: pick(t, 0.05, 0.15), amp: pick(t, 0.025, 0.075), lasts: 4 }), desc: { vi: 'Tạm rút máu, quái chịu thêm sát thương.', en: 'Drains HP for a while, more damage taken.' } },
  { id: 'antiem', els: 'WEN', attack: 'N', vi: 'Mai An Tiêm', en: 'Mai An Tiem', cooldown: 1, range: 700, share: 1, from: ['kimquy', 'moctinh', 'bachxa'], skill: () => ({ t: 'move', every: 3 }), desc: { vi: 'Trụ di chuyển được.', en: 'This tower can move.' } },
  { id: 'thachsanh', els: 'LFN', attack: 'L', vi: 'Thạch Sanh', en: 'Thach Sanh', cooldown: 1.5, range: 800, share: 5, role: 0.6, from: ['chimlac', 'vanganh', 'phuonglua'], skill: (t) => ({ t: 'slow', slow: pick(t, 0.05, 0.15), radius: 700, lasts: 3 }), desc: { vi: 'Nổ rộng, làm chậm.', en: 'Wide blast, slows.' } },
  { id: 'taoquan', els: 'FED', attack: 'F', vi: 'Táo Quân', en: 'Kitchen God', cooldown: 1, range: 900, share: 2.5, splash: [100, 200], from: ['linhmieu', 'thoho', 'trauvang'], skill: () => ({ t: 'napalm', radius: 250, share: 0.55, lasts: 3 }), desc: { vi: 'Quái trúng đòn, lúc chết sẽ nổ.', en: 'Hit creeps explode on death.' } },
  { id: 'cuoi', els: 'LDN', attack: 'D', vi: 'Chú Cuội', en: 'Cuoi', cooldown: 1, range: 1000, share: 2, splash: [100, 200], from: ['hotinh', 'vanganh', 'doi'], skill: () => ({ t: 'reload', shots: 7, time: 4, manual: 2 }), desc: { vi: 'Đòn cực đau, 7 đòn thì phải nạp. Chạm để nạp nhanh.', en: 'Huge hits, reloads after 7. Tap to speed up.' } },
  { id: 'thanmua', els: 'WLD', attack: 'L', vi: 'Thần Mưa', en: 'Rain God', cooldown: 0.31, range: 1000, share: 3, from: ['hotinh', 'bachtri', 'coctia'], skill: () => ({ t: 'multi', targets: 3 }), desc: { vi: 'Đánh 3 con một lúc.', en: 'Hits 3 at once.' } },
  { id: 'thachsung', els: 'LFE', attack: 'E', vi: 'Thạch Sùng', en: 'Gecko', cooldown: 1.5, range: 1000, share: 1, from: ['chimlac', 'kylan', 'trauvang'], skill: (t) => ({ t: 'bounty', extra: pick(t, 0.5, 1) }), desc: { vi: 'Quái do trụ hạ rơi thêm vàng.', en: 'Its kills drop extra gold.' } },
  { id: 'thanrung', els: 'EDN', attack: 'N', vi: 'Thần Rừng', en: 'Forest God', cooldown: 1, range: 800, share: 4, role: 0.6, from: ['thoho', 'doi', 'moctinh'], skill: (t) => ({ t: 'roots', slow: pick(t, 0.05, 0.15), radius: 375, lasts: 3 }), desc: { vi: 'Rễ cây làm chậm và rút máu.', en: 'Roots slow and drain.' } },
  { id: 'dighe', els: 'FDN', attack: 'D', vi: 'Mụ Dì Ghẻ', en: 'Wicked Stepmother', cooldown: 1, range: 800, share: 1, role: 0.6, from: ['linhmieu', 'doi', 'phuonglua'], skill: (t) => ({ t: 'curse', amp: pick(t, 0.05, 0.15), radius: 300, lasts: 3 }), desc: { vi: 'Quái đứng gần mục tiêu bị đau thêm.', en: 'Creeps near the target take more.' } },
  { id: 'sodua', els: 'WFN', attack: 'N', vi: 'Sọ Dừa', en: 'Coconut Boy', cooldown: 0.66, range: 1100, share: 1, from: ['ngutinh', 'phuonglua', 'bachxa'], skill: () => ({ t: 'far' }), desc: { vi: 'Quái càng xa càng đau.', en: 'Farther creeps take more.' } },
  { id: 'matroi', els: 'WFD', attack: 'F', vi: 'Ma Trơi', en: 'Will-o-wisp', cooldown: 1, range: 800, share: 3, role: 0.6, from: ['linhmieu', 'coctia', 'ngutinh'], skill: (t) => ({ t: 'shred', armor: pick(t, 1.5, 4), radius: 250, lasts: 3, dot: true }), desc: { vi: 'Bào giáp, đốt cả vùng.', en: 'Shreds armour, burns the area.' } },
];
const TRIPLE_COSTS = [1000, 3500];
for (const d of TRIPLES) {
  TRIPLE_COSTS.forEach((cost, i) => add({
    id: `${d.id}${i + 1}`, vi: d.vi, en: d.en, elements: [...d.els] as Element[], attack: d.attack, cost, dps: budget(cost, 1.2, d.role), cooldown: d.cooldown, range: d.range,
    splash: d.splash, share: d.share, level: i + 1, tier: i + 1, skill: d.skill(i + 1), desc: d.desc,
  }, i ? [`${d.id}${i}`] : d.from.map((p) => `${p}1`)));
}

// ---- Periodic: needs all six elements ----
add({
  id: 'periodic', vi: 'Tháp Ngũ Hành', en: 'Periodic Tower', elements: [...ELEMENTS], attack: 'C', cost: 11225, dps: budget(11225, 1.2, 0.7), cooldown: 1, range: 800,
  splash: [100, 200], share: 2, level: 1, tier: 1, desc: { vi: 'Đủ 6 hệ mới xây được.', en: 'Needs all six elements.' },
}, ['']);

// A tower id may be built as an upgrade of another at the price difference.
export const upgradePrice = (from: string, to: string) => TOWERS[to].cost - (from ? TOWERS[from].cost : 0);

/**
 * Measured correction so that a tower really deals about what its budget says, given how its skill plays out on the path.
 * Keyed by line; made with test/measure.ts.
 */
export const CALIBRATION: Record<string, number> = {
  arrow: 1.03, cannon: 1.03, L: 1.01, D: 1.06, W: 1.09, F: 1.07, N: 1.01, E: 1.11, hotinh: 1.04, bachtri: 0.81, chimlac: 0.78, kylan: 0.78, vanganh: 1.06, linhmieu: 1.03, thoho: 0.53, trauvang: 1.04, coctia: 1.02, ngutinh: 0.79, kimquy: 0.69, doi: 0.84, phuonglua: 2.32, moctinh: 1.82, bachxa: 1.04, giong: 0.44, sontinh: 0.97, thangio: 0.44, thienloi: 1.91, truthoi: 0.54, caolo: 1.21, langlieu: 0.4, thuytinh: 0.76, longquan: 0.52, chudongtu: 0.99, antiem: 1.05, thachsanh: 0.46, taoquan: 1.25, cuoi: 1.49, thanmua: 1.03, thachsung: 1.06, thanrung: 1.38, dighe: 0.97, sodua: 0.75, matroi: 1.3, periodic: 1.05,
};
export const lineOf = (id: string) => id.replace(/\d+$/, '');
