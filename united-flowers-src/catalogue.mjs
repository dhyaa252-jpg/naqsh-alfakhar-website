// Builds the product catalogue (A4, English and Arabic) from data.mjs and ar.mjs.
// Usage: node catalogue.mjs            needs Playwright; writes the PDF and the page images for the flip book
import { mkdirSync, writeFileSync, existsSync } from 'node:fs';
import { createRequire } from 'node:module';
import { brands, company as co, dishes, ranges } from './data.mjs';
import { ar as AR, patterns } from './ar.mjs';
const HERE = new URL('./catalogue/', import.meta.url), OUT = new URL('../united-flowers/assets/', import.meta.url);
const t = s => { if (AR[s]) return AR[s]; for (const [re, fn] of patterns) { const m = s.match(re); if (m) return fn(t, ...m.slice(1)); } if (!/[A-Za-z]/.test(s)) return s; throw new Error('No Arabic for: ' + s); };
const B = s => brands.find(b => b.slug === s), img = n => { const f = `${n}.jpg`; if (!existsSync(new URL(f, HERE))) throw new Error('Missing picture ' + f); return f; };
const esc = s => String(s).replace(/&(?!\w+;)/g, '&amp;');
const pages = []; const add = (cls, html, style = '') => pages.push({ cls, html, style });
const num = () => pages.length + 1;

/* ---------- the brands, in order: left page picture, then what goes on the right page ---------- */
// (a brand that is not listed here still gets its two pages, made from its pack photo and colour)
const BOOK = [
  /* fats */
  ['unigold-croissant-margarine-sheets', 'unigold-sheet', '#f8dccb', { cards: ['c-croissant', 'unigold-pastry', 'shortening'] }],
  ['butter-cup', 'buttercup', '#dbe6f8', { band: 'b-buttercup', pos: '50% 50%' }],
  ['bakers-street', 'bakers', '#e6dfef', { band: 'b-bakers', pos: '50% 50%' }],
  ['hanan', 'hanan-ghee', '#f8dfc0', { cards: ['hanan-butter', 'c-rice'] }],
  ['linda-pure-butter-ghee', 'linda', '#d5ead6', { band: 'b-linda', pos: '50% 50%' }],
  ['saba-vegetable-ghee', 'saba-ghee', '#f5ebc0', { cards: ['c-pot', 'saba-margarine', 'saba-fenugreek'] }],
  /* oils */
  ['hananoil', 'hanan-oil', '#ffeb9e', { cards: ['i-sunflower', 'hanan-canola', 'hanan-corn'] }],
  ['lamia-cooking-oil', 'lamia', '#ffdca3', { cards: ['lamia-sfo', 'lamia-corn', 'i-corn-lamia', 'i-olive'] }],
  ['z-light', 'zlight', '#dce7ff', { cards: ['zlight-sfo', 'i-corn-z'] }],
  ['khlood-cooking-oil', 'khlood', '#fcd3ad', { cards: ['khlood-tin', 'i-palm', 'i-oil'] }],
  ['frai-nakhil', 'nakhil', '#eff6b4', { band: 'b-nakhil', pos: '50% 50%' }],
  ['ufvo-oil', 'uf-sunflower', '#ffe48a', { cards: ['uf-tin', 'uf-soy'] }],
  ['ghoson-alsham', 'ghoson', '#e2e9bd', { band: 'b-ghoson', pos: '50% 50%', tall: 0 }],
];
const H = [['Item code', ''], ['Name', ''], ['Packaging', ''], ['Unit', ''], ['Per pallet', ''], ['Shelf life', '']].map(([e]) => [e, t(e)]);
const table = rows => { const keep = H.map((_, i) => rows.some(r => r[i])); return `<table><thead><tr>${H.map(([e, a], i) => keep[i] ? `<th>${e}<span lang="ar">${a}</span></th>` : '').join('')}</tr></thead><tbody>${rows.map(r => `<tr>${r.map((c, i) => !keep[i] ? '' : i === 1 ? `<td class="n">${c}<span lang="ar">${t(c)}</span></td>` : `<td>${i > 2 && c && /[A-Za-z]/.test(c) ? `${c}<span lang="ar">${t(c)}</span>` : c}</td>`).join('')}</tr>`).join('')}</tbody></table>`; };
const two = (en, a, cls = '') => `<div class="two ${cls}"><p>${en}</p><p lang="ar">${a}</p></div>`;
const foot = () => `<footer><span>unitedflowers.biz</span><b>${num()}</b></footer>`;

