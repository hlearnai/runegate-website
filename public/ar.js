// Runegate website: stars, typing, and AR windows powering up as they come into view (ar.gd _pw_begin)
document.documentElement.classList.add('js');
(() => {
  const c = document.getElementById('stars'), x = c.getContext('2d'); let s = [], w, h;
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function size(){ w = c.width = innerWidth * devicePixelRatio; h = c.height = innerHeight * devicePixelRatio;
    s = Array.from({length: Math.round(w * h / 11000)}, () => ({x: Math.random()*w, y: Math.random()*h, r: Math.random()*1.3+.3, p: Math.random()*6.28, v: Math.random()*.02+.004})); }
  function draw(){ x.clearRect(0,0,w,h); for (const t of s){ t.p += t.v; x.globalAlpha = .25 + .55*Math.abs(Math.sin(t.p));
    x.fillStyle = '#cfefff'; x.beginPath(); x.arc(t.x, t.y, t.r*devicePixelRatio, 0, 6.28); x.fill(); } if (!still) requestAnimationFrame(draw); }
  addEventListener('resize', size); size(); draw();
})();
(() => {
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting){ e.target.classList.add('on'); io.unobserve(e.target); } }), {threshold: .12});
  document.querySelectorAll('.pw').forEach((el, i) => { el.style.animationDelay = (el.closest('.statuses,.notices,.offers,.grid4') ? (Array.from(el.parentNode.children).indexOf(el) * 0.12) : 0) + 's'; io.observe(el); });
  // the NEXT strip types itself in (ar.gd _guide: 95 letters a second)
  const t = document.querySelector('.type'); if (t){ const full = t.dataset.text; let n = 0;
    const step = () => { t.textContent = full.slice(0, ++n); if (n < full.length) setTimeout(step, 1000/95); };
    setTimeout(step, 700); }
})();
