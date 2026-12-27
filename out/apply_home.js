const fs = require('fs'); const A = 'packages/site-app/src/pages/(home)/', O = '/tmp/w/out/pages/(home)/';
for (const f of ['structure.jsx', 'layout.css', 'style.css']) fs.writeFileSync(A + f, fs.readFileSync(O + f, 'utf8'));
const s = fs.readFileSync(A + 'structure.jsx', 'utf8'); const u = JSON.parse(fs.readFileSync(A + 'unmapped.json', 'utf8'));
for (const k of Object.keys(u.components || {})) if (!s.includes('id="' + k + '"')) { console.log('drop unmapped', k); delete u.components[k]; }
fs.writeFileSync(A + 'unmapped.json', JSON.stringify(u, null, 4));
console.log('home ok');