/* ---------- opening pages ---------- */
add('full cover', `<img class="bg" src="${img('cover')}"><header><img class="logo" src="${img('logo')}"></header><div class="ct"><h1>Product catalogue</h1><h1 lang="ar">كتالوج المنتجات</h1></div>`);
add('full', `<img class="bg" src="${img('sprout')}"><div class="say"><h2>It starts with a&nbsp;plant.</h2><h2 lang="ar">تبدأ الحكاية بنبتة.</h2></div>`);
const contents = { html: '' }; add('toc', ''); const TOC = pages.length - 1;
const story = ['Established in 2009-10 in Jeddah, to become one of the largest industrial companies specialised in manufacturing, refining and packing a complete range of fats and vegetable oils.', 'The United Flowers factory is distinguished by being equipped with the latest technologies, and by well-experienced staff who follow all the provisions of health regulations and maintain high quality standards.', 'This enables the company to provide distinguished, stable, high-quality products that cover the needs of consumers and industrial customers, in the local as well as the international market.', 'Customers are equal partners of United Flowers: we also give them the opportunity to produce private labels under their own brand name.'];
const aboutP = num();
add('about', `<div class="ph"><img src="${img('f-plant')}"></div><div class="tx"><h2>About us</h2>${story.map(p => `<p>${p}</p>`).join('')}</div>${foot()}`);
add('about', `<div class="ph"><img src="${img('f-tanks')}"></div><div class="tx" lang="ar"><h2>${t('About us')}</h2>${story.map(p => `<p>${t(p)}</p>`).join('')}</div>${foot()}`);
const vals = ['We conduct our business with all transparency and honesty, a sign of our integrity.', 'Hygiene, quality and customer satisfaction.', 'Hard work, dedication and achievement.', 'We earn the trust of those around us by honouring and respecting our employees, clients and partners.'];
const mis = 'To continuously contribute to society by maximising the value of healthy goods in terms of quality, price and delivery, in order to promote a healthy lifestyle.', vis = 'To build a strong, favourable identity by producing and distributing healthy products of the oils and fats industry into all MENA regions.';
add('vals deep', `<div class="col"><h2>What we value</h2><ul>${vals.map(v => `<li>${v}</li>`).join('')}</ul><h3>Mission</h3><p>${mis}</p><h3>Vision</h3><p>${vis}</p></div>${foot()}`);
add('vals deep', `<div class="col" lang="ar"><h2>${t('What we value')}</h2><ul>${vals.map(v => `<li>${t(v)}</li>`).join('')}</ul><h3>${t('Mission')}</h3><p>${t(mis)}</p><h3>${t('Vision')}</h3><p>${t(vis)}</p></div>${foot()}`);

