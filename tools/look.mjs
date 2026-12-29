// The look of this course: the model is one small box, and the seven parts are rings around it.
// Each ring has one tick per lesson, so the picture is also the map of the course.
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { parts } from './course.mjs';

const main = parts.filter(p => p.n);
export const css = root => ['base.css', 'look.css'].map(f => readFileSync(join(root, 'assets', f), 'utf8')).join('\n');
export const top = [['calculator', 'Calculators'], ['patterns', 'Pattern finder'], ['glossary', 'Glossary'], ['review', 'Review']];

const R = n => 58 + n * 25, f = x => String(Math.round(x * 100) / 100);
const ring = (p, cls) => { const n = p.lessons.length, s = 2 * Math.PI * R(p.n) / n; return `<circle class="${cls}" r="${R(p.n)}" stroke-dasharray="${f(s - 3.4)} 3.4"/>`; };
// cur: the part to light up; at: the lesson inside it, counted from 1
export const rings = (cur = 0, at = 0, extra = '') => {
  let here = '';
  if (cur && at) { const p = main[cur - 1], c = 2 * Math.PI * R(cur), s = c / p.lessons.length; here = `<circle class="rh" r="${R(cur)}" stroke-dasharray="${f(s - 3.4)} ${f(c - s + 3.4)}" stroke-dashoffset="${f(-(at - 1) * s)}"/>`; }
  return `<svg class="rings"${extra} viewBox="-246 -246 492 492" aria-hidden="true"><g transform="rotate(-90)">${main.map(p => ring(p, `r r${p.n}${p.n === cur ? ' on' : ''}`)).join('')}${here}</g><rect class="core" x="-44" y="-44" width="88" height="88" rx="20"/><text class="ct" y="7" text-anchor="middle">model</text></svg>`;
};
export const art = p => p.part?.n ? `<div class="mark">${rings(p.part.n, p.n)}</div>` : `<div class="mark">${rings()}</div>`;

const groups = (p, title) => p.groups.map(([g, ids], i) => `<details${i ? '' : ' open'}><summary>${g}<small>${ids.length}</small></summary><ol class="map">${ids.filter(id => title[id]).map(id => `<li data-id="${id}"><a href="${id}.html">${title[id]}</a></li>`).join('')}</ol></details>`).join('');
export const homeParts = (ps, title) => `<section class="orbit"><div class="wrap ob"><div class="sky">${rings(1)}</div><div class="stops">${ps.map(p => `<section class="stop" data-n="${p.n}" aria-labelledby="h-${p.id}"><p class="where">Part ${p.n}</p>${rings(p.n)}<h2 id="h-${p.id}" class="big"><a href="part-${p.n}.html">${p.title}</a></h2><p class="blurb">${p.blurb}</p><div class="go"><a class="btn" href="${p.lessons[0]}.html">Start part ${p.n}</a><p class="prog" data-part="${p.lessons.join(' ')}">${p.lessons.length} lessons</p></div>${groups(p, title)}</section>`).join('')}</div></div></section>`;

export const chapter = (p, all, pages, plain) => {
  const i = all.indexOf(p), prev = all[i - 1], next = all[i + 1];
  return `<article class="chap"><header class="lh"><div class="lt0"><p class="where">Part ${p.n} of ${all.length}</p><h1>${p.title}</h1><p class="lead">${p.blurb}</p><div class="cta"><a class="btn" href="${p.lessons[0]}.html">Start part ${p.n}</a></div></div><div class="mark">${rings(p.n)}</div></header>
<p class="prog" data-part="${p.lessons.join(' ')}">${p.lessons.length} lessons</p>${p.groups.map(([g, ids]) => `<section class="cg"><h2>${g}</h2><ol class="plan">${ids.map(id => pages.find(y => y.id === id)).filter(Boolean).map(x => `<li data-id="${x.id}"><a href="${x.id}.html">${x.title}</a><p>${x.lead}</p></li>`).join('')}</ol></section>`).join('')}
<div class="pn">${prev ? `<a rel="prev" href="part-${prev.n}.html"><small>Part ${prev.n}</small>${prev.title}</a>` : ''}${next ? `<a rel="next" href="part-${next.n}.html"><small>Part ${next.n}</small>${next.title}</a>` : ''}</div></article>`;
};

export const home = {
  rings: () => rings(1, 0, ' id="map"'),
  picks: () => `<p class="picks" role="group" aria-label="Rings, from the inside out">${main.map(p => `<button type="button" data-n="${p.n}" data-t="${p.title}" data-l="${p.lessons.length}" aria-label="Ring ${p.n}: ${p.title}"${p.n === 1 ? ' aria-pressed="true"' : ' aria-pressed="false"'}>${p.n}</button>`).join('')}</p><p id="rsay" aria-live="polite"><a href="part-1.html">${main[0].title}</a><span>${main[0].lessons.length} lessons</span></p>`,
  // the first questions of the pattern finder itself
  ask: ({ pages }) => { const rows = [...pages.find(p => p.id === 'patterns').html.matchAll(/<tr>\s*<td>([\s\S]*?)<\/td>\s*<td>([\s\S]*?)<\/td>\s*<\/tr>/g)].slice(0, 5); if (rows.length < 5) throw new Error('pattern finder: no questions'); return `<ol class="ask">${rows.map(r => `<li><b>${r[1]}</b><span>${r[2]}</span></li>`).join('')}</ol>`; },
};
