const fs = require('fs'); const H = 'packages/site-app/src/global/components/Header_mb7ogqqn/';
function blocks(css, sel) { const out = []; let i = 0; const key = sel + ' {'; while ((i = css.indexOf(key, i)) >= 0) { if (i > 0 && !/\s/.test(css[i - 1])) { i++; continue; } let d = 0, j = css.indexOf('{', i); for (; j < css.length; j++) { if (css[j] === '{') d++; else if (css[j] === '}') { d--; if (!d) break; } } out.push([i, j + 1]); i = j + 1; } return out; }
function edit(css, sel, fn) { const bs = blocks(css, sel); if (!bs.length) throw new Error('no ' + sel); for (let k = bs.length - 1; k >= 0; k--) { const [a, b] = bs[k]; css = css.slice(0, a) + fn(css.slice(a, b), k) + css.slice(b); } return css; }
const rep = (b, a, c) => { if (!b.includes(a)) throw new Error('missing ' + a + ' in ' + b.slice(0, 40)); return b.replace(a, c); };
let s = fs.readFileSync(H + 'structure.jsx', 'utf8');
const tag = '<SearchAutocompleteV2 id="comp-my6ag70oj4ur" className="comp-my6ag70oj4ur" />';
if (s.split(tag).length === 2 && s.indexOf(tag) > s.indexOf('comp-my6aalqiunpz')) {
  s = s.replace(/\n\s*<SearchAutocompleteV2 id="comp-my6ag70oj4ur" className="comp-my6ag70oj4ur" \/>/, '');
  s = s.replace('                <BoxContainer\n                    id="comp-my6aalqiunpz"', '                ' + tag + '\n                <BoxContainer\n                    id="comp-my6aalqiunpz"');
  if (!s.includes(tag)) throw new Error('search not reinserted');
}
fs.writeFileSync(H + 'structure.jsx', s);
let l = fs.readFileSync(H + 'layout.css', 'utf8');
l = edit(l, '.comp-mdr142kt', b => b.replace('grid-template-rows: min-content 1fr;', 'grid-template-rows: min-content min-content 1fr;'));
l = edit(l, '.comp-mu1byz6d', (b, k) => { if (k) return b; b = rep(b, 'grid-row: 2 / 3', 'grid-row: 3 / 4'); b = rep(b, 'justify-self: end', 'justify-self: start'); b = b.replace(/margin-right: --spx\([\d.]+\)/, 'margin-right: --spx(0)').replace(/margin-left: --spx\([\d.]+\)/, 'margin-left: --spx(28)').replace(/width: --spx\(\d+\)/, 'width: --spx(900)').replace(/margin-top: --spx\([\d.]+\)/, 'margin-top: --spx(0)').replace(/margin-bottom: --spx\([\d.]+\)/, 'margin-bottom: --spx(8)'); return b; });
l = edit(l, '.comp-my6aalqiunpz', (b, k) => k ? b : b.replace('margin-right: --spx(20)', 'margin-right: --spx(250)'));
l = edit(l, '.comp-my6aals5ko0p', (b, k) => k ? b : b.replace('width: --spx(120)', 'width: --spx(44)').replace('height: --spx(60)', 'height: --spx(44)').replace('align-self: start', 'align-self: center').replace('margin-right: --spx(0)', 'margin-right: --spx(8)'));
l = edit(l, '.comp-my6ab19kpeuc', (b, k) => k ? b : b.replace('width: --spx(120)', 'width: --spx(60)').replace('height: --spx(60)', 'height: --spx(44)').replace('align-self: start', 'align-self: center').replace('order: 1', 'order: 2'));
const sd = `.comp-my6ag70oj4ur {
    --spx-ref-width: 1280;
    --spx-resolver-type: scale;
    width: 32%;
    height: auto;
    min-width: 0px;
    grid-row: 2 / 3;
    grid-column: 1 / 2;
    align-self: center;
    justify-self: center;
    margin-top: --spx(0);
    margin-bottom: --spx(0);
    margin-left: --spx(0);
    margin-right: --spx(0);
    position: relative;
    visibility: visible
}`;
const sm = `.comp-my6ag70oj4ur {
        --spx-ref-width: 390;
        --spx-resolver-type: scale;
        width: 90%;
        height: auto;
        min-width: 0px;
        grid-row: 3 / 4;
        grid-column: 1 / 2;
        align-self: center;
        justify-self: center;
        margin-top: 0px;
        margin-bottom: 12px;
        margin-left: 0px;
        margin-right: 0px;
        position: relative;
        visibility: visible
    }`;
l = edit(l, '.comp-my6ag70oj4ur', (b, k) => k ? sm : sd);
fs.writeFileSync(H + 'layout.css', l);
let st = fs.readFileSync(H + 'style.css', 'utf8');
st = st.replace(/\n\.comp-my6ag70oj4ur \.button\.search-button[^}]*\}/g, '').replace(/\n\.comp-my6ag70oj4ur \.button\.search-button \.label[^}]*\}/g, '');
const btn = `
.comp-my6ag70oj4ur .button.search-button {
    --spx-ref-width: 1280;
    --spx-resolver-type: scale;
    background: #F3F0EB;
    border-top: 1px solid #E6E0D8;
    border-bottom: 1px solid #E6E0D8;
    border-inline-start: 1px solid #E6E0D8;
    border-inline-end: 1px solid #E6E0D8;
    border-start-start-radius: 24px;
    border-start-end-radius: 24px;
    border-end-start-radius: 24px;
    border-end-end-radius: 24px;
    padding-top: 10px;
    padding-bottom: 10px;
    padding-inline-start: 18px;
    padding-inline-end: 18px;
    --content-horizontal-alignment: space-between;
    --icon-position: row-reverse
}
.comp-my6ag70oj4ur .button.search-button .label {
    --spx-ref-width: 1280;
    --spx-resolver-type: scale;
    color: var(--wst-shade-3-color);
    font: var(--wst-paragraph-2-font)
}`;
const i = st.indexOf('\n@media (--variants-mqxfr2bo1) {');
st = i >= 0 ? st.slice(0, i) + btn + st.slice(i) : st + btn;
fs.writeFileSync(H + 'style.css', st);
const mp = 'packages/site-app/src/global/menus/CUSTOM_MAIN_MENU.json';
const m = JSON.parse(fs.readFileSync(mp, 'utf8'));
m.items = m.items.filter(x => x.label !== 'Blog').map(x => x.label === 'Noticias' ? { label: 'Noticias', link: { target: '_self', href: '/blog' } } : x);
fs.writeFileSync(mp, JSON.stringify(m, null, 2));
console.log('hdr ok');