/* ---------- a brand: picture page, then product page ---------- */
const where = {};
const pack = n => `../../united-flowers/assets/img/${n}.webp`, onColour = (n, bg) => `<div class="bg on" style="background:${bg}"><img src="${pack(n)}"></div>`;
const spread = b => {
  const [slug, pic, tint, o] = BOOK.find(x => x[0] === b.slug) || [b.slug, null, `color-mix(in srgb,${b.bg} 45%,#fff)`, {}];
  where[slug] = num();
  const nm = b.name.replace('Hanan Butter Blend & Ghee', 'Hanan').replace('Linda Pure Butter Ghee', 'Linda').replace('Hanan Cooking Oil', 'Hanan').replace('Lamia Cooking Oil', 'Lamia').replace('Khlood Palm Olein', 'Khlood').replace('UFVO Oil', 'UFVO');
  const [en, ar] = b.say || [b.line, t(b.line)];
  add('full brand', `${pic ? `<img class="bg" src="${img(pic)}">` : onColour(b.cut, b.bg)}<div class="hd"><div><b>${nm}</b><h2>${en}</h2></div><div lang="ar"><b>${nm === 'UFVO' ? 'الزهور المتحدة' : t(nm)}</b><h2>${ar}</h2></div></div>`, `--k:${pic}`);
  const rows = b.rows || b.items.flatMap(i => i.rows || []), its = b.items;
  const one = its.length === 1, i = its[0], first = x => x.match(/^.*?[.؟](?=\s|$)/)[0];
  const top = o.band ? `<div class="band"><img src="${img(o.band)}" style="object-position:${o.pos}"></div>` : '';
  const body = one ? two(esc(i.text), t(i.text), 'b') + (i.application ? `<h4>Application<span lang="ar">${t('Application')}</span></h4>${two(i.application, t(i.application), 'b')}` : '')
    : `<div class="items n${its.length}">${its.map((x, k) => { const [pic, pos = '50% 60%'] = (o.cards?.[k] || '').split('@'); const tx = [x.application || first(x.text), x.application ? t(x.application) : first(t(x.text))]; return `<article>${pic ? `<img src="${img(pic)}" style="object-position:${pos}">` : `<img src="${pack(x.pack || b.cut)}" style="object-fit:contain;padding:4mm;background:${b.bg}">`}<div><h3>${esc(x.title)}</h3><p>${tx[0]}</p></div><div lang="ar"><h3>${t(x.title)}</h3><p>${tx[1]}</p></div></article>`; }).join('')}</div>`;
  const tags = one && i.tag ? `<div class="tags"><span>${i.tag} <i lang="ar">${t(i.tag)}</i></span></div>` : '';
  add('info' + (one ? ' one' : '') + (rows.length > 9 ? ' dense' : rows.length > 6 || (one && i.text.length > 480) ? ' tight' : ''), `${top}<div class="in">${two(b.line, t(b.line), 'line')}${tags}${body}${rows.length ? table(rows) : ''}</div>${foot()}`, `--t:${tint}`);
};
const guide = (title, rowsG, tint, note) => add('guide', `<div class="in"><div class="gh"><h2>${title[0]}</h2><h2 lang="ar">${title[1]}</h2></div><table class="g"><tbody>${rowsG.map(([e, a, list]) => `<tr><th>${e}<span lang="ar">${a}</span></th><td>${list.map(([n, s]) => `<span class="chip">${n}<em>${where_(s)}</em></span>`).join('')}</td></tr>`).join('')}</tbody></table></div>${foot()}`, `--t:${tint}`);
const where_ = s => `@@${s}@@`;

