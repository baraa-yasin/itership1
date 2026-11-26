// EMicroLearn - shared components (header, footer, services) + mobile menu.
// The page language comes from <html lang="en|ar">, so the same code serves both versions.
const lang = document.documentElement.lang;
const other = lang === 'en' ? 'ar' : 'en';

// ---- All shared text lives here (easy to edit / translate) ----
const T = {
  en: {
    nav: [['Home','index.html'],['About','about.html'],['Services','services.html'],['Articles','blog.html'],['Partners','partners.html'],['Contact','contact.html']],
    login: 'Login', switchTo: 'العربية',
    footAbout: 'A modern digital learning platform for interactive and inclusive education.',
    quick: 'Quick Links', services: 'Our Services', contact: 'Contact',
    rights: '© 2026 EMicroLearn. All rights reserved.', privacy: 'Privacy Policy', terms: 'Terms of Use',
    place: 'Palestine',
    svc: [
      ['📖','Interactive Books','Rich multimedia books with audio, video and activities.'],
      ['🔤','Language Learning','Interactive lessons and real-life practice.'],
      ['🎥','Live Virtual Lessons','Real-time classes with expert instructors.'],
      ['📚','Digital Library','eBooks, audiobooks and learning resources.'],
      ['🎮','Educational Games','Fun games that build knowledge and skills.'],
      ['🎯','Education Strategies','Proven methods to improve learning outcomes.'],
    ],
    more: 'Learn more',
  },
  ar: {
    nav: [['الرئيسية','index.html'],['من نحن','about.html'],['خدماتنا','services.html'],['المقالات','blog.html'],['شركاؤنا','partners.html'],['تواصل معنا','contact.html']],
    login: 'تسجيل الدخول', switchTo: 'English',
    footAbout: 'منصة تعليمية رقمية حديثة للتعليم التفاعلي الشامل.',
    quick: 'روابط سريعة', services: 'خدماتنا', contact: 'تواصل معنا',
    rights: '© 2026 EMicroLearn. جميع الحقوق محفوظة.', privacy: 'سياسة الخصوصية', terms: 'شروط الاستخدام',
    place: 'فلسطين',
    svc: [
      ['📖','الكتب التفاعلية','كتب رقمية غنية بالصوت والفيديو والأنشطة.'],
      ['🔤','تعلم اللغات','دروس تفاعلية وتطبيق عملي.'],
      ['🎥','الحصص الافتراضية','حصص مباشرة مع معلمين مختصين.'],
      ['📚','المكتبة الرقمية','كتب إلكترونية وصوتية وموارد تعليمية.'],
      ['🎮','الألعاب التعليمية','ألعاب ممتعة تنمي المعرفة والمهارات.'],
      ['🎯','استراتيجيات التعليم','أساليب مجربة لتحسين نتائج التعلم.'],
    ],
    more: 'اكتشف المزيد',
  },
}[lang];

