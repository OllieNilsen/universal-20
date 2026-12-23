// Draws the annotated derivations: node links.js   (needs Playwright)
// Each word: [word, note, types]. Links join positions in the flat list of types; `left` is the type that remains.
const { chromium } = require('playwright');
const FIGURES = {
  'mary-sleeps': [{ words: [['Mary', 'a name', ['d']], ['sleeps', 'needs a d on its left', ['dʳ', 's']]], links: [[0, 1]], left: 2, says: 'left over: s, a sentence' }],
  'red-books': [
    { words: [['red', 'lifted: needs n₀ on its right', ['n₁', 'n₀ˡ']], ['books', 'noun', ['n₀']]], links: [[1, 2]], left: 0, says: 'left over: n₁' },
    { words: [['books', 'noun', ['n₀']], ['red', 'basic: needs n₀ on its left', ['n₀ʳ', 'n₁']]], links: [[0, 1]], left: 2, says: 'left over: n₁' }],
  'these-books-red-three': [{ words: [['these', 'lifted', ['n₃', 'n₂ˡ']], ['books', 'noun', ['n₀']], ['red', 'basic', ['n₀ʳ', 'n₁']], ['three', 'basic', ['n₁ʳ', 'n₂']]], links: [[2, 3], [4, 5], [1, 6]], left: 0, says: 'left over: n₃' }],
  'books-red-these-three': [{ words: [['books', 'noun', ['n₀']], ['red', 'basic', ['n₀ʳ', 'n₁']], ['(three)', 'silent', ['n₁ʳ', 'n₂']], ['these', 'basic, hosts', ['n₂ʳ', 'n₃', 'uˡ']], ['three', 'its sound', ['u']]], links: [[0, 1], [2, 3], [4, 5], [7, 8]], left: 6, says: 'left over: n₃' }],
};
const W = 680, GAP = 46;
function draw({ words, links, left, says }, x0, width) {
  const gap = (width - words.reduce((n, w) => n + (w[2].length - 1) * GAP, 0)) / words.length, at = []; let x = x0, out = '';
  for (const [word, note, types] of words) {
    const span = (types.length - 1) * GAP, c = x + gap / 2 + span / 2, soft = word[0] === '(' ? ' fill="#777"' : '';
    out += `<text x="${c}" y="34" font-size="22" font-style="italic"${soft}>${word}</text><text x="${c}" y="55" font-size="12.5" fill="#555">${note}</text>`;
    types.forEach((t, i) => { at.push(x + gap / 2 + i * GAP); out += `<text x="${at.at(-1)}" y="94" font-size="24">${t}</text>`; });
    x += gap + span;
  }
  for (const [a, b] of links) {
    const outer = links.some(([c, d]) => a < c && d < b), y = 106, d = outer ? 50 : 24;
    out += `<path d="M${at[a]} ${y} V${y + d - 10} Q${at[a]} ${y + d} ${at[a] + 10} ${y + d} H${at[b] - 10} Q${at[b]} ${y + d} ${at[b]} ${y + d - 10} V${y}" fill="none" stroke="#1a5fb4" stroke-width="2"/>`;
  }
  const end = links.length > 1 && left === 0 ? 166 : 140;
  return out + `<path d="M${at[left]} 106 V${end}" stroke="#222" stroke-width="2"/><text x="${Math.max(x0 + 60, Math.min(x0 + width - 80, at[left]))}" y="${end + 18}" font-size="14">${says}</text>`;
}
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: W, height: 192 }, deviceScaleFactor: 2 });
  for (const [name, parts] of Object.entries(FIGURES)) {
    const H = name.startsWith('these') ? 192 : 168, w = W / Math.max(parts.length, name === 'mary-sleeps' ? 1.6 : 1);
    await p.setContent(`<body style="margin:0;background:#fff"><svg width="${W}" height="${H}" text-anchor="middle" font-family="Georgia,'DejaVu Serif',serif">${parts.map((f, i) => draw(f, parts.length > 1 ? i * w : (W - w) / 2, w)).join('')}</svg>`);
    await p.screenshot({ path: `${__dirname}/${name}.png`, clip: { x: 0, y: 0, width: W, height: H } });
  }
  await b.close();
})();
