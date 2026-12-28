const fs = require('fs');
const H = 'packages/site-app/src/global/components/Header_mb7ogqqn/';
const LOGO = '7a9638_fab9995da4aa4573a0caa48726cb6391~mv2.png';
// ---------- helpers ----------
function blocks(css) { // returns [{sel, start, end, media}] top-level and inside first @media
  const out = []; const mi = css.search(/\n@media[^{]*\{/);
  const re = /(^|\n)([ \t]*)(\.[^{}\n@]+?)\s*\{/g; let m;
  while ((m = re.exec(css))) {
    const st = m.index + m[1].length; let j = css.indexOf('{', st), d = 0;
    for (; j < css.length; j++) { if (css[j] === '{') d++; else if (css[j] === '}') { d--; if (!d) break; } }
    out.push({ sel: m[3].trim(), start: st, end: j + 1, media: mi >= 0 && st > mi }); re.lastIndex = j + 1;
  }
  return out;
}
function edit(css, pred, fn) { // fn(text, b) -> new text ('' removes)
  const bs = blocks(css).filter(pred).sort((a, b) => b.start - a.start);
  for (const b of bs) { const t = fn(css.slice(b.start, b.end), b); css = css.slice(0, b.start) + t + css.slice(b.end); }
  return css;
}
const setProp = (t, prop, val) => { const r = new RegExp('(\\n\\s*)' + prop.replace(/[-]/g, '\\-') + ':[^;\\n]*'); return r.test(t) ? t.replace(r, `$1${prop}: ${val}`) : t.replace(/\n(\s*)\}$/, `;\n$1    ${prop}: ${val}\n$1}`).replace(/;;/, ';'); };
// ---------- structure ----------
let s = fs.readFileSync(H + 'structure.jsx', 'utf8');
if (!s.includes('id="hdr-logo"')) {
  s = s.replace(/<WRichText\s+id="comp-my69cms03tl4"[\s\S]*?\/>/, `<Image id="hdr-logo" className="hdr-logo" displayMode={"fit"} image={{ name: "${LOGO}", uri: "${LOGO}", width: 900, height: 267, alt: "Alexis Nalbandian - Soluciones integrales en maquinarias", type: "Builder.Image" }} link={{ target: "_self", href: "/" }} />`);
  s = s.replace(/<SearchAutocompleteV2 id="comp-my6ag70oj4ur" className="comp-my6ag70oj4ur" \/>/, `<Button id="hdr-search" className="hdr-search" label={"🔍   Buscá tu herramienta más fácil"} link={{ target: "_self", href: "/search" }} />`);
  s = s.replace(/import \{ SearchAutocompleteV2 \}[^\n]*\n/, '');
  if (!s.includes("wixEditorElements/image'")) s = s.replace("import { Menu }", "import { Image } from '@origami-wrappers/wixEditorElements/image'\nimport { Menu }");
  fs.writeFileSync(H + 'structure.jsx', s);
}
// ---------- layout ----------
let L = fs.readFileSync(H + 'layout.css', 'utf8');
L = edit(L, b => b.sel === '.comp-my69cms03tl4', (t, b) => {
  t = t.replace('.comp-my69cms03tl4', '.hdr-logo');
  t = b.media ? setProp(setProp(t, 'width', '150px'), 'height', '44px') : setProp(setProp(t, 'width', '--spx(210)'), 'height', '--spx(62)');
  return setProp(t, 'margin-top', b.media ? '10px' : '--spx(14)').replace(/margin-bottom:[^;\n]*/, b.media ? 'margin-bottom: 10px' : 'margin-bottom: --spx(14)');
});
L = edit(L, b => b.sel === '.comp-my6ag70oj4ur', (t, b) => { t = t.replace('.comp-my6ag70oj4ur', '.hdr-search'); return b.media ? t : setProp(t, 'width', '36%'); });
L = edit(L, b => b.sel === '.comp-mu1byz6d' && !b.media, t => setProp(setProp(setProp(setProp(t, 'width', '100%'), 'margin-left', '--spx(0)'), 'margin-bottom', '--spx(0)'), 'justify-self', 'stretch'));
fs.writeFileSync(H + 'layout.css', L);
// ---------- style ----------
let S = fs.readFileSync(H + 'style.css', 'utf8');
S = edit(S, b => b.sel.startsWith('.comp-my69cms03tl4') || b.sel.startsWith('.comp-my6ag70oj4ur'), () => '');
S = edit(S, b => b.sel === '.comp-mu1byz6d .navbar' && !b.media, t => {
  t = t.replace('background-color: var(--wst-base-1-color)', 'background-color: #222A33').replace(/--container-align: end/, '--container-align: center');
  return t.replace(/radius: --spx\(3\)/g, 'radius: --spx(0)').replace(/padding-top: --spx\(6\)/, 'padding-top: --spx(10)').replace(/padding-bottom: --spx\(6\)/, 'padding-bottom: --spx(10)');
});
S = edit(S, b => b.sel === '.comp-mu1byz6d .item-label' && !b.media, t => setProp(t, 'color', '#FFFFFF'));
S = edit(S, b => (b.sel === '.comp-mu1byz6d .item.menu__item--selected .item-label' || b.sel === '.comp-mu1byz6d .item.menu__item--hover .item-label') && !b.media, t => setProp(t, 'color', '#F38200'));
S = edit(S, b => b.sel === '.comp-mu1byz6d .dropdown' && !b.media, t => setProp(t.replace('--dropdown-container-background: transparent', '--dropdown-container-background: #FFFFFF'), '--dropdown-container-box-shadow', '0px 8px 24px 0px rgba(0, 0, 0, 0.15)'));
if (!S.includes('.hdr-search {')) {
  const r4 = v => ['start-start', 'start-end', 'end-start', 'end-end'].map(k => `    border-${k}-radius: ${v};`).join('\n');
  const d = `.hdr-search {\n    --preset: baseButton;\n    background: #F3F0EB;\n${r4('999px')}\n    border-top: 1px solid #E2DCD3;\n    border-bottom: 1px solid #E2DCD3;\n    border-inline-start: 1px solid #E2DCD3;\n    border-inline-end: 1px solid #E2DCD3;\n    padding-top: 13px;\n    padding-bottom: 13px;\n    padding-inline-start: 22px;\n    padding-inline-end: 22px;\n    --content-horizontal-alignment: flex-start;\n}\n.hdr-search:hover {\n    background: #EBE5DC;\n}\n.hdr-search .label {\n    color: #5E5850;\n    text-align: start;\n    font: normal normal 500 15px/1.2em archivo;\n}`;
  const mi = S.search(/\n@media[^{]*\{/);
  const m = `    .hdr-search .label {\n        font: normal normal 500 13px/1.2em archivo;\n    }\n`;
  if (mi < 0) S += '\n' + d + '\n';
  else { const head = S.slice(mi).match(/\n@media[^{]*\{/)[0]; let desk = S.slice(0, mi), mob = S.slice(mi + head.length); const last = mob.lastIndexOf('}'); S = desk + '\n' + d + head + mob.slice(0, last) + m + mob.slice(last); }
}
fs.writeFileSync(H + 'style.css', S);
console.log('hdr ok');
