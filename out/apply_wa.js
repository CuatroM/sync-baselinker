const fs = require('fs');
const P = 'packages/site-app/src/pages/';
const PAGES = ['(home)', 'acerca-de', 'cart', 'contacto', 'productos', 'search', 'serviciotecnico', 'trabaja-con-nosotros', 'thank-you',
  'blog/[builder-blog]', 'blog/[builder-post]', 'category/[category-page-builder]', 'product-page/[product-page-builder]'];
const URL = 'https://wa.me/5493515478486?text=' + encodeURIComponent('Hola, quiero hacer una consulta');
const JSX = `viewportLayer={[<Button id="wa-float" className="wa-float" label={"💬 WhatsApp"} link={{ type: "ExternalLink", id: "dataItem-wa-float", url: ${JSON.stringify(URL)}, target: "_blank" }} />]}\n            `;
const lay = (ref, m) => `.wa-float {\n    --spx-ref-width: ${ref};\n    --spx-resolver-type: scale;\n    width: max-content;\n    height: auto;\n    min-width: 0px;\n    grid-row: 1 / 2;\n    grid-column: 1 / 2;\n    align-self: end;\n    justify-self: end;\n    margin-top: 0px;\n    margin-bottom: ${m}px;\n    margin-left: 0px;\n    margin-right: ${m}px;\n}`;
const r4 = v => `border-start-start-radius: ${v};\n    border-start-end-radius: ${v};\n    border-end-start-radius: ${v};\n    border-end-end-radius: ${v};`;
const sty = (pad, fs_) => `.wa-float {\n    @apply --button-primary;\n    --preset: baseButton;\n    background: #25D366;\n    ${r4('999px')}\n    border-top: 0px solid #25D366;\n    border-bottom: 0px solid #25D366;\n    border-inline-start: 0px solid #25D366;\n    border-inline-end: 0px solid #25D366;\n    padding-top: ${pad[0]}px;\n    padding-bottom: ${pad[0]}px;\n    padding-inline-start: ${pad[1]}px;\n    padding-inline-end: ${pad[1]}px;\n    box-shadow: 0px 6px 18px 0px rgba(0, 0, 0, 0.25);\n}\n.wa-float:hover {\n    background: #1EBE5A;\n}\n.wa-float .label {\n    @apply --button-primary-label;\n    color: #FFFFFF;\n    font: normal normal 700 ${fs_}px/1.2em archivo;\n}`;
function strip(c) {
  let out = '', i = 0;
  while (true) {
    const m = c.slice(i).search(/\n[ \t]*\.wa-float[^{\n]*\{/); if (m < 0) { out += c.slice(i); break; }
    const st = i + m; out += c.slice(i, st);
    let j = c.indexOf('{', st), d = 0; for (; j < c.length; j++) { if (c[j] === '{') d++; else if (c[j] === '}') { d--; if (!d) break; } }
    i = j + 1;
  }
  return out;
}
function addCss(file, d, m) {
  let c = strip(fs.readFileSync(file, 'utf8'));
  const mi = c.search(/\n@media[^{]*\{/);
  if (mi < 0) { fs.writeFileSync(file, c + '\n' + d + '\n'); return 'nomedia'; }
  const head = c.slice(mi).match(/\n@media[^{]*\{/)[0];
  let desk = c.slice(0, mi), mob = c.slice(mi + head.length); const last = mob.lastIndexOf('}');
  mob = mob.slice(0, last) + m.split('\n').map(l => '    ' + l).join('\n') + '\n' + mob.slice(last);
  fs.writeFileSync(file, desk + '\n' + d + head + mob); return 'ok';
}
for (const p of PAGES) {
  const dir = P + p + '/'; if (!fs.existsSync(dir + 'structure.jsx')) { console.log('skip', p); continue; }
  let s = fs.readFileSync(dir + 'structure.jsx', 'utf8');
  if (!s.includes('id="wa-float"')) {
    const pi = s.indexOf('<Page'); const hi = s.indexOf('header={', pi);
    s = s.slice(0, hi) + JSX + s.slice(hi);
    if (!/import \{ Button \} from '@origami-wrappers\/wixEditorElements\/button'/.test(s)) s = "import { Button } from '@origami-wrappers/wixEditorElements/button'\n" + s;
    fs.writeFileSync(dir + 'structure.jsx', s);
  }
  const a = addCss(dir + 'layout.css', lay(1280, 24), lay(390, 16));
  const b = addCss(dir + 'style.css', sty([14, 24], 16), sty([12, 18], 15));
  console.log(p, a, b);
}