const U = 'unigold-croissant-margarine-sheets', BC = 'butter-cup', BS = 'bakers-street', HF = 'hanan', LN = 'linda-pure-butter-ghee', SB = 'saba-vegetable-ghee';
const HO = 'hananoil', LM = 'lamia-cooking-oil', ZL = 'z-light', KH = 'khlood-cooking-oil', FN = 'frai-nakhil', UF = 'ufvo-oil', GH = 'ghoson-alsham';
const plant = (n, e, a, list) => [`<img src="${img(n)}">${e}`, a, list];
const GUIDES = {
  fat: () => guide(['Which fat for what?', 'أي دهن لأي استخدام؟'], [
  ['Croissants', 'الكرواسان', [['UniGold sheets', U], ['Buttercup', BC]]],
  ['Puff pastry', 'الباف باستري', [['UniGold sheets', U], ['UniGold pastry', U], ['Buttercup', BC]]],
  ['Pies and sausage rolls', 'الفطائر ولفائف النقانق', [['UniGold pastry', U]]],
  ['Cookies, muffins and cakes', 'الكوكيز والمافن والكيك', [['Baker’s Street', BS], ['Hanan butter blend', HF]]],
  ['White bread dough', 'عجين الخبز الأبيض', [['Baker’s Street', BS], ['Hanan butter blend', HF]]],
  ['Arabic and Asian sweets', 'الحلويات العربية والآسيوية', [['Linda', LN]]],
  ['Everyday cooking', 'الطبخ اليومي', [['Linda', LN], ['Saba Breeze', SB], ['Hanan ghee', HF]]],
  ['Deep frying', 'القلي العميق', [['UniGold liquid shortening', U]]],
], '#fbeeb8'),
  oil: () => guide(['Which plant, which oil?', 'من أي نبتة يأتي زيتك؟'], [
  plant('i-sunflower', 'Sunflower', 'دوار الشمس', [['Hanan', HO], ['Lamia', LM], ['Z-light', ZL], ['UFVO', UF]]),
  plant('i-corn', 'Corn', 'الذرة', [['Hanan', HO], ['Lamia', LM], ['Z-light', ZL]]),
  plant('i-canola', 'Canola', 'الكانولا', [['Hanan', HO]]),
  plant('i-soy', 'Soybean', 'الصويا', [['UFVO', UF]]),
  plant('i-palm', 'Palm olein', 'أولين النخيل', [['Khlood', KH], ['Frai Nakhil', FN]]),
  plant('i-olive', 'Olive', 'الزيتون', [['Ghoson Alsham', GH], ['Lamia', LM], ['Hanan blend', HO]]),
], '#fff0b0'),
};
/* each range: an opening page, a guide if it has one, then its brands */
const sections = ranges.map(r => ({ r, list: brands.filter(b => !b.hidden && b.range === r.id) })).filter(x => x.list.length);
for (const x of sections) {
  const { r, list } = x, k = r.book; x.page = num();
  add('full brand', `${k?.pic ? `<img class="bg" src="${img(k.pic)}">` : onColour(list[0].cut, list[0].bg)}<div class="nm big"><h2>${r.short}</h2><h2 lang="ar">${t(r.short)}</h2></div>${k?.line ? `<div class="q"><p>${k.line[0]}</p><p lang="ar">${k.line[1]}</p></div>` : ''}`);
  GUIDES[r.id]?.();
  if (num() % 2) add('info', `<div class="in">${two(r.lead, t(r.lead), 'line')}</div>${foot()}`, `--t:color-mix(in srgb,${list[0].bg} 45%,#fff)`);      // pictures stay on left-hand pages
  list.forEach(spread);
}

/* ---------- dishes: a picture page each, with what suits them ---------- */
const dishP = num();
for (const d of dishes) add('full brand', `<img class="bg" src="${img('d-' + d.id)}"><div class="hd"><div><b>${d.name[0]}</b><h2>${d.say[0]}</h2></div><div lang="ar"><b>${d.name[1]}</b><h2>${d.say[1]}</h2></div></div><div class="mk"><p><b>Good with</b><b lang="ar">${t('Good with')}</b></p>${d.picks.map(([s, n]) => `<p><span>${n}</span><span lang="ar">${t(n)}</span><i>${where[s]}</i></p>`).join('')}</div>`);

/* ---------- closing pages ---------- */
const plP = num();
add('full brand', `<img class="bg" src="${img('own')}"><div class="nm"><h2>Your name on our oils and fats</h2><h2 lang="ar">${t('Your name on our oils and fats')}</h2></div>`);
const pl = 'Customers are equal partners of United Flowers. We also give them the opportunity to produce private labels under their own brand name.', cP = num();
add('contact', `<div class="in">${two(pl, t(pl), 'line')}<div class="ct2"><div><h3>Contact us</h3><p>${co.legal}<br>${co.address.join('<br>')}</p><p>Phone ${co.phone}<br>Fax ${co.fax}<br>${co.email}<br>unitedflowers.biz</p></div><div lang="ar"><h3>${t('Contact us')}</h3><p>${co.ar}<br>${co.address.map(t).join('<br>')}</p><p>${t('Phone')} <bdi dir="ltr">${co.phone}</bdi><br>${t('Fax')} <bdi dir="ltr">${co.fax}</bdi><br><bdi dir="ltr">${co.email}</bdi></p></div></div><img class="qr" src="qr.svg"></div>${foot()}`, '--t:#ffc914');
while (num() % 4) add('notes', `<div class="in"><div class="gh"><h2>Notes</h2><h2 lang="ar">ملاحظات</h2></div><div class="ln"></div></div>${foot()}`);      // a printed, stapled catalogue needs a multiple of four pages
add('back', `<img class="logo" src="${img('logo')}"><p>For the love of cooking</p><p lang="ar">لحب الطبخ</p><img class="made" src="${img('saudi-made')}">`);

