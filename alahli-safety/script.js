{
const root = document.documentElement, $ = s => document.querySelector(s);
const arTitle = document.title, enTitle = 'Al-Ahly Distinguished Safety Equipment Establishment';
const langBtn = $('#lang'), menu = $('#menu'), nav = $('#nav'), box = $('#box'), form = $('#f');

// Arabic lives in the HTML; English lives in data-en, data-en-alt and data-en-label.
const swap = (attr, get, set) => document.querySelectorAll(`[${attr}]`).forEach(el => {
  const ar = get(el), en = el.getAttribute(attr);
  el._t = lang => set(el, lang === 'en' ? en : ar);
  texts.push(el._t);
});
const texts = [];
swap('data-en', el => el.textContent, (el, v) => { el.textContent = v; });
swap('data-en-alt', el => el.alt, (el, v) => { el.alt = v; });
swap('data-en-label', el => el.ariaLabel, (el, v) => { el.ariaLabel = v; });

function setLang(lang) {
  root.lang = lang;
  root.dir = lang === 'en' ? 'ltr' : 'rtl';
  document.title = lang === 'en' ? enTitle : arTitle;
  langBtn.textContent = lang === 'en' ? 'العربية' : 'English';
  langBtn.lang = lang === 'en' ? 'ar' : 'en';
  texts.forEach(f => f(lang));
  try { localStorage.setItem('lang', lang); } catch {}
}
let saved = new URLSearchParams(location.search).get('lang');
try { saved ||= localStorage.getItem('lang'); } catch {}
if (saved === 'en') setLang('en');
langBtn.onclick = () => setLang(root.lang === 'en' ? 'ar' : 'en');

const toggle = open => { nav.classList.toggle('open', open); menu.setAttribute('aria-expanded', open); };
menu.onclick = () => toggle(!nav.classList.contains('open'));
nav.onclick = e => { if (e.target.closest('a')) toggle(false); };

$('.wk').onclick = e => {
  const b = e.target.closest('button');
  if (!b) return;
  const src = b.querySelector('img'), big = box.querySelector('img');
  big.src = src.src; big.alt = src.alt;
  box.querySelector('p').textContent = src.alt;
  box.showModal();
};
box.onclick = e => { if (e.target === box || e.target.closest('button')) box.close(); };

form.onsubmit = e => {
  e.preventDefault();
  const v = id => form.elements[id].value.trim(), en = root.lang === 'en';
  const subject = (en ? 'Survey request: ' : 'طلب معاينة: ') + v('s');
  const body = [[en ? 'Name' : 'الاسم', v('n')], [en ? 'Mobile' : 'الجوال', v('p')], [en ? 'Service' : 'الخدمة', v('s')], [en ? 'Details' : 'التفاصيل', v('m')]].map(r => r.join(': ')).join('\r\n');
  location.href = `mailto:Alahli.center@yahoo.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
};
}
