// Mobile menu
(() => {
  const btn = document.querySelector('.menu-btn');
  const nav = document.getElementById('site-nav');
  if (!btn || !nav) return;

  const setOpen = open => {
    btn.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('open', open);
  };

  btn.addEventListener('click', () => setOpen(btn.getAttribute('aria-expanded') !== 'true'));
  nav.addEventListener('click', e => { if (e.target.closest('a')) setOpen(false); });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && nav.classList.contains('open')) { setOpen(false); btn.focus(); }
  });
  matchMedia('(min-width: 861px)').addEventListener('change', e => { if (e.matches) setOpen(false); });
})();

// Hero figure: draw noisy I/Q samples, compute their covariance and show the main eigenvector (PCA)
(() => {
  const svg = document.getElementById('pca');
  if (!svg) return;
  const dots = svg.querySelector('#dots'), ell = svg.querySelector('#ell'), vec = svg.querySelector('#vec'),
        head = svg.querySelector('#head'), origin = svg.querySelector('#origin'),
        out = document.getElementById('pca-out'), btn = document.getElementById('resample');
  const N = 260, S = 26, C0 = 200;
  let seed = 11;
  const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const gauss = () => { let u = 0; while (!u) u = rnd(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * rnd()); };
  const X = x => C0 + x * S, Y = y => C0 - y * S;
  const f = n => n.toFixed(1);

  function draw(theta, s1, s2) {
    const c = Math.cos(theta), s = Math.sin(theta), pts = [];
    for (let i = 0; i < N; i++) { const a = gauss() * s1, b = gauss() * s2; pts.push([a * c - b * s, a * s + b * c]); }
    let mx = 0, my = 0;
    for (const [x, y] of pts) { mx += x; my += y; }
    mx /= N; my /= N;
    let sxx = 0, syy = 0, sxy = 0;
    for (const [x, y] of pts) { const dx = x - mx, dy = y - my; sxx += dx * dx; syy += dy * dy; sxy += dx * dy; }
    sxx /= N - 1; syy /= N - 1; sxy /= N - 1;
    const mid = (sxx + syy) / 2, d = Math.hypot((sxx - syy) / 2, sxy), l1 = mid + d, l2 = mid - d;
    const ang = 0.5 * Math.atan2(2 * sxy, sxx - syy);

    dots.innerHTML = pts.map(([x, y]) => `<circle cx="${f(X(x))}" cy="${f(Y(y))}" r="2.6"/>`).join('');
    const cx = X(mx), cy = Y(my);
    ell.setAttribute('cx', f(cx)); ell.setAttribute('cy', f(cy));
    ell.setAttribute('rx', f(2 * Math.sqrt(l1) * S)); ell.setAttribute('ry', f(2 * Math.sqrt(l2) * S));
    ell.setAttribute('transform', `rotate(${(-ang * 180 / Math.PI).toFixed(2)} ${f(cx)} ${f(cy)})`);
    const L = 2 * Math.sqrt(l1), ex = X(mx + L * Math.cos(ang)), ey = Y(my + L * Math.sin(ang));
    const ux = Math.cos(ang), uy = -Math.sin(ang);
    vec.setAttribute('x1', f(cx)); vec.setAttribute('y1', f(cy)); vec.setAttribute('x2', f(ex)); vec.setAttribute('y2', f(ey));
    head.setAttribute('x1', f(ex - ux * 6)); head.setAttribute('y1', f(ey - uy * 6)); head.setAttribute('x2', f(ex)); head.setAttribute('y2', f(ey));
    origin.setAttribute('cx', f(cx)); origin.setAttribute('cy', f(cy));
    const deg = ((ang * 180 / Math.PI) % 180 + 180) % 180;
    out.innerHTML = `<span>samples <b>${N}</b></span><span class="lam">λ1 <b>${l1.toFixed(2)}</b></span><span class="lam">λ2 <b>${l2.toFixed(2)}</b></span><span class="ang">angle <b>${deg.toFixed(0)}°</b></span>`;
    out.setAttribute('aria-label', `Largest eigenvalue ${l1.toFixed(2)}, smallest ${l2.toFixed(2)}, main axis at ${deg.toFixed(0)} degrees.`);
  }

  function show() {
    svg.classList.remove('drawn');
    void svg.getBoundingClientRect();
    requestAnimationFrame(() => svg.classList.add('drawn'));
  }

  draw(0.76, 2.0, 0.6);
  show();
  btn.addEventListener('click', () => {
    draw(rnd() * Math.PI, 1.6 + rnd() * 0.6, 0.45 + rnd() * 0.35);
    show();
  });
})();