/* ---------- contents, now that every page number is known ---------- */
const name = s => ({ [U]: 'UniGold', [HF]: 'Hanan', [LN]: 'Linda', [SB]: 'Saba Breeze', [HO]: 'Hanan', [LM]: 'Lamia', [KH]: 'Khlood', [UF]: 'UFVO' })[s] || B(s).name;
const li = ({ slug: s, cut, bg }) => { const [, pic, tint] = BOOK.find(x => x[0] === s) || []; return `<li><i style="background:${tint || bg}"><img src="${pic ? img(pic) : pack(cut)}"></i><b>${name(s)}</b><span lang="ar">${s === UF ? 'الزهور المتحدة' : t(name(s))}</span><em>${where[s]}</em></li>`; };
if (sections.reduce((n, x) => n + x.list.length + 1.5, 0) > 17) pages[TOC].cls += ' long';
pages[TOC].html = `<div class="in"><div class="gh"><h2>Contents</h2><h2 lang="ar">المحتويات</h2></div><p class="row"><b>About us</b><span lang="ar">${t('About us')}</span><em>${aboutP}</em></p>${sections.map(({ r, list, page }) => `<h3><b>${r.short}</b><span lang="ar">${t(r.short)}</span><em>${page}</em></h3><ul>${list.map(li).join('')}</ul>`).join('')}<p class="row"><b>What to cook</b><span lang="ar">ماذا تطبخ</span><em>${dishP}</em></p><p class="row"><b>Private labels and contact</b><span lang="ar">العلامات الخاصة والتواصل</span><em>${plP}</em></p></div><footer><span>unitedflowers.biz</span><b>3</b></footer>`;
if (pages.length % 4) throw new Error(pages.length + ' pages: a printed booklet needs a multiple of four');

