const fs = require('fs'), A = 'packages/site-app/src/', O = '/tmp/w/out/';
const rd = p => fs.readFileSync(A + p, 'utf8'), wr = (p, s) => fs.writeFileSync(A + p, s);
// THEME
let t = rd('global/themes/theme.css');
const set = (k, v, nth = 0) => { let i = -1, n = -1; const re = new RegExp('(\\n\\s*' + k + ':)[^;\\n]*', 'g'); t = t.replace(re, (m, a) => (++n === nth ? a + ' ' + v : m)); };
const C = { '--wst-base-2-color': '#161412', '--wst-shade-1-color': '#FAF8F5', '--wst-shade-2-color': '#E6E0D8', '--wst-shade-3-color': '#6B635B',
  '--wst-accent-1-color': '#FF8C00', '--wst-accent-2-color': '#B85500', '--wst-accent-3-color': '#FFB866', '--wst-accent-4-color': '#FFF1E0',
  '--wst-links-and-actions-color': 'var(--wst-accent-2-color)',
  '--wst-button-primary-color': 'var(--wst-base-2-color)',
  '--wst-button-primary-padding-top': '--spx(14)', '--wst-button-primary-padding-bottom': '--spx(14)', '--wst-button-primary-padding-left': '--spx(28)', '--wst-button-primary-padding-right': '--spx(28)',
  '--wst-button-secondary-padding-top': '--spx(13)', '--wst-button-secondary-padding-bottom': '--spx(13)', '--wst-button-secondary-padding-left': '--spx(28)', '--wst-button-secondary-padding-right': '--spx(28)',
  '--wst-button-secondary-background-color': 'transparent',
  '--wst-heading-1-letter-spacing': '-0.02em', '--wst-heading-2-letter-spacing': '-0.015em' };
for (const r of ['top-left', 'top-right', 'bottom-left', 'bottom-right']) { C[`--wst-button-primary-border-${r}-radius`] = '4px'; C[`--wst-button-secondary-border-${r}-radius`] = '4px'; C[`--wst-box-primary-border-${r}-radius`] = '8px'; C[`--wst-box-secondary-border-${r}-radius`] = '8px'; }
for (const s of ['left', 'right', 'top', 'bottom']) C[`--wst-box-secondary-border-${s}-color`] = 'var(--wst-shade-2-color)';
for (const [k, v] of Object.entries(C)) set(k, v);
const F = { 'heading-1': [800, 64, 1.05, 38], 'heading-2': [800, 44, 1.1, 30], 'heading-3': [800, 34, 1.15, 26], 'heading-4': [700, 28, 1.2, 22], 'heading-5': [700, 22, 1.25, 19], 'heading-6': [700, 18, 1.3, 16],
  'paragraph-1': [400, 19, 1.5, 17], 'paragraph-2': [400, 16, 1.5, 15], 'paragraph-3': [400, 14, 1.45, 13] };
for (const [k, [w, d, lh, m]] of Object.entries(F)) { set(`--wst-${k}-font`, `normal normal ${w} --spx(${d})/${lh}em archivo`, 0); set(`--wst-${k}-font`, `normal normal ${w} --spx(${m})/${lh}em archivo`, 1); }
t = t.replace(/--spx\(16\)\/1\.3em wix-madefor-display-v2/g, '--spx(16)/1.5em archivo');
wr('global/themes/theme.css', t);
// HEADER
const H = 'global/components/Header_mb7ogqqn/';
let hs = rd(H + 'structure.jsx');
hs = hs.replace(/<SiteLogo[\s\S]*?link=\{\{ target: '_self', href: '\/' \}\}\s*\/>/, fs.readFileSync(O + 'hdr_logo.jsx', 'utf8'));
hs = hs.replace("import { SiteLogo } from '@origami-wrappers/wixEditorElements/sitelogo'", "import { WRichText } from '@origami-wrappers/wixEditorElements/wrichtext'");
if (hs.includes('SiteLogo')) throw new Error('SiteLogo not replaced');
wr(H + 'structure.jsx', hs);
const drop = s => s.replace(/(^|\n)\s*\.comp-mvjn9k3a \{[^}]*\}\n?/g, '$1');
let hl = drop(rd(H + 'layout.css')).replace('width: --spx(280);', 'width: --spx(780);');
hl = hl.replace(/\n@media \(--variants-mqxfr2bo1\) \{/, '\n' + fs.readFileSync(O + 'hdr_layout_add.css', 'utf8').split('\n@media')[0] + '\n@media (--variants-mqxfr2bo1) {' + fs.readFileSync(O + 'hdr_layout_add.css', 'utf8').split('@media (--variants-mqxfr2bo1) {')[1].replace(/\n\}\n?$/, ''));
wr(H + 'layout.css', hl);
let hst = drop(rd(H + 'style.css')).replace('text-transform: capitalize;', 'text-transform: none;');
hst = hst.replace('\n@media (--variants-mqxfr2bo1) {', '\n' + fs.readFileSync(O + 'hdr_style_add.css', 'utf8') + '@media (--variants-mqxfr2bo1) {');
wr(H + 'style.css', hst);
for (const p of [H + 'unmapped.json', 'pages/(home)/unmapped.json']) {
  let u = {}; try { u = JSON.parse(rd(p)); } catch (e) { if (!p.includes('home')) continue; }
  u.components = u.components || {};
  for (const k of Object.keys(u.components)) if (/^comp-(mvjn9k3a|mv6f7ik)/.test(k)) delete u.components[k];
  if (p.includes('home')) Object.assign(u.components, JSON.parse(fs.readFileSync(O + 'anchors.json', 'utf8')).components);
  wr(p, JSON.stringify(u, null, 4));
}
// FOOTER + HOME
for (const f of ['structure.jsx', 'layout.css', 'style.css']) { wr('global/components/Footer_kbgakgyt/' + f, fs.readFileSync(O + 'footer/' + f, 'utf8')); wr('pages/(home)/' + f, fs.readFileSync(O + 'pages/(home)/' + f, 'utf8')); }
wr('global/menus/CUSTOM_MAIN_MENU.json', JSON.stringify({ name: 'Custom Main Menu', items: [{ label: 'Inicio', link: { href: '/' } }, { label: 'Contacto', link: { target: '_self', href: 'https://wa.me/5493515478486' } }] }));
console.log('applied');
