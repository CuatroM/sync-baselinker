const fs = require('fs'); const H = 'packages/site-app/src/global/components/Header_mb7ogqqn/style.css';
let st = fs.readFileSync(H, 'utf8');
st = st.replace(/\n\.comp-my6ag70oj4ur \.button\.search-button \{[^}]*\}/, `
.comp-my6ag70oj4ur .button.search-button {
    --spx-ref-width: 1280;
    --spx-resolver-type: scale;
    background: transparent;
    border-top: 0px solid transparent;
    border-bottom: 0px solid transparent;
    border-inline-start: 0px solid transparent;
    border-inline-end: 0px solid transparent;
    padding-top: 6px;
    padding-bottom: 6px;
    padding-inline-start: 6px;
    padding-inline-end: 6px
}
.comp-my6ag70oj4ur {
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
    padding-top: 4px;
    padding-bottom: 4px;
    padding-inline-start: 14px;
    padding-inline-end: 14px
}`);
fs.writeFileSync(H, st); console.log('hdr3 ok', (st.match(/\.comp-my6ag70oj4ur \{/g) || []).length);
