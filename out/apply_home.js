const fs = require('fs'); const A = 'packages/site-app/src/pages/(home)/', O = '/tmp/w/out/pages/(home)/';
for (const f of ['structure.jsx', 'layout.css', 'style.css']) fs.writeFileSync(A + f, fs.readFileSync(O + f, 'utf8'));
console.log('home ok');
