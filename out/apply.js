const fs = require('fs'), { execSync } = require('child_process'), A = 'packages/site-app/src/', O = '/tmp/w/out/';
const rd = p => fs.readFileSync(A + p, 'utf8'), wr = (p, s) => fs.writeFileSync(A + p, s), ro = p => fs.readFileSync(O + p, 'utf8');
const first = execSync('git log --format=%H --grep="origami: export of site"').toString().trim().split('\n').pop();
const orig = p => execSync(`git show ${first}:packages/site-app/src/${p}`).toString();
// THEME
let t = orig('global/themes/theme.css');
const set = (k, v, nth = 0) => { let n = -1; const re = new RegExp('(\\n\\s*' + k + ':)[^;\\n]*', 'g'); t = t.replace(re, (m, a) => (++n === nth ? a + ' ' + v : m)); };
const C = { '--wst-base-2-color': '#161412', '--wst-shade-1-color': '#FAF8F5', '--wst-shade-2-color': '#E6E0D8', '--wst-shade-3-color': '#6B635B',
  '--wst-accent-1-color': '#FF8C00', '--wst-accent-2-color': '#B85500', '--wst-accent-3-color': '#FFB866', '--wst-accent-4-color': '#FFF1E0',
  '--wst-links-and-actions-color': 'var(--wst-accent-2-color)', '--wst-button-primary-color': 'var(--wst-base-2-color)',
  '--wst-button-primary-padding-top': '--spx(13)', '--wst-button-primary-padding-bottom': '--spx(13)', '--wst-button-primary-padding-left': '--spx(24)', '--wst-button-primary-padding-right': '--spx(24)',
  '--wst-button-secondary-padding-top': '--spx(12)', '--wst-button-secondary-padding-bottom': '--spx(12)', '--wst-button-secondary-padding-left': '--spx(24)', '--wst-button-secondary-padding-right': '--spx(24)',
  '--wst-button-secondary-background-color': 'transparent', '--wst-heading-1-letter-spacing': '-0.02em', '--wst-heading-2-letter-spacing': '-0.015em', '--wst-heading-3-letter-spacing': '-0.01em' };
for (const r of ['top-left', 'top-right', 'bottom-left', 'bottom-right']) { C[`--wst-button-primary-border-${r}-radius`] = '6px'; C[`--wst-button-secondary-border-${r}-radius`] = '6px'; C[`--wst-box-primary-border-${r}-radius`] = '14px'; C[`--wst-box-secondary-border-${r}-radius`] = '14px'; }
for (const s of ['left', 'right', 'top', 'bottom']) C[`--wst-box-secondary-border-${s}-color`] = 'var(--wst-shade-2-color)';
C['--wst-box-primary-background-color'] = 'var(--wst-shade-1-color)';
for (const [k, v] of Object.entries(C)) set(k, v);
const F = { 'heading-1': [800, 60, 1.05, 36], 'heading-2': [800, 40, 1.1, 28], 'heading-3': [800, 28, 1.15, 22], 'heading-4': [700, 22, 1.2, 19], 'heading-5': [700, 20, 1.25, 18], 'heading-6': [700, 17, 1.3, 16],
  'paragraph-1': [400, 18, 1.5, 16], 'paragraph-2': [400, 16, 1.5, 15], 'paragraph-3': [400, 14, 1.5, 13] };
