const fs = require('fs');
const D = 'packages/site-app/src/pages/category/[category-page-builder]/', O = '/tmp/w/out/';
let s = fs.readFileSync(D + 'structure.jsx', 'utf8');
if (!s.includes('id="cbn"')) {
  const i = s.indexOf('id="comp-my6aanki07cd"'); const end = s.indexOf('/>', s.indexOf("displayMode={'fill'}", i)) + 2;
  s = s.slice(0, end) + '\n' + fs.readFileSync(O + 'cat_banner.jsx', 'utf8') + s.slice(end);
  if (!s.includes('wixEditorElements/boxcontainer')) s = s.replace("import { Button } from '@origami-wrappers/wixEditorElements/button'", "import { BoxContainer } from '@origami-wrappers/wixEditorElements/boxcontainer'\nimport { Button } from '@origami-wrappers/wixEditorElements/button'");
  fs.writeFileSync(D + 'structure.jsx', s);
}
function strip(c) {
  let out = '', i = 0;
  while (true) {
    const m = c.slice(i).search(/\n[ \t]*\.cbn[\w-]* \{/); if (m < 0) { out += c.slice(i); break; }
    const st = i + m; out += c.slice(i, st);
    let j = c.indexOf('{', st), d = 0; for (; j < c.length; j++) { if (c[j] === '{') d++; else if (c[j] === '}') { d--; if (!d) break; } }
    i = j + 1;
  }
  return out.replace(/display: none;\n\s*/g, '');
}
function patch(file, add, hideImg) {
  let c = strip(fs.readFileSync(D + file, 'utf8'));
  const mi = c.search(/\n@media[^{]*\{/); const mhead = c.slice(mi).match(/\n@media[^{]*\{/)[0];
  let desk = c.slice(0, mi), mob = c.slice(mi + mhead.length);
  if (hideImg) {
    const k = mob.indexOf('.comp-my6aanki07cd {'), e = mob.indexOf('}', k);
    let b = mob.slice(k, e);
    b = b.replace('width: 100%;', 'width: 0px;').replace(/aspect-ratio:[^;]*;/, 'height: 0px;').replace('min-height: --spx(0);', 'min-height: 0px;')
         .replace('visibility: visible;', 'visibility: hidden;').replace('margin-bottom: --spx(13.5);', 'margin-bottom: 0px;');
    mob = mob.slice(0, k) + b + mob.slice(e);
  }
  const last = mob.lastIndexOf('}');
  mob = mob.slice(0, last) + add.m.split('\n').map(l => '    ' + l).join('\n') + '\n' + mob.slice(last);
  fs.writeFileSync(D + file, desk + '\n' + add.d + mhead + mob);
  console.log(file, 'ok');
}
patch('layout.css', JSON.parse(fs.readFileSync(O + 'cat_banner_layout.json', 'utf8')), true);
patch('style.css', JSON.parse(fs.readFileSync(O + 'cat_banner_style.json', 'utf8')), false);
