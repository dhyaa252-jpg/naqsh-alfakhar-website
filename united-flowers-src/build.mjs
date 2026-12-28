// Builds the static site into ../united-flowers.  Usage: node build.mjs
import { existsSync, mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { brands, company as co, dishes, ranges } from './data.mjs';
import { ar as AR, patterns } from './ar.mjs';
const OUT = new URL('../united-flowers/', import.meta.url);
// SITE=https://other.address/ builds for another address; FORMS=mail suits a host without PHP: the forms open the visitor's email app instead
const SITE = process.env.SITE || 'https://unitedflowers.biz/', MAIL = process.env.FORMS === 'mail';
// every file's address carries a short fingerprint of its contents, so a changed picture, script or PDF is fetched again even where browsers keep the old one for weeks
const hash = b => createHash('md5').update(b).digest('hex').slice(0, 8), seen = new Map;
const stamp = f => { if (!seen.has(f)) { const u = new URL(f, OUT); seen.set(f, existsSync(u) ? '?v=' + hash(readFileSync(u)) : ''); } return seen.get(f); };
const LIVE = new URL('assets/live/', OUT), liveV = hash(readdirSync(LIVE).sort().map(f => f + hash(readFileSync(new URL(f, LIVE)))).join());
const fresh = html => html.replace(/assets\/[\w./-]+\.(?:webp|jpg|png|mp4|pdf|css|js|svg)(?=["' )])/g, f => f + stamp(f));
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const tel = s => 'tel:' + s.replace(/[^+\d]/g, '');
const listed = brands.filter(b => !b.hidden);
const inRange = id => listed.filter(b => b.range === id), RANGES = ranges.filter(r => inRange(r.id).length);

const ORG = { '@context': 'https://schema.org', '@type': 'Organization', name: co.legal, alternateName: ['United Flowers', co.ar], url: SITE, logo: SITE + 'assets/img/logo.webp', email: co.email, telephone: co.phone, faxNumber: co.fax, foundingDate: '2009', address: { '@type': 'PostalAddress', streetAddress: '5119, Al-Mahjar, Unit No. 1, Jeddah Industrial City, Phase III', addressLocality: 'Jeddah', postalCode: '22423', addressCountry: 'SA' } };
const NAV = [['', 'Home'], ['about-story', 'About us'], null, ['catalogue', 'Catalogue'], ['careers', 'Careers'], ['gallery', 'Gallery'], ['contact-us', 'Contact us']];

/* ---------- Arabic: every visible text and label is looked up in ar.mjs ---------- */
const missing = new Set(), used = new Set();
const lower = new Map(Object.keys(AR).map(k => [k.toLowerCase(), k]));
const t = s => {
  if (s === co.phone || s === co.fax || /^\d+ \/ \d+$/.test(s)) return `<bdi dir="ltr">${s}</bdi>`;
  if (!/[A-Za-z]/.test(s) || s.startsWith('@@') || s === co.email) return s;
  const k = AR[s] ? s : lower.get(s.toLowerCase());
  if (k) { used.add(k); return AR[k]; }
  for (const [re, fn] of patterns) { const m = s.match(re); if (m) return fn(t, ...m.slice(1)); }
  missing.add(s); return s;
};
const raw = s => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&amp;/g, '&');
const attr = s => esc(t(raw(s)).replace(/<[^>]+>/g, ''));
const toArabic = html => html.split(/(<script[^]*?<\/script>|<[^>]+>)/).map((part, i) => i % 2
  ? part.startsWith('<script') ? part : part.replace(/ (alt|aria-label|title|placeholder|data-l|data-subject|content)="([^"]+)"/g, (m, n, v) => n === 'content' && !/name="description"|og:title|og:description/.test(part) ? m : ` ${n}="${attr(v)}"`)
  : part.replace(/\S(?:[^]*\S)?/, x => t(raw(x)))).join('');

// page() writes both languages: / in English, /ar/ in Arabic, with the same page addresses
const HERO = { en: `<p class="ar" lang="ar">لحب الطبخ</p><h1>For the love of cooking</h1>`, ar: `<p class="ar" lang="en">For the love of cooking</p><h1>لحب الطبخ</h1>` };
function page(slug, title, desc, body) { for (const lang of ['en', 'ar']) write(lang, slug, title, desc, body); }
function write(lang, slug, title, desc, body) {
  const isAr = lang === 'ar', lost = slug === '404', p = slug && !lost ? slug + '/' : '', h = lost ? '/' : slug ? '../' : '', b = isAr ? h + '../' : h; // h: this language's home, b: the site root
  const href = s => s ? `${h}${s}/` : (h || './'), url = l => SITE + (l === 'ar' ? 'ar/' : '') + p;
  const link = ([s, t]) => `<li><a href="${href(s)}"${s === slug ? ' aria-current="page"' : ''}>${t}</a></li>`;
  let html = `<!doctype html>
<html lang="${lang}" dir="${isAr ? 'rtl' : 'ltr'}" class="calm" data-base="${b}" data-lv="${liveV}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>${esc(title)}</title>
<meta name="description" content="${esc(desc)}">
<link rel="canonical" href="${url(lang)}">
<link rel="alternate" hreflang="en" href="${url('en')}"><link rel="alternate" hreflang="ar" href="${url('ar')}"><link rel="alternate" hreflang="x-default" href="${url('en')}">
<meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(desc)}"><meta property="og:image" content="${SITE}assets/img/share.jpg"><meta property="og:type" content="website"><meta property="og:locale" content="${isAr ? 'ar_SA' : 'en_US'}">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="${b}assets/img/favicon.png">
<link rel="preload" href="${b}assets/fonts/readex-pro-${isAr ? 'arabic' : 'latin'}-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="${b}assets/site.css">
<script>{const c=document.documentElement.classList,g=k=>{try{return localStorage.getItem(k)}catch{}},m=q=>matchMedia(q).matches,t=g('theme'),z=g('size');c.add('js');if(!m('(prefers-reduced-motion:reduce)'))c.remove('calm');if(t==='dark'||t!=='light'&&m('(prefers-color-scheme:dark)')){c.add('night');document.querySelector('meta[name=theme-color]').content='#10160d'}if(z&&z!=='1')c.add('size'+z);if(g('still'))c.add('paused')}</script>${slug ? '' : `\n<script type="application/ld+json">${JSON.stringify([ORG, { '@context': 'https://schema.org', '@type': 'WebSite', name: isAr ? 'الزهور المتحدة' : 'United Flowers', alternateName: isAr ? co.ar : co.legal, url: url(lang), inLanguage: lang }])}</script>`}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="logo" href="${href('')}"><img src="${b}assets/img/logo.webp" width="640" height="172" alt="United Flowers for Vegetable Oils Co., Ltd."></a>
<button class="burger" aria-expanded="false" aria-controls="nav" aria-label="Menu"><i></i></button>
<nav class="nav" id="nav" aria-label="Main"><ul>${NAV.map(n => n ? link(n) : `<li><details${RANGES.length > 2 ? ' class="many"' : ''}><summary>Products</summary><div class="menu" style="--n:${Math.min(4, Math.max(2, RANGES.length))}">${RANGES.map(r => `<a href="${href(r.slug)}"${r.slug === slug ? ' aria-current="page"' : ''}>${thumb(r).replace('~/', b)}<span>${r.menu}</span></a>`).join('')}<a class="all" href="${href('products')}"${slug === 'products' ? ' aria-current="page"' : ''}><span>All products</span></a></div></details></li>`).join('')}</ul></nav>
@@SWITCH@@
<div class="set"><button class="aa" id="aa" aria-expanded="false" aria-controls="panel" aria-label="Display settings"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17z" fill="currentColor" stroke="none"/></svg></button>
<div class="panel" id="panel" role="group" aria-label="Display settings" hidden><p>Appearance</p><div class="seg" data-k="theme"><button data-v="light">Light</button><button data-v="dark">Dark</button><button data-v="auto">Automatic</button></div><p>Text size</p><div class="seg az" data-k="size"><button data-v="0" aria-label="Small text">A</button><button data-v="1" aria-label="Normal text">A</button><button data-v="2" aria-label="Large text">A</button><button data-v="3" aria-label="Extra large text">A</button></div><p class="mv">Animations</p><div class="seg mv" data-k="still"><button data-v="">On</button><button data-v="1">Off</button></div></div></div>
</div><span class="bar" aria-hidden="true"></span></header>
<main id="main">
${body.replaceAll('~/assets/', b + 'assets/').replaceAll('~/send.php', b + 'send.php').replaceAll('@@LANG@@', lang).replaceAll('~/', h)}
</main>
<footer class="foot"><div class="wrap"><div class="g">
<div><a class="logo" href="${href('')}"><img src="${b}assets/img/logo.webp" width="640" height="172" alt="United Flowers home" style="width:auto"></a><p>We are all about bringing healthy fat and oil products from United Flowers to our customers.</p>@@NAME@@</div>
<div><h2>Company</h2><ul>${[NAV[1], NAV[3], NAV[4], NAV[5], NAV[6]].map(([s, t]) => `<li><a href="${href(s)}">${t}</a></li>`).join('')}</ul></div>
<div><h2>Products</h2><ul>${[...RANGES.map(r => [r.slug, r.menu]), ['products', 'All products']].map(([s, t]) => `<li><a href="${href(s)}">${t}</a></li>`).join('')}</ul></div>
<div><h2>Find us</h2>${co.legal}<br>${co.address.join('<br>')}<br><a href="${tel(co.phone)}">${co.phone}</a><br><a href="mailto:${co.email}">${co.email}</a></div>
</div><small>© 2024–${new Date().getFullYear()} United Flowers. All rights reserved.</small></div></footer>
<script src="${b}assets/site.js" defer></script><script src="${b}assets/live.js" defer></script>
</body>
</html>
`;
  if (isAr) html = toArabic(html).replace('!5m2!1sen!2sin', '!5m2!1sar!2ssa'); // the map in Arabic too
  html = html.replace('@@SWITCH@@', isAr ? `<a class="lang" href="${b}${p}" lang="en" hreflang="en">English</a>` : `<a class="lang" href="${b}ar/${p}" lang="ar" hreflang="ar">العربية</a>`)
    .replace('@@NAME@@', isAr ? `<p lang="en">${co.legal}</p>` : `<p lang="ar">${co.ar}</p>`).replace('@@HERO@@', HERO[lang]);
  if (lost) return writeFileSync(new URL('404.html', OUT), fresh(html).replace(/<link rel="(canonical|alternate)"[^>]*>\n?/g, '').replace('</title>', '</title>\n<meta name="robots" content="noindex">'));
  const dir = new URL((isAr ? 'ar/' : '') + (p || './'), OUT); mkdirSync(dir, { recursive: true }); writeFileSync(new URL('index.html', dir), fresh(html));
}

const table = rows => {
  if (!rows?.length) return '';
  const H = ['Item code', 'Name', 'Packaging', 'Unit', 'Per pallet', 'Shelf life'], keep = H.map((_, i) => rows.some(r => r[i]));
  return `<div class="scroll"><table class="stack"><thead><tr>${H.filter((_, i) => keep[i]).map(h => `<th scope="col">${h}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr>${r.map((c, i) => keep[i] ? `<td data-l="${H[i]}">${c}</td>` : '').join('')}</tr>`).join('')}</tbody></table></div>`;
};
// width and height are read from each file, so the page reserves the space before the picture arrives
const sizeOf = n => {
  const b = readFileSync(new URL(`assets/img/${n}.webp`, OUT)), kind = b.toString('latin1', 12, 16);
  if (kind === 'VP8X') return [1 + b.readUIntLE(24, 3), 1 + b.readUIntLE(27, 3)];
  if (kind === 'VP8L') { const v = b.readUInt32LE(21); return [(v & 0x3fff) + 1, ((v >>> 14) & 0x3fff) + 1]; }
  return [b.readUInt16LE(26) & 0x3fff, b.readUInt16LE(28) & 0x3fff];
};
const img = (n, alt, extra = 'loading="lazy"') => { const [w, h] = sizeOf(n); return `<img src="~/assets/img/${n}.webp" width="${w}" height="${h}" alt="${esc(alt)}" ${extra}>`; };
// pictures that come alive under the mouse (assets/live.js): data-live names the layered scene, data-cut how much of its top the square crop leaves out
const live = (n, alt, extra = 'loading="lazy"') => img(n, alt, `${extra} data-live="${n.replace(/^[nt]-/, '')}"${n.startsWith('n-') ? ` data-cut="${n.startsWith('n-i-') ? .23 : .185}"` : ''}`);
const has = n => n && existsSync(new URL(`assets/img/${n}.webp`, OUT));
const thumb = r => { const n = has(r.thumb) ? r.thumb : inRange(r.id)[0].cut; return img(n, ''); };
// a tile's picture: the brand's scene, or, until it has one, its pack photo on the brand's colour
const tile = (n, b, extra) => has(n) ? live(n, b.name, extra) : `<span class="plain">${img(b.cut, b.name, 'loading="lazy" data-hop')}</span>`;
const itemPic = (i, b, quiet = '') => has(i.img) ? live(i.img, i.title, 'loading="lazy"' + quiet) : `<span class="plain">${img(has(i.pack) ? i.pack : b.cut, i.title, 'loading="lazy" data-hop')}</span>`;
const loop = (n, alt) => `<video muted loop playsinline preload="none" poster="~/assets/video/${n}.webp" data-src="~/assets/video/${n}.mp4"${existsSync(new URL(`../united-flowers/assets/video/${n}-m.mp4`, import.meta.url)) ? ` data-small="~/assets/video/${n}-m.mp4"` : ''} aria-label="${esc(alt)}"></video>`;
const film = (n, label, p = '') => `<div class="film"${p}><video controls playsinline preload="none" poster="~/assets/video/${n}.webp" src="~/assets/video/${n}.mp4" aria-label="${esc(label)}"></video><button aria-label="Play: ${esc(label)}"></button></div>`;
const L = s => brands.find(b => b.slug === s);
const a = (s, t) => `<a class="go" href="~/${s}/">${t}</a>`;
const contactFacts = `<dl class="facts"><dt>Visit</dt><dd>${co.legal}<br>${co.address.join('<br>')}</dd><dt>Phone</dt><dd><a href="${tel(co.phone)}">${co.phone}</a></dd><dt>Fax</dt><dd>${co.fax}</dd><dt>Email</dt><dd><a href="mailto:${co.email}">${co.email}</a></dd></dl>`;
const form = (kind, subject, btn) => `<form action="~/send.php" data-to="${co.email}" data-subject="${subject}" method="post" enctype="multipart/form-data"${MAIL ? ' data-way="mail"' : ''}><input type="hidden" name="form" value="${kind}"><input type="hidden" name="lang" value="@@LANG@@"><div class="hp" aria-hidden="true"><input name="website" tabindex="-1" autocomplete="off"></div>
<label>Name<input name="your-name" autocomplete="name" maxlength="100" required></label><label>Phone<input name="your-phone" type="tel" autocomplete="tel" maxlength="40" required></label><label>Email<input name="your-email" type="email" autocomplete="email" maxlength="120" required></label>${kind === 'careers' && MAIL ? '<p>Your message opens in your email app. Please attach your CV there before sending.</p>' : ''}${kind === 'careers' && !MAIL ? '<label>Your CV<input name="cv" type="file" accept=".pdf,.doc,.docx,.jpg,.jpeg" required><small>One PDF, Word or JPEG file, up to 5 MB.</small></label>' : ''}<label>Message<textarea name="your-message" rows="6" maxlength="5000" required></textarea></label>
<button class="btn">${btn}</button><output></output></form>`;

/* ---------- home ---------- */
const slides = [
  ['hananoil', 'hanan-sfo', 'Hanan', 'Pure sunflower oil, in 1.5 and 5 litres.', '#ffd43a'],
  ['hananoil', 'hanan-olive', 'Hanan', 'Sunflower oil blended with olive oil.', '#c9da5b'],
  ['lamia-cooking-oil', 'lamia-1', 'Lamia', 'Sunflower, corn, blended corn and virgin olive.', '#ffb02e'],
  ['z-light', 'z-light', 'Z-light', 'Light in texture, neutral in taste.', '#bcd4ff'],
  ['frai-nakhil', 'nakhil', 'Frai Nakhil', 'Palm olein, from 1.5 to 20 litres.', '#dcec5a'],
  ['khlood-cooking-oil', 'khlood', 'Khlood', 'Palm olein that stays stable at high heat.', '#f79a3b'],
  ['ufvo-oil', 'uf-sunflower', 'UFVO', 'Pure RBD sunflower and soybean oil.', '#ffe27a'],
  ['ghoson-alsham', 'ghoson', 'Ghoson Alsham', 'Extra virgin olive oil, cold-pressed.', '#b7c56a'],
];
const plants = [['sunflower', 'hananoil', 'Sunflower', ['Hanan', 'Lamia', 'Z-light', 'UFVO Oil']], ['corn', 'z-light', 'Corn', ['Hanan', 'Lamia', 'Z-light']], ['canola', 'hananoil', 'Canola', ['Hanan']], ['soy', 'ufvo-oil', 'Soybean', ['UFVO Oil']], ['palm', 'khlood-cooking-oil', 'Palm olein', ['Khlood', 'Frai Nakhil']], ['olive', 'ghoson-alsham', 'Olive', ['Ghoson Alsham', 'Lamia']]];
// the line-up: brand page, cut-out, height compared with a 1.5-litre bottle
const family = [['unigold-croissant-margarine-sheets', 'unigold', .78], ['butter-cup', 'buttercup', .66], ['khlood-cooking-oil', 'khlood', 1.16], ['hananoil', 'hanan-sfo', 1], ['hanan', 'hanan-ghee', 1.1], ['z-light', 'z-light', 1], ['frai-nakhil', 'nakhil', 1.02], ['ufvo-oil', 'uf-sunflower', 1.18], ['lamia-cooking-oil', 'lamia-1', 1], ['saba-vegetable-ghee', 'saba-ghee', .92], ['linda-pure-butter-ghee', 'linda-range', 1.1], ['ghoson-alsham', 'ghoson-range', .92], ['bakers-street', 'bakers', .8]];
// what bursts out of a pack on the home slides and brand pages (assets/live/b-*.webp)
const bits = { hananoil: 'petal oil', 'lamia-cooking-oil': 'petal cherry', 'z-light': 'oil petal', 'khlood-cooking-oil': 'samosa palm', 'frai-nakhil': 'fry', 'ufvo-oil': 'petal bean', 'ghoson-alsham': 'olive oil', 'unigold-croissant-margarine-sheets': 'crumb curl', 'unigold-pastry-margarine': 'crumb curl', 'butter-cup': 'curl', 'bakers-street': 'flour crumb', hanan: 'almond rice', 'linda-pure-butter-ghee': 'pist', 'saba-vegetable-ghee': 'oil curl' };
const shots = [
  ['f-plant', 'Our home is Jeddah', 'Established in 2009-10 to manufacture, refine and pack a complete range of fats and vegetable oils.'],
  ['f-tanks', 'Stored', 'Oil waits in our own tank farm, right beside the plant.'],
  ['f-lab', 'Tested', 'Hygiene, quality and customer satisfaction are among the values we work by.'],
  ['f-fill', 'Filled', 'The factory is equipped with the latest technologies and well-experienced staff.'],
  ['f-cap', 'Sealed', 'Every step follows the provisions of health regulations.'],
  ['f-tins', 'Packed', 'Bottles, tins, cartons and jerry cans, for homes and for industry.'],
  ['f-stack', 'On its way', 'To customers across the MENA and Levant region.'],
];
const kit = [['chef', 'For chefs on the line'], ['fryer', 'For the deep fryer'], ['breakfast', 'For the breakfast table'], ['wok', 'For the hottest wok'], ['baking', 'For baking at home'], ['bakery', 'For bakeries, before sunrise']];
page('', 'United Flowers | Edible oils and fats, made in Jeddah', 'United Flowers for Vegetable Oils manufactures, refines and packs edible oils and fats in Jeddah, Saudi Arabia: UniGold, Buttercup, Baker’s Street, Hanan, Linda, Saba, Lamia, Khlood, Z-light and more.', `
<section class="pin" id="pour"><div class="stage"><noscript><svg class="still" viewBox="-80 -114 160 226" aria-hidden="true"><clipPath id="dropclip"><path d="M0,-108C12,-62 72,-14 72,34A72,72 0 1 1 -72,34C-72,-14 -12,-62 0,-108Z"/></clipPath><image href="~/assets/seq/pour-w-060.webp" x="-196" y="-110" width="392" height="220.5" clip-path="url(#dropclip)"/><path d="M0,-108C12,-62 72,-14 72,34A72,72 0 1 1 -72,34C-72,-14 -12,-62 0,-108Z" fill="none" stroke="#fff" stroke-width="5"/></svg></noscript><canvas aria-hidden="true"></canvas>
<div class="hero">@@HERO@@<p class="lead">Edible oils and fats, manufactured, refined and packed in Jeddah.</p></div>
<div class="hint" aria-hidden="true"><i></i>Scroll to pour</div>
<div class="cap"><p>It starts with a flower.</p></div><div class="cap"><p>And ends in kitchens across the MENA and Levant region.</p></div>
</div></section>

<section class="sec wrap"><p class="say">At United Flowers we value the ever-growing number of customers and consumers of our products.</p>
<div><p class="lead" data-r>It motivates us to continuously realise our lasting endeavour to keep them satisfied. Our overall strength and expertise in manufacturing and distribution, constantly being improved to adapt to the modern techniques available in our field, remains fully committed to our ambition of household recognition for quality, value and convenience in the FMCG sector.</p><p data-r style="--i:1">${a('about-story', 'Read our story')}</p></div></section>

<section class="wrap ours"><h2 data-r>Our ranges</h2><div class="rcards${RANGES.length > 2 ? ' many' : ''}">${RANGES.map((r, i) => `<a href="~/${r.slug}/" style="--c:${inRange(r.id)[0].bg};--i:${i % 3}" data-r>${tile(r.pic, inRange(r.id)[0])}<div><h3>${r.title}</h3><p>${r.lead}</p><span class="go">See products</span></div></a>`).join('')}</div></section>

<section class="pin" id="cut"><div class="stage"><div class="cutc"><canvas role="img" aria-label="A knife curling a slice from a block of butter"></canvas></div><div class="steps">
<div><h2>Fats for every kind of baking</h2><p class="lead">Margarine, butter, blends, ghee and shortening, for bakers and for home.</p>${a('fat-range-products', 'See the fat range')}</div>
<div><h2>Layers that lift</h2><p class="lead">UniGold sheets are exceptionally pliable and don’t crack during lamination.</p>${a('unigold-croissant-margarine-sheets', 'UniGold')}</div>
<div><h2>Real buttery taste</h2><p class="lead">Buttercup is 99.9% milk fat. Baker’s Street and Hanan blend it with vegetable fats.</p><div class="links">${a('butter-cup', 'Buttercup')}${a('bakers-street', 'Baker’s Street')}${a('hanan', 'Hanan')}</div></div>
<div><h2>Ghee, the traditional way</h2><p class="lead">Linda from pure cow’s milk. Saba with an authentic fenugreek, smoky taste.</p><div class="links">${a('linda-pure-butter-ghee', 'Linda')}${a('saba-vegetable-ghee', 'Saba')}</div></div>
</div></div></section>

<section class="sec plants"><div class="wrap"><h2 data-r>It starts with a plant</h2><p class="lead" data-r>Point at a plant, or tap it.</p></div><div class="six">${plants.map(([n, s, t, who], i) => `<a href="~/${s}/" data-p style="--n:${i}">${live('t-i-' + n, t)}<b>${t}</b><span class="who"><i>Used in</i>${who.map(w => `<span>${w}</span>`).join('')}</span></a>`).join('')}</div></section>

<section class="cook" style="--c:${dishes[0].c}"><div class="wrap cookg"><div class="cookt"><h2 data-r>What are you cooking?</h2><p class="lead" data-r>Choose a dish and see what suits it.</p><div class="chips" role="tablist" aria-label="Dishes">${dishes.map((d, i) => `<button role="tab" id="dt${i}" aria-controls="dp${i}" aria-selected="${!i}"${i ? ' tabindex="-1"' : ''}>${d.name[0]}</button>`).join('')}</div></div>
${dishes.map((d, i) => `<div class="dish${i ? '' : ' on'}" data-c="${d.c}"><div class="pic">${live('t-d-' + d.id, d.name[0])}</div><div class="dinfo" role="tabpanel" id="dp${i}" aria-labelledby="dt${i}"><h3>${d.say[0]}</h3><p>Good with</p><ul>${d.picks.map(([s, n, c]) => `<li><a href="~/${s}/">${img(c, '', 'loading="lazy" data-hop')}<span>${n}</span></a></li>`).join('')}</ul></div></div>`).join('\n')}</div></section>

<section class="pin" id="oils"><div class="stage"><div class="track">
<div class="slide txt" data-c="#ffc914" style="--c:#ffc914"><div><h2>An oil for every kitchen</h2><p class="lead">Sunflower, corn, canola, soybean, palm olein and olive.</p>${a('oil-range-products', 'See the oil range')}</div></div>
${slides.map(([s, im, n, t, c]) => `<div class="slide" data-c="${c}" style="--c:${c}"><span class="ghost" aria-hidden="true">${n.split(' ')[0]}</span><div><h3>${n}</h3><p class="lead">${t}</p>${a(s, 'See ' + n)}</div>${img(im, L(s).name + ' pack', `loading="lazy" data-hop="big" data-bits="${bits[s] || 'oil'}"`)}</div>`).join('\n')}
</div><div class="pips" aria-hidden="true"><i></i></div></div></section>

<section class="dark"><div class="pin" id="plant"><div class="stage">${shots.map(([i, h, t], k) => `<div class="shot">${img(i, 'United Flowers factory: ' + h.toLowerCase())}<div>${k ? `<h3>${h}</h3>` : `<h2 style="font-size:clamp(38px,6.4vw,100px)">${h}</h2>`}<p>${t}</p></div></div>`).join('')}</div></div>
<div class="wrap sec"><div class="filmhead"><h2 data-r>Watch the factory film</h2><p class="lead" data-r style="--i:1">From the air to the filling line, in one minute and fifty seconds.</p></div>${film('factory-film', 'United Flowers factory film', ' data-p="half"')}</div></section>

<section class="sec wrap"><h2 data-r>Wherever food is made</h2><div class="kit">${kit.map(([v, c], i) => `<figure data-r="zoom" style="--i:${i % 3}">${loop(v, c)}<figcaption>${c}</figcaption></figure>`).join('')}</div></section>

<section class="fam"><div class="wrap"><h2 data-r>The whole family</h2><p class="lead" data-r>Run your finger or mouse along the row.</p></div><div class="lineup" dir="ltr">${[...family, ...listed.filter(b => !family.some(f => f[0] === b.slug)).map(b => [b.slug, b.cut, b.height || 1])].map(([s, c, h]) => `<a href="~/${s}/" style="--h:${h}">${img(c, L(s).short || L(s).name)}</a>`).join('')}</div></section>

<section class="wrap" style="padding-block:clamp(72px,10vw,160px)"><h2 data-r>Our brands</h2><div class="mosaic">${[...new Map(listed.map(b => [b.logo || b.slug, b])).values()].map((b, i) => `<a href="~/${b.slug}/" data-r="zoom" style="--i:${i % 4}"${b.logo ? '' : ' class="w"'}>${b.logo ? img('l-' + b.logo, b.short || b.name) : `<b>${b.name}</b>`}</a>`).join('')}</div></section>

<section class="sunny sec clip"><div class="wrap fan"><div><h2 data-r>Your name on our oils and fats</h2><p class="lead" data-r>Customers are equal partners of United Flowers. We also give them the opportunity to produce private labels under their own brand name.</p><div class="btns" data-r><a class="btn" href="~/contact-us/">Talk to us</a><a class="btn" style="background:var(--ink)" href="~/catalogue/">Open the catalogue</a></div></div>
<div class="sheets" data-p="half">${[['12', -2], ['30', 2], ['24', -1], ['36', 1], ['01', 0]].map(([n, k]) => `<img src="~/assets/cat/${n}.webp" alt="" width="900" height="1273" loading="lazy" style="--k:${k}">`).join('')}</div></div></section>

<section class="sec clip"><div class="wrap"><div class="filmhead" style="margin:0"><h2 data-r>Meet us at the exhibition</h2><p data-r>${a('gallery', 'See the gallery')}</p></div></div><div class="clip"><div class="strip">${['image4', 'image6', 'image1-1', 'image3-1', 'image1', 'image2'].map(n => img(`g-${n}-t`, 'The United Flowers team and visitors at our exhibition stand')).join('')}</div></div></section>

<section class="dark sec"><div class="wrap two"><div><h2 data-r>Let’s work together</h2><p data-r style="margin-top:34px"><a class="btn sun" href="~/contact-us/">Send us a message</a></p></div>${contactFacts}</div></section>`);

/* ---------- ranges ---------- */
const rangePage = (slug, title, lead, list, extra = '') => page(slug, `${title} | United Flowers`, lead, `
<section class="sunny"><div class="wrap head"><h1>${title}</h1><p class="lead">${lead}</p></div></section>
<section class="wrap sec"><div class="range">${list.map((b, i) => { const w = list.length % 3 === 1 && i === list.length - 1 && b.wide === 'w-olive'; return `<a href="~/${b.slug}/"${w ? ' class="w"' : ''} style="--c:${b.bg};--i:${i % 3}" data-r>${w ? `<picture><source media="(min-width:821px)" srcset="~/assets/img/w-olive.webp">${live(b.tall, b.name, 'loading="lazy" data-wide="w-olive"')}</picture>` : tile(b.tall, b)}<div><h2>${b.short || b.name}</h2><p>${b.line}</p>${b.say ? `<p class="say1">${b.say[0]}</p>` : ''}<span class="go">See products</span></div></a>`; }).join('')}</div></section>${extra}`);
const EXTRA = { oil: `
<section class="bleed" data-p>${loop('wok', 'A chef tossing vegetables in a hot wok')}</section>
<section class="wrap sec two"><h2 data-r>Cooking oil pack sizes</h2><div data-r>${table([['', '', '1.5 Ltr × 6', '', '', '2 years'], ['', '', '5 Ltr × 4', '', '', '2 years'], ['', '', '10 Ltr', '', '', '2 years'], ['', '', '15 kg', '', '', '2 years'], ['', '', '17 Ltr', '', '', '2 years']])}</div></section>` };
for (const r of RANGES) rangePage(r.slug, r.title, r.lead, inRange(r.id), EXTRA[r.id]);

/* ---------- every product, with a search and a button per range ---------- */
const cards = listed.flatMap(b => b.items.map((i, k) => ({ b, i, k, r: RANGES.find(r => r.id === b.range) })));
page('products', 'All products | United Flowers', 'Every United Flowers product in one place. Search by name, or choose a range.', `
<section class="sunny"><div class="wrap head"><h1>All products</h1><p class="lead">Search by name, or choose a range.</p></div></section>
<section class="wrap prods"><div class="tools"><input type="search" id="q" placeholder="Search products" aria-label="Search products" autocomplete="off"><div class="chips" role="group" aria-label="Ranges"><button data-range="" aria-pressed="true">All</button>${RANGES.map(r => `<button data-range="${r.id}" aria-pressed="false">${r.short}</button>`).join('')}</div><output id="found"></output></div>
<div class="grid">${cards.map(({ b, i, k, r }) => { const nm = b.short || b.name, key = [i.title, b.name, nm, r.short, i.tag || '']; return `<a class="card" href="~/${b.slug}/#p${k + 1}" data-range="${r.id}" data-q="${esc([...key, ...key.filter(Boolean).map(t)].join(' '))}" style="--c:${b.bg}"><div class="pic">${itemPic(i, b, ' data-quiet')}</div><b>${i.title}</b><span class="of"><i>${nm}</i><i>${r.short}</i></span></a>`; }).join('')}</div><p class="none lead" hidden>No products match. Try another word.</p></section>`);

/* ---------- brands ---------- */
// portrait product photos sit beside the packaging table instead of being cropped to a banner
const isSplit = b => b.range === 'oil' && b.rows && b.photo?.startsWith('p-');
for (const b of brands) {
  const sib = listed.filter(x => x.range === b.range && x.slug !== b.slug), rs = ranges.find(r => r.id === b.range);
  page(b.slug, `${b.name} | United Flowers`, b.line, `
<section class="phero" style="--c:${b.bg}"><div class="wrap"><div><p class="crumb"><a href="~/${rs.slug}/">${rs.menu}</a></p><h1>${b.name}</h1><p class="lead">${b.line}</p><a class="btn" href="~/contact-us/">Ask for a quote</a></div>${img(b.cut, b.name, `fetchpriority="high" data-hop="big" data-bits="${bits[b.slug] || 'oil'}"`)}</div></section>
<div class="wrap" style="--c:${b.bg}">${b.items.map((i, k) => {
    const t = `${i.tag ? `<span class="tag">${i.tag}</span>` : ''}<h2>${i.title}</h2><p>${i.text}</p>${i.application ? `<h3>Application</h3><p>${i.application}</p>` : ''}${i.advantages ? `<h3>Advantages</h3><p>${i.advantages}</p>` : ''}${i.note ? `<h3>Butter blend range</h3><p>${i.note}</p>` : ''}${table(i.rows)}`;
    return has(i.img) || has(i.pack) ? `<section class="item" id="p${k + 1}"><div class="pic${has(i.img) ? '' : ' sq'}" data-r="zoom">${itemPic(i, b)}</div><div data-r>${t}</div></section>${i.video ? `</div><section class="bleed" data-p>${loop(i.video, i.video === 'ghee' ? 'Melted ghee being poured into a mixing bowl' : 'A knife curling a slice from a block of butter')}</section><div class="wrap" style="--c:${b.bg}">` : ''}` : `<section class="item solo" id="p${k + 1}" data-r>${t}</section>`;
  }).join('')}</div>
${b.say ? `<section class="shout" style="--c:${b.bg}"><p data-r>${b.say[0]}</p></section>` : ''}
${isSplit(b) || b.items.at(-1).video ? '' : b.video ? `<section class="bleed" data-p>${loop(b.video, 'A chef tossing vegetables in a hot wok')}</section>` : b.photo ? `<section class="bleed" data-p>${img(b.photo, '')}</section>` : ''}
${isSplit(b) ? `<section class="split"><div class="ph" data-p>${img(b.photo, b.name + ' photographed for the catalogue')}</div><div class="tx"><h2 data-r>Packaging</h2><div data-r>${table(b.rows)}</div></div></section>` : b.rows ? `<section class="wrap sec"><h2 data-r>Packaging</h2><div data-r>${table(b.rows)}</div></section>` : ''}
${b.wide ? `<section class="wide" data-r>${b.wide.startsWith('w-') ? live(b.wide, b.name + ' packs with their ingredients') : img(b.wide, b.name + ' packs with their ingredients')}</section>` : ''}
${b.yt ? `<section class="wrap" style="padding-block:clamp(60px,8vw,120px)"><div class="yt" style="background-image:url(~/assets/seq/pour-w-060.webp)"><button class="btn sun" data-id="${b.yt}">Play video from YouTube</button></div><p><a class="go" href="https://www.youtube.com/watch?v=${b.yt}">Watch on YouTube</a></p></section>` : ''}
${sib.length ? `<section class="wrap sec"><h2 data-r>${rs.more}</h2><div class="more">${sib.map(x => `<a href="~/${x.slug}/" style="--c:${x.bg}">${img(x.cut, '', 'loading="lazy" data-hop')}<span>${x.name}</span></a>`).join('')}</div></section>` : ''}`);
}

/* ---------- about ---------- */
const li = x => x.map(t => `<li data-r>${t}</li>`).join('');
page('about-story', 'Our story | United Flowers', 'United Flowers was established in 2009-10 in Jeddah and manufactures, refines and packs a complete range of fats and vegetable oils for the MENA and Levant region.', `
<section class="phero" style="--c:var(--sun)"><div class="wrap"><div><h1>Our story</h1><p class="lead">Established in 2009-10 in Jeddah, to become one of the largest industrial companies specialised in manufacturing, refining and packing a complete range of fats and vegetable oils.</p></div>${img('factory-front', 'The United Flowers building in Jeddah', 'fetchpriority="high" style="border-radius:32px;filter:none"')}</div></section>
<section class="wrap sec two start"><h2 data-r>From Jeddah to the MENA and Levant region</h2><div class="prose lead" data-r><p>The United Flowers factory is distinguished by being equipped with the latest technologies, and by well-experienced staff who follow all the provisions of health regulations and maintain high quality standards.</p><p>This enables the company to provide distinguished, stable, high-quality products that cover the needs of consumers and industrial customers, in the local as well as the international market.</p><p>Customers are equal partners of United Flowers: we also give them the opportunity to produce private labels under their own brand name.</p></div></section>
<section class="bleed" data-p>${img('f-tanks', 'The tank farm at the United Flowers factory')}</section>
<section class="wrap sec two start"><div data-r><h2>Mission</h2><p class="lead" style="margin-top:22px">To continuously contribute to society by maximising the value of healthy goods in terms of quality, price and delivery, in order to promote a healthy lifestyle.</p></div><div data-r style="--i:1"><h2>Vision</h2><p class="lead" style="margin-top:22px">To build a strong, favourable identity by producing and distributing healthy products of the oils and fats industry into all MENA regions.</p></div></section>
<section class="dark sec"><div class="wrap two start"><h2 data-r>What we value</h2><ul class="vals">${li(['We conduct our business with all transparency and honesty, a sign of our integrity.', 'Hygiene, quality and customer satisfaction.', 'Hard work, dedication and achievement.', 'We earn the trust of those around us by honouring and respecting our employees, clients and partners.'])}</ul></div></section>
<section class="wrap sec two start"><div><h2 data-r style="margin-bottom:30px">Goals</h2><ul class="list lead">${li(['To play our part in developing a healthy society.', 'To deliver our desired results.', 'To contribute in the market continuously with innovation and technology.'])}</ul></div><div><h2 data-r style="margin-bottom:30px">Objectives</h2><ul class="list lead">${li(['To be valued business partners for our clients.', 'To achieve excellence in everything we do.', 'To search for new and improved best practices.'])}</ul></div></section>
<section class="wrap" data-r>${film('factory-film', 'United Flowers factory film')}</section>
<section class="wrap sec two start"><h2 data-r>Quality policy and company scope</h2><div class="prose" data-r><p class="lead">We at UFVO are committed to producing and delivering safe and legal products with consistent quality, meeting customers’ expectations through continuous improvement of systems, by setting and monitoring objectives at relevant levels within the organisation.</p>
<h3 style="margin:1.6em 0 .6em">Quality management system</h3><p>The scope of United Flowers for Vegetable Oils Company Ltd, Jeddah, is the processing, filling and packing of edible oil and fats. The company:</p><p>a) needs to demonstrate its ability to consistently provide product that meets customer and applicable statutory and regulatory requirements;</p><p>b) aims to enhance customer satisfaction through the effective application of the system, including processes for continual improvement of the system and the assurance of conformity to customer and applicable statutory and regulatory requirements.</p><p>Note 1: As per the international standard, the term “product” only applies to a) product intended for, or required by, a customer; b) any intended output resulting from the product realisation processes.</p><p>Note 2: Statutory and regulatory requirements can be expressed as legal requirements.</p></div></section>`);

/* ---------- catalogue, gallery, careers, contact ---------- */
// from catalogue.mjs: the number of pages, and which carry a scene that can move
const { count: PAGES, scenes: MOVES } = JSON.parse(readFileSync(new URL('./catalogue/pages.json', import.meta.url)));
const lv = (n, front) => MOVES[n] ? `<div class="lv${front ? ' fr' : ''}" data-live="${MOVES[n]}" data-top="cat-${pg(n)}.webp"></div>` : '';
const pdfMB = Math.round(readFileSync(new URL('assets/united-flowers-catalogue.pdf', OUT)).length / 1048576);
const pg = n => String(n).padStart(2, '0');
page('catalogue', 'Catalogue | United Flowers', 'Browse or download the United Flowers product catalogue, in English and Arabic.', `
<section class="sunny"><div class="wrap head"><h1>Catalogue</h1><p class="lead">All ${PAGES} pages of our products, in English and Arabic, with item codes and packaging.</p><p style="margin-top:28px"><a class="btn" href="~/assets/united-flowers-catalogue.pdf" download>Download PDF (${pdfMB} MB)</a></p></div></section>
<section class="sec clip"><div class="wrap"><div class="book" dir="ltr" role="group" aria-label="Catalogue flip book">${Array.from({ length: Math.ceil(PAGES / 2) }, (_, i) => `<div class="leaf"><img data-src="~/assets/cat/${pg(i * 2 + 1)}.webp" alt="Catalogue page ${i * 2 + 1}"><img data-src="~/assets/cat/${pg(i * 2 + 2)}.webp" alt="Catalogue page ${i * 2 + 2}">${lv(i * 2 + 1, true)}${lv(i * 2 + 2)}</div>`).join('')}</div>
<p class="tip"><span class="m">Point at a product to bring it to life. Click a page to turn it.</span><span class="f">Tap a product to bring it to life. Swipe to turn the page.</span></p>
<div class="ctl" dir="ltr"><button class="btn" id="pv">Previous</button><output id="pg" style="min-width:7em;text-align:center"></output><button class="btn" id="nx">Next</button></div></div>
<div class="pages" dir="ltr">${Array.from({ length: PAGES }, (_, i) => `<div><img src="~/assets/cat/${pg(i + 1)}.webp" alt="Catalogue page ${i + 1}" loading="lazy" width="900" height="1273">${lv(i + 1)}</div>`).join('')}</div></section>`);

const photos = [['image2-1', 'Our stand under the exhibition hall lights'], ['image4', 'Group photo at the stand'], ['image3-1', 'Visitors gathered beside our products'], ['image1-1', 'A meeting at the stand'], ['image6', 'A group around the table at the stand'], ['image5', 'A group at the stand, below the United Flowers sign'], ['image2', 'Talking with visitors at the counter'], ['image3', 'At the reception desk'], ['image1', 'Five people at the front of the stand']];
page('gallery', 'Gallery | United Flowers', 'Video and photos of United Flowers at the Riyadh exhibition.', `
<section class="sunny"><div class="wrap head"><h1>Gallery</h1><p class="lead">United Flowers at the Riyadh exhibition.</p></div></section>
<section class="wrap sec">${film('exhibition', 'United Flowers at the Riyadh exhibition', ' data-p="half"')}</section>
<section class="wrap" style="padding-bottom:clamp(72px,10vw,160px)"><div class="gal">${photos.map(([n, t]) => `<button data-full="~/assets/img/g-${n}.webp" data-r aria-label="Enlarge: ${t}">${img(`g-${n}-t`, t)}</button>`).join('')}</div></section>
<dialog class="box" aria-label="Photo"><img alt=""><button class="x" aria-label="Close">×</button><button class="pv" aria-label="Previous photo">‹</button><button class="nx" aria-label="Next photo">›</button></dialog>`);

page('careers', 'Careers | United Flowers', 'Apply to work with United Flowers for Vegetable Oils in Jeddah.', `
<section class="bleed" data-p style="height:min(56svh,560px)">${img('f-lab', '', '')}</section>
<section class="wrap sec two start"><div><h1 data-r>Work with us</h1><p class="lead" data-r style="margin-top:26px">Tell us who you are and the work you do. We earn the trust of those around us by honouring and respecting our employees, clients and partners.</p></div>${form('careers', 'Career enquiry', 'Send application')}</section>`);
page('contact-us', 'Contact us | United Flowers', `Contact United Flowers in Jeddah: ${co.phone}, ${co.email}.`, `
<section class="sunny"><div class="wrap head"><h1>Contact us</h1><p class="lead">Fill in your details to consult with us about our products and services.</p></div></section>
<section class="wrap sec two start"><div data-r><h2>Jeddah</h2>${contactFacts}</div><div data-r style="--i:1"><h2 style="margin-bottom:30px">Leave us a message</h2>${form('contact', 'Website enquiry', 'Send message')}</div></section>
<iframe class="map" src="${esc(co.map)}" title="Map: ${co.legal}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
<p class="wrap maplink"><a class="go" href="${co.place}">Open in Google Maps</a></p>`);

// one page for any address that no longer exists, in both languages; the host shows it from any folder
write('en', '404', 'Page not found | United Flowers', 'This page is not on the United Flowers website.', `
<section class="sunny"><div class="wrap head"><h1>Page not found</h1><p class="lead">This address is not on our website any more. Our products are all here.</p><p class="btns"><a class="btn" href="~/products/">All products</a> <a class="btn" href="~/">Home</a></p>
<div lang="ar" style="margin-top:70px;text-align:right"><h2 style="letter-spacing:0;line-height:1.4">الصفحة غير موجودة</h2><p class="lead" style="margin-inline:0">هذا العنوان لم يعد موجودًا في موقعنا. جميع منتجاتنا هنا.</p><p class="btns"><a class="btn" href="~/ar/products/">جميع المنتجات</a> <a class="btn" href="~/ar/">الرئيسية</a></p></div></div></section>`);

const urls = ['', 'about-story', 'products', ...RANGES.map(r => r.slug), ...brands.map(b => b.slug), 'catalogue', 'careers', 'gallery', 'contact-us'];
writeFileSync(new URL('sitemap.xml', OUT), `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${urls.flatMap(u => ['', 'ar/'].map(l => `<url><loc>${SITE}${l}${u ? u + '/' : ''}</loc></url>`)).join('')}</urlset>\n`);
writeFileSync(new URL('robots.txt', OUT), `User-agent: *\nAllow: /\n\nSitemap: ${SITE}sitemap.xml\n`);
console.log(urls.length + ' pages built, in English and Arabic');
const idle = Object.keys(AR).filter(k => !used.has(k)); if (idle.length) console.log('ar.mjs entries no page uses:', idle);
if (missing.size) { console.error('No Arabic in ar.mjs for:', [...missing]); process.exit(1); }