for (const [k, [w, d, lh, m]] of Object.entries(F)) { set(`--wst-${k}-font`, `normal normal ${w} --spx(${d})/${lh}em archivo`, 0); set(`--wst-${k}-font`, `normal normal ${w} --spx(${m})/${lh}em archivo`, 1); }
t = t.replace(/--spx\(16\)\/1\.3em wix-madefor-display-v2/g, '--spx(16)/1.5em archivo');
wr('global/themes/theme.css', t);
// helpers: edit the nth block of a selector
function blocks(css, sel) { const out = []; let i = 0; const key = sel + ' {'; while ((i = css.indexOf(key, i)) >= 0) { if (i > 0 && !/\s/.test(css[i - 1])) { i++; continue; } let d = 0, j = css.indexOf('{', i); for (; j < css.length; j++) { if (css[j] === '{') d++; else if (css[j] === '}') { d--; if (!d) break; } } out.push([i, j + 1]); i = j + 1; } return out; }
function edit(css, sel, fn) { const bs = blocks(css, sel); for (let k = bs.length - 1; k >= 0; k--) { const [a, b] = bs[k]; css = css.slice(0, a) + fn(css.slice(a, b), k) + css.slice(b); } return css; }
const drop = (css, sel) => edit(css, sel, () => '').replace(/\n\s*\n\s*\n/g, '\n');
const H = 'global/components/Header_mb7ogqqn/';
// HEADER structure
let hs = orig(H + 'structure.jsx');
hs = hs.replace(/<SiteLogo[\s\S]*?link=\{\{ target: '_self', href: '\/' \}\}\s*\/>/, () => ro('hdr_top.jsx') + '\n' + ro('hdr_logo.jsx'));
hs = hs.replace("import { SiteLogo } from '@origami-wrappers/wixEditorElements/sitelogo'", "import { WRichText } from '@origami-wrappers/wixEditorElements/wrichtext'\nimport { BoxContainer } from '@origami-wrappers/wixEditorElements/boxcontainer'\nimport { Button } from '@origami-wrappers/wixEditorElements/button'");
const endTag = '            </InternalContainer>\n        </HeaderSection>';
if (hs.includes('SiteLogo') || !hs.includes(endTag)) throw new Error('header structure not as expected');
hs = hs.replace(endTag, () => ro('hdr_btn.jsx') + '\n' + endTag);
wr(H + 'structure.jsx', hs);
// HEADER layout
let hl = drop(orig(H + 'layout.css'), '.comp-mvjn9k3a');
hl = edit(hl, '.comp-mu1byz6d', (b, k) => { b = b.replace('grid-row: 1 / 2', 'grid-row: 2 / 3'); if (k === 0) b = b.replace('width: --spx(280)', 'width: --spx(720)').replace('margin-right: --spx(14.984)', 'margin-right: --spx(225)'); else b = b.replace('margin-right: --spx(3)', 'margin-right: 16px'); return b; });
hl = edit(hl, '.comp-mdr142kt', (b, k) => { b = b.replace('grid-template-rows: 1fr;', 'grid-template-rows: min-content 1fr;'); if (k === 1) b = b.replace('padding-left: --spx(24);', 'padding-left: --spx(0);').replace('padding-right: --spx(24);', 'padding-right: --spx(0);'); return b; });
const add = ro('hdr_layout_add.css'); const addD = add.split('\n@media')[0], addM = add.split('@media (--variants-mqxfr2bo1) {')[1].replace(/\}\s*$/, '');
hl = hl.replace('\n@media (--variants-mqxfr2bo1) {', () => '\n' + addD + '\n@media (--variants-mqxfr2bo1) {\n' + addM);
wr(H + 'layout.css', hl);
// HEADER style
let hst = drop(orig(H + 'style.css'), '.comp-mvjn9k3a').replace('text-transform: capitalize;', 'text-transform: none;');
hst = hst.replace('\n@media (--variants-mqxfr2bo1) {', () => '\n' + ro('hdr_style_add.css') + '@media (--variants-mqxfr2bo1) {');
wr(H + 'style.css', hst);
// unmapped
let hu = {}; try { hu = JSON.parse(orig(H + 'unmapped.json')); delete (hu.components || {})['comp-mvjn9k3a']; wr(H + 'unmapped.json', JSON.stringify(hu, null, 4)); } catch (e) {}
let pu = {}; try { pu = JSON.parse(rd('pages/(home)/unmapped.json')); } catch (e) {}
pu.components = pu.components || {}; for (const k of Object.keys(pu.components)) if (/^comp-mv6f7ik/.test(k)) delete pu.components[k];
Object.assign(pu.components, JSON.parse(ro('anchors.json')).components); wr('pages/(home)/unmapped.json', JSON.stringify(pu, null, 4));
for (const f of ['structure.jsx', 'layout.css', 'style.css']) { wr('global/components/Footer_kbgakgyt/' + f, ro('footer/' + f)); wr('pages/(home)/' + f, ro('pages/(home)/' + f)); }
console.log('applied', first);
// NEW PAGES
const P = A + 'pages/';
const names = { 'serviciotecnico': 'Serviciotecnico', 'trabaja-con-nosotros': 'TrabajaConNosotros', 'contacto': 'Contacto', 'acerca-de': 'AcercaDe' };
for (const [slug, Name] of Object.entries(names)) {
  const d = P + slug;
  if (!fs.existsSync(d)) {
    execSync(`cp -R "${P}(home)" "${d}"`);
    const g = d + '/_generated/';
    fs.renameSync(g + 'Home.jsx', g + Name + '.jsx'); fs.renameSync(g + 'Home.css', g + Name + '.css');
    fs.writeFileSync(g + Name + '.jsx', fs.readFileSync(g + Name + '.jsx', 'utf8').replace(/\bHome\b/g, Name));
    fs.writeFileSync(g + 'index.jsx', fs.readFileSync(g + 'index.jsx', 'utf8').replace('./Home.jsx', './' + Name + '.jsx'));
    fs.writeFileSync(d + '/servicesConfigs/index.ts', 'export default {}\n');
  }
  for (const f of ['structure.jsx', 'layout.css', 'style.css']) fs.writeFileSync(d + '/' + f, ro('pages/' + slug + '/' + f));
  let u = {}; try { u = JSON.parse(fs.readFileSync(d + '/unmapped.json', 'utf8')); } catch (e) {}
  u.components = {}; fs.writeFileSync(d + '/unmapped.json', JSON.stringify(u, null, 4));
}
const a = (label, name) => ({ label, link: { type: 'AnchorLink', anchorName: name, pageId: '#c1dmp', anchorDataId: '#anchors-' + name } });
const pg = (label, href) => ({ label, link: { target: '_self', href } });
wr('global/menus/CUSTOM_MAIN_MENU.json', JSON.stringify({ name: 'Custom Main Menu', items: [pg('Inicio', '/'), a('Productos', 'categorias'), pg('Servicio técnico', '/serviciotecnico'), pg('Trabajá con nosotros', '/trabaja-con-nosotros'), a('Noticias', 'noticias'), pg('Contacto', '/contacto')] }, null, 2));
console.log('pages ok');
