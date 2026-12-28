const fs = require('fs'), { execSync } = require('child_process'), A = 'packages/site-app/src/', O = '/tmp/w/out/';
const P = A + 'pages/', slug = 'productos', Name = 'Productos', d = P + slug;
if (!fs.existsSync(d)) {
  execSync(`cp -R "${P}(home)" "${d}"`);
  const g = d + '/_generated/';
  fs.renameSync(g + 'Home.jsx', g + Name + '.jsx'); fs.renameSync(g + 'Home.css', g + Name + '.css');
  fs.writeFileSync(g + Name + '.jsx', fs.readFileSync(g + Name + '.jsx', 'utf8').replace(/\bHome\b/g, Name));
  fs.writeFileSync(g + 'index.jsx', fs.readFileSync(g + 'index.jsx', 'utf8').replace('./Home.jsx', './' + Name + '.jsx'));
  fs.writeFileSync(d + '/servicesConfigs/index.ts', 'export default {}\n');
}
for (const f of ['structure.jsx', 'layout.css', 'style.css']) fs.writeFileSync(d + '/' + f, fs.readFileSync(O + 'pages/' + slug + '/' + f, 'utf8'));
let u = {}; try { u = JSON.parse(fs.readFileSync(d + '/unmapped.json', 'utf8')); } catch (e) {}
u.components = {}; fs.writeFileSync(d + '/unmapped.json', JSON.stringify(u, null, 4));
// menu
const mf = A + 'global/menus/CUSTOM_MAIN_MENU.json', m = JSON.parse(fs.readFileSync(mf, 'utf8'));
const cats = JSON.parse(fs.readFileSync(O + 'prod_cats.json', 'utf8')).slice(0, 12);
const it = m.items.find(x => x.label === 'Productos');
it.link = { target: '_self', href: '/productos' };
if (process.env.SUB === '1') it.items = [...cats.map(([n, s]) => ({ label: n, link: { target: '_self', href: '/category/' + s } })), { label: 'Ver todas las categorías', link: { target: '_self', href: '/productos' } }];
else delete it.items;
fs.writeFileSync(mf, JSON.stringify(m, null, 2));
console.log('prod ok, sub=', process.env.SUB);