const css = `
@font-face{font-family:R;src:url(../../united-flowers/assets/fonts/readex-pro-latin-wght-normal.woff2);font-weight:160 700;unicode-range:U+0000-024F,U+2000-206F,U+2190-22FF}
@font-face{font-family:R;src:url(../../united-flowers/assets/fonts/readex-pro-arabic-wght-normal.woff2);font-weight:160 700;unicode-range:U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF}
@page{size:210mm 297mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}html{-webkit-print-color-adjust:exact}
body{font:400 9.4pt/1.55 R;color:#14210f}h1,h2,h3,h4,b,th{font-weight:600}[lang=ar]{direction:rtl;text-align:right;line-height:1.75}
.page{position:relative;width:210mm;height:297mm;overflow:hidden;break-after:page;background:var(--t,#fff)}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
footer{position:absolute;inset:auto 16mm 9mm;display:flex;justify-content:space-between;font-size:8pt}.page:nth-child(even) footer{flex-direction:row-reverse}.deep footer{color:#dfe9d6}
.cover header{position:absolute;top:15mm;left:16mm;background:#fff;border-radius:5mm;padding:5mm 6mm}.cover .logo{display:block;height:17mm}
.cover .ct{position:absolute;inset:auto 16mm 13mm;display:flex;justify-content:space-between;align-items:end}.cover h1{font-size:30pt;line-height:1.05;letter-spacing:-.03em;width:80mm}.cover h1[lang]{letter-spacing:0;line-height:1.35}
.say{position:absolute;inset:20mm 16mm auto;display:flex;justify-content:space-between;gap:12mm}.say h2{flex:1;font-size:34pt;line-height:1.08;letter-spacing:-.035em}.say h2[lang]{letter-spacing:0;line-height:1.4}
.nm{position:absolute;inset:17mm 16mm auto;display:flex;justify-content:space-between;align-items:baseline;gap:8mm}.nm h2{font-size:43pt;line-height:1.02;letter-spacing:-.04em;max-width:112mm}.nm h2[lang]{letter-spacing:0;line-height:1.3}.nm.big h2{font-size:78pt}.toc.long h3{font-size:12pt;padding:1.6mm 0 .6mm}.toc.long li,.toc.long .row{font-size:9pt;padding:.35mm 0}.toc.long li i{width:6.5mm;height:6.5mm}.toc.long li{grid-template-columns:8mm 1fr auto 12mm}.toc.long .in{padding-top:11mm}.notes{background:#fff}.notes .in{padding-top:16mm}.ln{height:218mm;margin-top:8mm;background:repeating-linear-gradient(#0000 0 9.7mm,#14210f33 9.7mm 9.9mm)}.bg.on{display:grid;place-items:end center;padding:0 24mm 38mm}.bg.on img{max-width:100%;max-height:150mm;filter:drop-shadow(0 6mm 6mm #14210f40)}.mk{position:absolute;inset:auto 16mm 13mm;display:grid;gap:2.2mm}.mk p{display:grid;grid-template-columns:1fr 1fr 9mm;gap:5mm;align-items:center;background:#fff;border-radius:5mm;padding:2.6mm 3mm 2.6mm 6mm;font-size:12.5pt;font-weight:500}.mk p:first-child{background:none;padding:0 6mm;font-size:11pt}.mk p:first-child b{background:#fff;border-radius:9mm;padding:1mm 4mm;justify-self:start}.mk p:first-child b[lang]{justify-self:end}.mk [lang]{text-align:right}.mk i{font-style:normal;background:#14210f;color:#fff;border-radius:9mm;font-size:9pt;text-align:center;line-height:6mm;height:6mm}.hd{position:absolute;inset:14mm 16mm auto;display:grid;grid-template-columns:1fr 1fr;gap:8mm}.hd b{display:block;font-size:14pt;line-height:1.4;margin-bottom:1.5mm}.hd h2{font-size:33pt;line-height:1.04;letter-spacing:-.04em;text-wrap:balance}.hd [lang] h2,.hd h2[lang]{letter-spacing:0;line-height:1.34}.q{position:absolute;inset:auto 16mm 14mm;display:flex;justify-content:space-between;align-items:end;gap:8mm}.q p{font-size:23pt;font-weight:600;line-height:1.12;letter-spacing:-.025em;max-width:84mm;text-wrap:balance}.q p[lang]{letter-spacing:0;line-height:1.45}
.gh{display:flex;justify-content:space-between;align-items:baseline;gap:10mm;margin-bottom:9mm}.gh h2{font-size:27pt;line-height:1.1;letter-spacing:-.03em}.gh h2[lang]{letter-spacing:0;line-height:1.35}
.in{padding:18mm 16mm 20mm}
.toc{background:#fff}.toc .in{padding-top:13mm}.toc h3,.row{display:grid;grid-template-columns:1fr auto 12mm;align-items:baseline;gap:4mm;font-size:16pt;border-bottom:.5mm solid #14210f;padding:3.4mm 0 1mm}.toc .row{font-size:11.5pt;border-width:.2mm;padding-bottom:1.6mm}.toc em{font-style:normal;text-align:right;font-weight:600}
.toc li{list-style:none;display:grid;grid-template-columns:13mm 1fr auto 12mm;gap:4mm;align-items:center;border-bottom:.2mm solid #d5dccd;padding:.75mm 0;font-size:11.5pt}.toc i{display:block;width:11mm;height:11mm;border-radius:2.6mm;overflow:hidden}.toc i img{width:100%;height:100%;object-fit:cover;object-position:50% 58%}
.about .ph{height:128mm}.about .ph img{width:100%;height:100%;object-fit:cover}.about .tx{padding:14mm 16mm;font-size:12.5pt}.about h2{font-size:30pt;letter-spacing:-.03em;margin-bottom:5mm;line-height:1.1}.about [lang] h2{letter-spacing:0;line-height:1.4}.about p{margin-bottom:3.6mm}
.deep{background:#12301a;color:#fff}.vals .col{padding:22mm 18mm}.vals h2{font-size:34pt;line-height:1.1;letter-spacing:-.03em;margin-bottom:9mm}.vals [lang] h2,.vals [lang] h3{letter-spacing:0;line-height:1.4}.vals li{list-style:none;border-top:.2mm solid #ffffff55;padding:5mm 0;font-size:16.5pt;line-height:1.4;font-weight:500}.vals [lang] li{line-height:1.65}.vals h3{font-size:17pt;color:#ffc914;margin:9mm 0 2mm}.vals p{font-size:13pt}
.info .in{padding-top:15mm}.info.one .in{padding-top:9mm}.band{height:108mm}.band img{width:100%;height:100%;object-fit:cover}
.items{margin-top:7mm}.items article{display:grid;grid-template-columns:44mm 1fr 1fr;gap:6mm;align-items:center;border-top:.2mm solid #14210f33;padding:3mm 0}.items img{display:block;width:44mm;height:44mm;object-fit:cover;border-radius:4mm}.items h3{font-size:12.5pt;line-height:1.25;letter-spacing:-.01em;margin-bottom:1.4mm}.items [lang] h3{letter-spacing:0;line-height:1.5}.items p{font-size:9.2pt}.tight .items img{height:33mm}.tight .items article{padding:2.4mm 0}.tight .band{height:80mm}.tight .two.b{font-size:9.4pt}.tight td{padding-block:1.1mm}.n2 article{grid-template-columns:60mm 1fr 1fr}.n2 img{width:60mm;height:60mm}.n4 article{padding:2.4mm 0}.n4 img{height:34mm}.dense .items img{height:33mm}.dense .items{margin-top:4mm}.dense .items article{padding:2mm 0}
.two{display:grid;grid-template-columns:1fr 1fr;gap:9mm}.two.line{font-size:18pt;line-height:1.3;font-weight:600;letter-spacing:-.015em}.two.line [lang]{letter-spacing:0;line-height:1.55}.two.b{margin-top:5mm;font-size:10pt}.info h4{display:flex;justify-content:space-between;font-size:11.5pt;margin-top:5mm}.info h4+.two{margin-top:1mm}
.tags{display:flex;flex-wrap:wrap;gap:2mm;margin-top:4mm}.tags span{background:#fff;border-radius:9mm;padding:1mm 4mm;font-size:8.6pt;font-weight:500}.tags i{font-style:normal;margin-inline-start:1.5mm}
table{width:100%;border-collapse:collapse;margin-top:6mm;font-size:9.6pt;line-height:1.35}th{text-align:left;font-size:8.6pt;font-weight:600;border-bottom:.45mm solid #14210f;padding:0 2mm 1.4mm 0;vertical-align:bottom}th span[lang],td span[lang]{display:block;text-align:left;direction:rtl;font-weight:400;line-height:1.5}td{padding:1.5mm 2mm 1.5mm 0;border-bottom:.2mm solid #14210f33;vertical-align:top;white-space:nowrap}td.n{white-space:normal;font-weight:500}td:first-child{font-weight:600}.dense table{font-size:8pt;margin-top:4mm}.dense td{padding-block:.7mm}.dense td.n span{display:inline;margin-left:2mm}.dense td span[lang]{line-height:1.25}
.guide .in{padding-top:18mm}.g{font-size:11pt;margin-top:0}.g th{width:66mm;border-bottom:.2mm solid #14210f44;font-size:12.5pt;vertical-align:middle;padding:4mm 0}.g th span{font-weight:500}.g th img{float:left;width:19mm;height:19mm;object-fit:cover;object-position:50% 66%;border-radius:4mm;margin-right:4mm}.g td{border-bottom:.2mm solid #14210f44;padding:4mm 0;white-space:normal;vertical-align:middle}.chip{display:inline-block;background:#fff;border-radius:9mm;padding:1.6mm 2mm 1.6mm 4.5mm;margin:1mm 1.6mm 1mm 0;font-weight:500}.chip em{font-style:normal;background:#14210f;color:#fff;border-radius:9mm;padding:.6mm 2.4mm;margin-left:2.4mm;font-size:8.6pt}
.contact .in{padding-top:24mm}.contact .line{font-size:19pt}.ct2{display:grid;grid-template-columns:1fr 1fr;gap:10mm;margin-top:26mm;font-size:12pt}.ct2 h3{font-size:22pt;margin-bottom:4mm}.ct2 p{margin-bottom:4mm}.qr{width:38mm;margin-top:14mm;background:#fff;border-radius:5mm;padding:4mm;display:block}
.back{background:#ffc914;text-align:center;padding-top:88mm}.back .logo{height:27mm;background:#fff;border-radius:6mm;padding:6mm 7mm;box-sizing:content-box}.back p{font-size:20pt;font-weight:600;margin-top:10mm}.back p[lang]{text-align:center;margin-top:1mm}.back .made{position:absolute;left:50%;bottom:20mm;height:15mm;transform:translateX(-50%);border-radius:1.5mm}`;
let html = `<!doctype html><html lang="en"><meta charset="utf-8"><title>United Flowers product catalogue</title><style>${css}</style><body>${pages.map(p => `<section class="page ${p.cls}" style="${p.style}">${p.html}</section>`).join('\n')}</body></html>`;
html = html.replace(/@@([\w-]+)@@/g, (_, s) => where[s]);
writeFileSync(new URL('catalogue.html', HERE), html);
// for build.mjs: how many pages there are, and which carry a scene that can move
writeFileSync(new URL('pages.json', HERE), JSON.stringify({ count: pages.length, scenes: Object.fromEntries(pages.flatMap((p, i) => { const m = p.html.match(/<img class="bg" src="([\w-]+)\.jpg"/); return m ? [[i + 1, m[1]]] : []; })) }));
console.log(pages.length + ' pages laid out');
if (process.argv.includes('--words')) {
  // the words of every picture page on a clear background, laid over the moving scene in the flip book: catalogue/bg/cat-NN.png
  const pw = createRequire('/opt/node22/lib/node_modules/')('playwright'), b = await pw.chromium.launch(), p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 1.2 });
  await p.goto(new URL('catalogue.html', HERE).href); await p.evaluate(() => document.fonts.ready); await p.addStyleTag({ content: 'html,body,.page{background:none!important}img.bg{visibility:hidden}' }); await p.waitForTimeout(400);
  for (const n of await p.evaluate(() => [...document.querySelectorAll('.page')].flatMap((e, i) => e.querySelector('img.bg') ? [i + 1] : []))) await p.locator('.page').nth(n - 1).screenshot({ path: new URL(`bg/cat-${String(n).padStart(2, '0')}.png`, HERE).pathname, omitBackground: true });
  await b.close();
} else if (!process.argv.includes('--html')) {
  let pw; try { pw = await import('playwright'); } catch { pw = createRequire('/opt/node22/lib/node_modules/')('playwright'); }
  const b = await pw.chromium.launch(), p = await b.newPage(); await p.goto(new URL('catalogue.html', HERE).href); await p.evaluate(() => document.fonts.ready);
  const over = await p.evaluate(() => [...document.querySelectorAll('.page')].flatMap((s, i) => { const f = s.querySelector('footer'), k = s.querySelector('.in,.tx,.col'); if (!f || !k) return []; const last = k.lastElementChild.getBoundingClientRect().bottom, top = f.getBoundingClientRect().top; return last > top - 6 ? [`page ${i + 1}: text runs ${Math.round(last - top + 6)}px into the page number`] : []; }));
  if (over.length) console.log(over.join('\n'));
  await p.pdf({ path: new URL('united-flowers-catalogue.pdf', OUT).pathname, preferCSSPageSize: true, printBackground: true }); await b.close(); console.log('PDF written');
}
