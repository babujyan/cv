(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let toastEl;
  function toast(msg) {
    if (!toastEl) { toastEl = document.createElement('div'); toastEl.className = 'toast'; toastEl.setAttribute('role', 'status'); document.body.append(toastEl); }
    toastEl.textContent = msg; toastEl.classList.add('show');
    clearTimeout(toast.t); toast.t = setTimeout(() => toastEl.classList.remove('show'), 3200);
  }
  let snowing = false;
  function snow() {
    if (snowing) return; snowing = true;
    toast('Powder day! Fresh snow on the ridge.');
    const ride = document.getElementById('ride');
    if (ride && ride.beginElement) setTimeout(() => ride.beginElement(), 600);
    if (reduce) { setTimeout(() => snowing = false, 3000); return; }
    const c = document.createElement('canvas'); c.className = 'snow'; document.body.append(c);
    const x = c.getContext('2d');
    const bg = getComputedStyle(document.body).backgroundColor.match(/\d+/g) || [255, 255, 255];
    const dark = (+bg[0] + +bg[1] + +bg[2]) / 3 < 128; const dpr = devicePixelRatio || 1;
    const size = () => { c.width = innerWidth * dpr; c.height = innerHeight * dpr; };
    size(); addEventListener('resize', size);
    const flakes = Array.from({ length: 170 }, () => ({ x: Math.random() * innerWidth, y: Math.random() * -innerHeight, r: 1 + Math.random() * 2.6, v: .6 + Math.random() * 1.4, s: Math.random() * 6 }));
    const end = performance.now() + 9000;
    (function frame(t) {
      x.setTransform(dpr, 0, 0, dpr, 0, 0); x.clearRect(0, 0, innerWidth, innerHeight);
      const fade = Math.max(0, Math.min(1, (end + 2000 - t) / 2000));
      x.fillStyle = dark ? `rgba(255,255,255,${0.9 * fade})` : `rgba(48,98,140,${0.55 * fade})`;
      for (const f of flakes) {
        f.y += f.v; f.x += Math.sin((t / 900) + f.s) * .5;
        if (f.y > innerHeight + 5 && t < end) { f.y = -5; f.x = Math.random() * innerWidth; }
        const s = Math.round(f.r * 1.6); x.fillRect(Math.round(f.x / 3) * 3, Math.round(f.y / 3) * 3, s + 1, s + 1);
      }
      if (fade > 0) requestAnimationFrame(frame); else { c.remove(); removeEventListener('resize', size); snowing = false; }
    })(performance.now());
  }
  // Konami code, or simply type "snow"
  const konami = ['ArrowUp','ArrowUp','ArrowDown','ArrowDown','ArrowLeft','ArrowRight','ArrowLeft','ArrowRight','b','a'];
  let k = 0, typed = '';
  addEventListener('keydown', e => {
    const key = e.key.length === 1 ? e.key.toLowerCase() : e.key;
    k = key === konami[k] ? k + 1 : (key === konami[0] ? 1 : 0);
    if (k === konami.length) { k = 0; snow(); }
    if (key.length === 1) { typed = (typed + key).slice(-4); if (typed === 'snow') snow(); }
  });
  document.querySelector('.flake')?.addEventListener('click', snow);
  const glider = document.querySelector('.glider');
  glider?.addEventListener('click', () => {
    if (glider.classList.contains('thermal')) return;
    glider.classList.add('thermal'); toast('Found a thermal. Climbing!');
    setTimeout(() => glider.classList.remove('thermal'), 3300);
  });
  console.log('%cHi there 👋', 'font: 600 16px sans-serif; color:#30628c',
    '\nYou opened the console, so here is a hint: type "snow" on the page, try the Konami code, or catch the paraglider.');
})();
