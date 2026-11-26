// Replaces the emoji used as placeholders with clean line SVG icons (same style as the design references).
// To change an icon, edit its path below. Flags and unknown emoji are left untouched.
(function () {
  const P = {
    book:'<path d="M2 4h6a4 4 0 0 1 4 4v13a3 3 0 0 0-3-3H2z"/><path d="M22 4h-6a4 4 0 0 0-4 4v13a3 3 0 0 1 3-3h7z"/>',
    lib:'<path d="M4 3v18M9 3v18M14 5l4.5 16M19 4l2 .5"/>',
    lang:'<path d="m5 8 6 6M4 14l6-6 2-3M2 5h12M7 2h1M22 22l-5-10-5 10M14 18h6"/>',
    video:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m10 9 5 3-5 3z"/>',
    game:'<rect x="2" y="6" width="20" height="12" rx="5"/><path d="M6 12h4M8 10v4M15 13h.01M18 11h.01"/>',
    target:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    cap:'<path d="M22 10 12 5 2 10l10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
    users:'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.5 3-6 6.5-6s6.5 2.5 6.5 6"/><circle cx="17" cy="9" r="2.5"/><path d="M17 14c2.5 0 4.5 1.8 4.5 4.5"/>',
    user:'<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
    award:'<circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 8 5-3 5 3-1.5-8"/>',
    hands:'<path d="M2 12l4-4 4 1 3-2 5 3 4 3M2 12l6 6 2-1 2 2 2-1 2 1 4-4"/>',
    leaf:'<path d="M11 20A7 7 0 0 1 4 13c0-6 7-9 16-9 0 9-3 16-9 16z"/><path d="M4 21c3-6 6-9 10-11"/>',
    bulb:'<path d="M9 18h6M10 22h4M12 2a6 6 0 0 0-4 10.5c.8.8 1 1.5 1 2.5h6c0-1 .2-1.7 1-2.5A6 6 0 0 0 12 2z"/>',
    eye:'<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    bank:'<path d="M3 21h18M5 21V10M9 21V10M15 21V10M19 21V10M2 10l10-7 10 7z"/>',
    monitor:'<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
    globe:'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
    check:'<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
    trophy:'<path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0zM7 6H4v2a3 3 0 0 0 3 3M17 6h3v2a3 3 0 0 1-3 3"/>',
    phone:'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    mail:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    pin:'<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    cal:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    hand:'<path d="M9 11V5a1.5 1.5 0 0 1 3 0v6M12 10a1.5 1.5 0 0 1 3 0v1M15 11a1.5 1.5 0 0 1 3 0v3a6 6 0 0 1-6 6h-1a6 6 0 0 1-5-3l-2-4a1.5 1.5 0 0 1 2.5-1.5L9 14"/>',
    layers:'<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
    chart:'<path d="M4 20V10M10 20V4M16 20v-8M22 20H2"/>',
    cloud:'<path d="M7 18a4 4 0 0 1-.5-8A6 6 0 0 1 18 9a4.5 4.5 0 0 1-.5 9z"/>',
    bolt:'<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
    shield:'<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
    gem:'<path d="M6 3h12l4 6-10 12L2 9zM2 9h20M9 3l-2 6 5 12 5-12-2-6"/>',
    clip:'<rect x="6" y="4" width="12" height="17" rx="2"/><path d="M9 4h6v3H9zM9 12h6M9 16h4"/>',
    search:'<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
    chat:'<path d="M21 12a8 8 0 0 1-12 7l-5 1 1.5-4.5A8 8 0 1 1 21 12z"/>',
    compass:'<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
    repeat:'<path d="M17 2l4 4-4 4M3 11V9a3 3 0 0 1 3-3h15M7 22l-4-4 4-4M21 13v2a3 3 0 0 1-3 3H3"/>',
    link:'<path d="M10 14a4 4 0 0 0 5.5 0l3-3a4 4 0 0 0-5.5-5.5l-1 1M14 10a4 4 0 0 0-5.5 0l-3 3a4 4 0 0 0 5.5 5.5l1-1"/>',
    clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    board:'<rect x="3" y="4" width="18" height="11" rx="1"/><path d="M12 15v5M8 21l4-1 4 1"/>',
    puzzle:'<path d="M10 4a2 2 0 1 1 4 0v2h4v4h2a2 2 0 1 1 0 4h-2v6H4V4z"/>',
    gear:'<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/>',
    rocket:'<path d="M5 15c-1 2-1 4-1 5 1 0 3 0 5-1M14 4c4-1 6-1 6-1s0 2-1 6l-7 7-4-4z"/><circle cx="15" cy="9" r="1.5"/>',
    mobile:'<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
    signal:'<path d="M4 20v-3M9 20v-7M14 20V9M19 20V4"/>',
    map:'<path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2zM9 4v14M15 6v14"/>',
    home:'<path d="M3 11 12 3l9 8v10H3z"/><path d="M9 21v-7h6v7"/>'
  };
  const M = {'📖':'book','📚':'lib','🔤':'lang','▶️':'video','▶':'video','🎥':'video','🎬':'video','🎮':'game','🎯':'target','🎓':'cap','👥':'users','🧒':'users','👤':'user','🏅':'award','🤝':'hands',
    '🌿':'leaf','💡':'bulb','🧠':'bulb','👁️':'eye','🏛️':'bank','🖥️':'monitor','💻':'monitor','🌍':'globe','🌐':'globe','✅':'check','🏆':'trophy','📞':'phone','✉️':'mail','📍':'pin','🗓️':'cal','📅':'cal',
    '👆':'hand','🧊':'layers','📊':'chart','📈':'chart','☁️':'cloud','⚡':'bolt','🛡️':'shield','💎':'gem','📋':'clip','🔍':'search','🗣️':'chat','🎙️':'chat','💬':'chat','🧭':'compass','🔁':'repeat',
    '🔗':'link','🕘':'clock','⏱':'clock','👩‍🏫':'board','🧩':'puzzle','⚙️':'gear','🚀':'rocket','📱':'mobile','📶':'signal','🗺️':'map','🏠':'home'};
  const PINK = new Set(['game','lang','target','bolt','rocket','bulb','chart','hands','award']);
  const strip = s => s.replace(/\uFE0F/g, '');
  const keys = Object.keys(M).map(strip).sort((a, b) => b.length - a.length);
  const re = new RegExp('(' + keys.join('|') + ')\\uFE0F?', 'g');
  const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const lookup = {}; Object.keys(M).forEach(k => lookup[strip(k)] = M[k]);
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const nodes = []; while (walker.nextNode()) nodes.push(walker.currentNode);
  nodes.forEach(n => {
    const p = n.parentElement; if (!p || /^(SCRIPT|STYLE|TEXTAREA|TITLE|OPTION)$/.test(p.tagName)) return;
    re.lastIndex = 0; if (!re.test(n.nodeValue)) return;
    const white = p.closest('.text-white, footer, .bg-accent');
    const html = esc(n.nodeValue).replace(re, m => {
      const name = lookup[strip(m)], col = white ? 'currentColor' : (PINK.has(name) ? '#E953A0' : '#0076A8');
      return `<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="${col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display:inline-block;width:1.15em;height:1.15em;vertical-align:-0.2em">${P[name]}</svg>`;
    });
    const span = document.createElement('span'); span.innerHTML = html; n.replaceWith(...span.childNodes);
  });
})();
