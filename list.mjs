// Lists every picture of the live website, from the website's own files. Prints JSON.
const base = process.argv[2], text = async f => { const r = await fetch(base + 'js/' + f); if (!r.ok) throw new Error(f + ' ' + r.status); return r.text(); };
import { mkdtempSync, writeFileSync } from 'node:fs'; import { tmpdir } from 'node:os'; import { join } from 'node:path';
const dir = mkdtempSync(join(tmpdir(), 'site-')); writeFileSync(join(dir, 'package.json'), '{"type":"module"}');
for (const f of ['data.js', 'stairs.js', 'trees.js']) writeFileSync(join(dir, f), await text(f));
const d = await import(join(dir, 'data.js')), { LINE } = await import(join(dir, 'stairs.js')), { treeItems } = await import(join(dir, 'trees.js'));
const out = {};
for (const s of d.singles) out[s.slug] = s.items.map(i => ({ id: i.src.slice(4), file: i.src }));
out['ten-years'] = d.daily['ten-years'].dates.map(t => ({ id: t.slice(0, 10), file: `a/ten/day/${t.slice(0, 10)}.webp` }));
out['check-ins'] = d.daily['check-ins'].dates.map((t, i) => ({ id: String(i + 1), file: `a/check/near/n${String((i >> 1) + 1).padStart(3, '0')}.webp`, box: [i % 2 * 800, 0, 800, 1200] }));
out[d.portraits.slug] = Array.from({ length: d.portraits.count }, (_, i) => { const q = i % 12; return { id: String(i + 1), file: `a/portraits/near-${String(Math.floor(i / 12) + 1).padStart(2, '0')}.webp`, box: [q % 3 * 600, Math.floor(q / 3) * 398, 600, d.portraits.oddHeights[i] || 398] }; });
out['steps-of-the-post-office'] = LINE.map(n => ({ id: n, file: `a/steps/${n}.webp` }));
out['good-trees'] = treeItems.map(t => ({ id: t.src, file: t.src }));
console.log(JSON.stringify(out));