// ---- Header ----
function renderHeader() {
  const here = location.pathname.split('/').pop() || 'index.html';
  const slugs = ['interactive-books','language-learning','live-lessons','digital-library','educational-games','education-strategies'];
  const cls = h => h === here ? 'text-brand font-bold border-b-2 border-accent' : 'text-navy hover:text-brand';
  const plain = T.nav.map(([l, h]) => `<a href="${h}" class="py-2 ${cls(h)}">${l}</a>`).join('');
  const desk = T.nav.map(([l, h]) => h !== 'services.html' ? `<a href="${h}" class="py-2 ${cls(h)}">${l}</a>` :
    `<div class="relative group"><a href="${h}" class="py-2 ${cls(h)}">${l} ▾</a>
       <div class="absolute start-0 top-full hidden group-hover:block group-focus-within:block bg-white shadow-xl rounded-xl p-2 w-60 border">
         ${T.svc.map((s, i) => `<a href="${slugs[i]}.html" class="block px-3 py-2 rounded-lg hover:bg-soft text-sm">${s[0]} ${s[1]}</a>`).join('')}</div></div>`).join('');
  const langMenu = `<div class="relative group"><button class="text-sm border border-slate-200 rounded-full px-3 py-1 hover:bg-soft" aria-haspopup="true">🌐 ${lang.toUpperCase()} ▾</button>
      <div class="absolute end-0 top-full hidden group-hover:block group-focus-within:block bg-white shadow-xl rounded-xl p-1 w-32 border text-sm">
        <a class="block px-3 py-2 rounded-lg hover:bg-soft" href="../en/${here}">English</a><a class="block px-3 py-2 rounded-lg hover:bg-soft" href="../ar/${here}">العربية</a></div></div>`;
  const signup = lang === 'ar' ? '<a href="contact.html" class="hidden lg:inline-block border border-brand text-brand text-sm font-semibold rounded-full px-4 py-2">أنشئ حساباً</a>' : '';
  document.getElementById('site-header').innerHTML = `
    <div class="max-w-6xl mx-auto px-4 h-16 flex items-center justify-between gap-4">
      <a href="index.html"><img src="../assets/images/emicrolearn_logo.png" alt="EMicroLearn" class="h-10 w-auto"></a>
      <nav class="hidden md:flex gap-6 text-sm items-center" aria-label="Main">${desk}</nav>
      <div class="flex items-center gap-2">
        <button aria-label="Search" class="text-lg px-1">🔍</button>${langMenu}${signup}
        <a href="#" class="hidden sm:inline-block bg-accent text-white text-sm font-semibold rounded-full px-4 py-2">👤 ${T.login}</a>
        <button id="menu-btn" class="md:hidden p-2 text-2xl" aria-label="Menu" aria-expanded="false">☰</button>
      </div>
    </div>
    <nav id="mobile-menu" class="hidden md:hidden flex-col px-4 pb-4 gap-3 border-t">${plain}</nav>`;
  const btn = document.getElementById('menu-btn'), menu = document.getElementById('mobile-menu');
  const toggle = () => { const open = menu.classList.toggle('hidden') === false; menu.classList.toggle('flex', open); btn.setAttribute('aria-expanded', open); };
  btn.addEventListener('click', toggle);
  // Mobile bottom navigation (as in the mobile designs)
  const tab = (icon, label, href) => `<a href="${href}" class="py-2 ${href === here ? 'text-brand font-bold' : 'text-slate-600'}"><div>${icon}</div>${label}</a>`;
  document.body.insertAdjacentHTML('beforeend', `<nav class="md:hidden fixed bottom-0 inset-x-0 z-40 bg-white border-t grid grid-cols-4 text-center text-xs" aria-label="Mobile">
    ${tab('🏠', T.nav[0][0], 'index.html')}${tab('🧩', T.nav[2][0], 'services.html')}${tab('📚', T.nav[3][0], 'blog.html')}
    <button id="more-btn" class="py-2 text-slate-600"><div>☰</div>${lang === 'en' ? 'More' : 'المزيد'}</button></nav>`);
  document.body.classList.add('pb-16', 'md:pb-0');
  document.getElementById('more-btn').addEventListener('click', () => { window.scrollTo({ top: 0, behavior: 'smooth' }); toggle(); });
}

