// Draws the annotated derivations: node links.js   (needs Playwright)
// Each word: [word, note, types]. Links join positions in the flat list of types; `left` is the type that remains.
const { chromium } = require('playwright');
const FIGURES = {
  'mary-sleeps': [{ words: [['Mary', 'a name', ['d']], ['sleeps', 'needs a d on its left', ['dʳ', 's']]], links: [[0, 1]], left: 2, says: 'left over: s, a sentence' }],
  'yoruba': [{ words: [['books', 'noun', ['n₀']], ['red', 'needs n₀', ['n₀ʳ', 'n₁']], ['three', 'needs n₁', ['n₁ʳ', 'n₂']], ['these', 'needs n₂', ['n₂ʳ', 'n₃']]], links: [[0, 1], [2, 3], [4, 5]], left: 6, says: 'left over: n₃' }],
  'red-books': [{ words: [['red', 'the same type as before', ['n₀ʳ', 'n₁']], ['books', 'lifted: needs an adjective', ['n₁ʳ', 'n₀ʳʳ', 'n₁']]], links: [[1, 2], [0, 3]], left: 4, says: 'left over: n₁' }],
  'dem-n-a-num': [{ words: [['these', '', ['n₂ʳ', 'n₃']], ['books', '', ['n₀']], ['red', '', ['n₀ʳ', 'n₁']], ['three', 'lifted: takes these', ['n₁ʳ', 'n₃ʳ', 'n₂ʳʳ', 'n₃']]], links: [[2, 3], [4, 5], [1, 6], [0, 7]], left: 8, says: 'left over: n₃' }],
  'english': [{ words: [['these', '', ['n₂ʳ', 'n₃']], ['three', '', ['n₁ʳ', 'n₂']], ['red', '', ['n₀ʳ', 'n₁']], ['books', 'lifted to the top', ['n₁ʳ', 'n₀ʳʳ', 'n₂ʳ', 'n₁ʳʳ', 'n₃ʳ', 'n₂ʳʳ', 'n₃']]], links: [[5, 6], [4, 7], [3, 8], [2, 9], [1, 10], [0, 11]], left: 12, says: 'left over: n₃' }],
  'detour': [{ words: [['books', 'noun', ['n₀']], ['red', '', ['n₀ʳ', 'n₁']], ['(three)', 'silent', ['n₁ʳ', 'n₂']], ['these', 'hosts', ['n₂ʳ', 'n₃', 'u']], ['three', 'its sound', ['uʳ']]], links: [[0, 1], [2, 3], [4, 5], [7, 8]], left: 6, says: 'left over: n₃' }],
};
// The clauses come from python/clauses.py, which checks them. Here each need is linked to what meets it.
const level = t => t.split('ʳ').length - 1, base = t => t.replace(/ʳ/g, '');
function link(words) {
  const types = words.flatMap(w => w[2]), open = [], links = [];
  types.forEach((t, i) => { const j = open.at(-1); if (j !== undefined && base(types[j]) === base(t) && level(t) === level(types[j]) + 1) links.push([open.pop(), i]); else open.push(i); });
  if (open.length !== 1) throw 'not a clause';
  return { words, links, left: open[0], says: 'left over: ' + types[open[0]], gap: 38 };
}
const clauses = JSON.parse(require('child_process').execFileSync('python3', [`${__dirname}/../python/clauses.py`, '--pictures']));
for (const [name, words] of Object.entries(clauses)) FIGURES[name] = [link(words)];
// The one lifting rule (ONE_RULE.md). Clause levels, from the inside: v, o object, a adverb, s subject, f finite auxiliary, c clause.
const ONE_RULE = {
  'open-lift': 'books|noun|n₀; red||n₀ʳ n₁; these||n₂ʳ n₃; three|lifted: takes these first|n₃ʳ n₂ʳʳ n₁ʳ n₃',
  'one-jeg-saa-n-ikke': 'jeg|topic|fʳ c; så||v; ’n||vʳ o; ikke|lifted: takes the topic|oʳ cʳ fʳʳ c',
  'one-jeg-har-ikke-sett-n': 'jeg|topic|fʳ c; har||aʳ f; ikke||oʳ a; sett||v; ’n|lifted to the top|vʳ aʳ oʳʳ fʳ aʳʳ cʳ fʳʳ c',
  'one-at-jeg-ikke-saa-n': 'at||sʳ c; jeg||aʳ s; ikke||oʳ a; så||v; ’n|lifted to the top|vʳ aʳ oʳʳ sʳ aʳʳ cʳ sʳʳ c',
  'one-kysset-har-jeg-henne-ikke': 'kysset||v; har||sʳ f; jeg||aʳ s; henne||vʳ o; ikke|lifted: takes jeg and har before v|oʳ vʳʳ sʳ aʳʳ fʳ sʳʳ vʳ f',
  'one-jeg-saa-ikke-ola': 'jeg|topic|fʳ c; så||v; ikke||oʳ a; Ola|lifted: takes ikke before v|aʳ oʳʳ vʳ cʳ fʳʳ c',
};
for (const [name, text] of Object.entries(ONE_RULE)) FIGURES[name] = [link(text.split('; ').map(w => { const [word, note, types] = w.split('|'); return [word, note, types.split(' ')]; }))];
const STEP = 18, depth = (links, [a, b]) => 24 + STEP * Math.max(0, ...links.filter(([c, d]) => a < c && d < b).map(l => (depth(links, l) - 24) / STEP + 1));
function draw({ words, links, left, says, gap: GAP = 44 }, x0, width) {
  const gap = (width - words.reduce((n, w) => n + (w[2].length - 1) * GAP, 0)) / words.length, at = []; let x = x0, out = '';
  for (const [word, note, types] of words) {
    const span = (types.length - 1) * GAP, c = x + gap / 2 + span / 2, soft = word[0] === '(' ? ' fill="#777"' : '';
    out += `<text x="${c}" y="34" font-size="22" font-style="italic"${soft}>${word}</text><text x="${c}" y="55" font-size="12.5" fill="#555">${note}</text>`;
    types.forEach((t, i) => { at.push(x + gap / 2 + i * GAP); out += `<text x="${at.at(-1)}" y="94" font-size="24">${t}</text>`; });
    x += gap + span;
  }
  for (const [a, b] of links) {
    const y = 106, d = depth(links, [a, b]);
    out += `<path d="M${at[a]} ${y} V${y + d - 10} Q${at[a]} ${y + d} ${at[a] + 10} ${y + d} H${at[b] - 10} Q${at[b]} ${y + d} ${at[b]} ${y + d - 10} V${y}" fill="none" stroke="#1a5fb4" stroke-width="2"/>`;
  }
  const covered = links.filter(([a, b]) => a < left && left < b), end = Math.max(140, 120 + Math.max(...links.map(l => depth(links, l))));
  if (covered.length) throw 'the type left over is under a link';
  return out + `<path d="M${at[left]} 106 V${end}" stroke="#222" stroke-width="2"/><text x="${Math.max(x0 + 60, Math.min(x0 + width - 80, at[left]))}" y="${end + 18}" font-size="14">${says}</text>`;
}
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1000, height: 300 }, deviceScaleFactor: 2 });
  for (const [name, parts] of Object.entries(FIGURES)) {
    const W = parts[0].gap ? 860 : 680;
    const H = Math.max(166, 146 + Math.max(...parts.flatMap(f => f.links.map(l => depth(f.links, l))))), w = W / Math.max(parts.length, ['mary-sleeps', 'red-books'].includes(name) ? 1.5 : 1);
    await p.setContent(`<body style="margin:0;background:#fff"><svg width="${W}" height="${H}" text-anchor="middle" font-family="Georgia,'DejaVu Serif',serif">${parts.map((f, i) => draw(f, parts.length > 1 ? i * w : (W - w) / 2, w)).join('')}</svg>`);
    await p.screenshot({ path: `${__dirname}/${name}.png`, clip: { x: 0, y: 0, width: W, height: H } });
  }
  await b.close();
})();