// ---- Footer ----
function renderFooter() {
  const ar = lang === 'ar';
  const col = (title, items) => `<div><h4 class="font-bold mb-3">${title}</h4><ul class="space-y-2 text-sm text-white/75">${items.join('')}</ul></div>`;
  const li = (l, h) => `<li><a href="${h}" class="hover:text-white">${l}</a></li>`;
  const support = (ar ? [['مركز المساعدة', 'contact.html'], ['الأسئلة الشائعة', 'contact.html#faq'], ['الدعم الفني', 'contact.html']] : [['Help Center', 'contact.html'], ['FAQs', 'contact.html#faq'], ['Technical Support', 'contact.html']])
    .concat([[T.privacy, 'privacy.html'], [T.terms, 'terms.html']]);
  const slugs = ['interactive-books','language-learning','live-lessons','digital-library','educational-games','education-strategies'];
  document.getElementById('site-footer').innerHTML = `
    <div class="relative"><div class="max-w-6xl mx-auto px-4 py-12 grid gap-8 sm:grid-cols-2 lg:grid-cols-5">
      <div><img src="../assets/images/emicrolearn_logo_white.png" alt="EMicroLearn" class="h-10 w-auto mb-3">
        <p class="text-sm text-white/75">${T.footAbout}</p>
        <div class="flex gap-2 mt-4">${['in','f','◎','▶','X'].map(x => `<a href="#" aria-label="${x}" class="w-8 h-8 rounded-full bg-white/15 grid place-items-center text-xs font-bold">${x}</a>`).join('')}</div></div>
      ${col(T.quick, T.nav.slice(0, 4).map(([l, h]) => li(l, h)))}
      ${col(T.services, T.svc.map((s, i) => li(s[1], slugs[i] + '.html')))}
      ${col(ar ? 'الدعم' : 'Support', support.map(([l, h]) => li(l, h)))}
      ${col(T.contact, ['<li>info@emicrolearn.com</li>', '<li dir="ltr" class="text-start">(+970) 2 123 4567</li>', `<li>${T.place}</li>`])}
    </div>
    <div class="max-w-6xl mx-auto px-4 pb-8">
      <form data-form data-ok="${ar ? 'البريد صحيح. لم يتم ربط النشرة بعد.' : 'Email is valid. Newsletter backend is not connected yet.'}" data-bad="${ar ? 'أدخل بريداً صحيحاً.' : 'Enter a valid email.'}" novalidate class="flex flex-wrap gap-2 items-center bg-white/10 rounded-2xl p-4">
        <label class="font-semibold text-sm" for="nl">${ar ? 'اشترك في نشرتنا البريدية' : 'Subscribe to our newsletter'}</label>
        <input id="nl" type="email" required placeholder="${ar ? 'أدخل بريدك الإلكتروني' : 'Enter your email'}" class="flex-1 min-w-48 rounded-full px-4 py-2 text-navy text-sm">
        <button class="bg-accent rounded-full px-5 py-2 text-sm font-semibold">${ar ? 'اشترك' : 'Subscribe'}</button>
        <p class="form-msg w-full text-sm" role="status"></p></form></div>
    <div class="border-t border-white/10 text-xs text-white/60"><div class="max-w-6xl mx-auto px-4 py-4 flex flex-wrap justify-between gap-2">
      <span>${T.rights}</span><span><a href="privacy.html">${T.privacy}</a> | <a href="terms.html">${T.terms}</a> | <a href="sitemap.html">${ar ? 'خريطة الموقع' : 'Sitemap'}</a></span></div></div></div>`;
}

// ---- Services grid (any page can add <div id="services-grid">) ----
function renderServices() {
  const el = document.getElementById('services-grid');
  if (!el) return;
  const slugs = ['interactive-books','language-learning','live-lessons','digital-library','educational-games','education-strategies'];
  el.innerHTML = T.svc.map(([icon, title, text], i) => `
    <a href="${slugs[i]}.html" class="bg-white rounded-2xl p-6 shadow-sm border border-slate-100 hover:shadow-lg hover:-translate-y-1 transition">
      <img src="../assets/images/svc-${i+1}.webp" alt="${title}" loading="lazy" class="h-36 w-full object-cover rounded-xl mb-4">
      <h3 class="font-bold text-navy mb-1">${title}</h3>
      <p class="text-sm text-slate-600 mb-3">${text}</p>
      <span class="text-sm font-semibold text-accent">${T.more} <span class="inline-block rtl:rotate-180">→</span></span>
    </a>`).join('');
}

renderHeader(); renderFooter(); renderServices();

// ---- Search + category filter (blog, library, games). Items: .item[data-cat] ----
(function () {
  const q = document.querySelector('[data-search]');
  const chips = document.querySelectorAll('[data-chip]');
  const items = document.querySelectorAll('.item');
  if (!items.length || (!q && !chips.length)) return;
  let cat = 'all';
  const apply = () => {
    const term = q ? q.value.trim().toLowerCase() : '';
    let shown = 0;
    items.forEach(el => {
      const ok = (cat === 'all' || el.dataset.cat === cat) && el.textContent.toLowerCase().includes(term);
      el.classList.toggle('hidden', !ok); if (ok) shown++;
    });
    const empty = document.getElementById('empty');
    if (empty) empty.classList.toggle('hidden', shown > 0);   // "no results" state
  };
  if (q) q.addEventListener('input', apply);
  chips.forEach(c => c.addEventListener('click', () => {
    cat = c.dataset.chip; apply();
    chips.forEach(x => x.classList.toggle('bg-brand', x === c)); chips.forEach(x => x.classList.toggle('text-white', x === c));
  }));
})();

// ---- Gallery lightbox: click any .zoom tile ----
document.querySelectorAll('.zoom').forEach(el => el.addEventListener('click', () => {
  const box = document.createElement('div');
  box.className = 'fixed inset-0 z-[60] bg-navy/90 grid place-items-center p-6 cursor-pointer';
  box.setAttribute('role', 'dialog');
  box.innerHTML = `<div class="max-w-2xl w-full aspect-video rounded-2xl bg-white grid place-items-center text-center p-6"><div>${el.dataset.img ? `<img src="${el.dataset.img}" alt="" class="max-h-64 mx-auto rounded-xl mb-2">` : `<div class="text-7xl mb-2">${el.dataset.icon}</div>`}<p class="font-bold">${el.dataset.title}</p></div></div>`;
  const close = () => { box.remove(); document.removeEventListener('keydown', esc); };
  const esc = e => e.key === 'Escape' && close();
  box.addEventListener('click', close); document.addEventListener('keydown', esc);
  document.body.appendChild(box);
}));

// ---- Forms: validate only. No backend yet, so we never claim the message was sent. ----
document.querySelectorAll('form[data-form]').forEach(f => f.addEventListener('submit', e => {
  e.preventDefault();
  const msg = f.querySelector('.form-msg'), ok = f.checkValidity();
  if (!ok) f.reportValidity();
  msg.textContent = ok ? f.dataset.ok : f.dataset.bad;
  msg.className = 'form-msg text-sm mt-3 ' + (ok ? 'text-brand' : 'text-accent');
}));

// ---- Slider (testimonials): arrows + dots ----
document.querySelectorAll('[data-slider-wrap]').forEach(w => {
  const s = w.querySelector('[data-slider]'), dots = w.querySelector('[data-dots]'), n = s.children.length;
  const rtl = getComputedStyle(s).direction === 'rtl';
  dots.innerHTML = [...Array(n)].map((_, i) => `<i class="w-2.5 h-2.5 rounded-full ${i ? 'bg-slate-300' : 'bg-accent'}"></i>`).join('');
  const go = dir => s.scrollBy({ left: dir * (rtl ? -1 : 1) * s.children[0].offsetWidth, behavior: 'smooth' });
  w.querySelector('[data-prev]').addEventListener('click', () => go(-1));
  w.querySelector('[data-next]').addEventListener('click', () => go(1));
  s.addEventListener('scroll', () => { const i = Math.min(n - 1, Math.round(Math.abs(s.scrollLeft) / s.children[0].offsetWidth)); [...dots.children].forEach((d, k) => d.className = `w-2.5 h-2.5 rounded-full ${k === i ? 'bg-accent' : 'bg-slate-300'}`); });
});
