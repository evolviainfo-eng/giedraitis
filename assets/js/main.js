/* Giedraitis / Architektai — main.js */
(function () {
  var d = document, w = window;
  var reduced = w.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* smooth scroll — Lenis, lerp only */
  if (!reduced && typeof w.Lenis === 'function') {
    var lenis = new w.Lenis({ lerp: 0.1, smoothWheel: true, syncTouch: false });
    var lraf = function (t) { lenis.raf(t); requestAnimationFrame(lraf); };
    requestAnimationFrame(lraf);
  }

  /* language switch */
  var alt = w.__alt || { lt: '/', en: '/en/' };
  var isEN = d.documentElement.lang === 'en';
  function langHTML(m) {
    return '<a href="' + alt.lt + '"' + (isEN ? '' : ' class="is-cur"') + '>LT</a>' +
           '<a href="' + alt.en + '"' + (isEN ? ' class="is-cur"' : '') + '>EN</a>';
  }
  var ls = d.getElementById('langsw'); if (ls) ls.innerHTML = langHTML();
  var lsm = d.getElementById('langswm'); if (lsm) lsm.innerHTML = langHTML();

  /* nav state + auto-hide on scroll down */
  var nav = d.getElementById('nav');
  var lastY = 0;
  function onScroll() {
    if (!nav) return;
    var y = w.scrollY;
    nav.classList.toggle('is-solid', y > 40);
    if (!d.body.classList.contains('m-open')) {
      if (y > 420 && y > lastY + 4) nav.classList.add('is-hidden');
      else if (y < lastY - 4 || y <= 420) nav.classList.remove('is-hidden');
    }
    lastY = y;
  }
  onScroll();
  w.addEventListener('scroll', onScroll, { passive: true });

  /* mobile menu */
  var burger = d.getElementById('burger'), mnav = d.getElementById('mnav');
  if (burger && mnav) {
    burger.addEventListener('click', function () {
      var open = d.body.classList.toggle('m-open');
      mnav.hidden = !open;
      burger.setAttribute('aria-expanded', open);
      if (nav) nav.classList.toggle('is-solid', open || w.scrollY > 40);
      d.body.style.overflow = open ? 'hidden' : '';
    });
  }

  /* reveals */
  var els = [].slice.call(d.querySelectorAll('.rv, .rv-img, .rv-mask'));
  function showAll() { d.documentElement.classList.add('rv-all'); }
  if (reduced || !('IntersectionObserver' in w)) {
    showAll();
  } else {
    /* group-stagger: siblings entering together share incremental delays */
    var io = new IntersectionObserver(function (entries) {
      var batch = entries.filter(function (e) { return e.isIntersecting; });
      batch.forEach(function (e, i) {
        var el = e.target;
        el.style.setProperty('--d', Math.min(i * 80, 400) + 'ms');
        el.classList.add('in');
        io.unobserve(el);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    els.forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.top < w.innerHeight * 0.92) { el.classList.add('in'); } /* above fold: no reveal */
      else io.observe(el);
    });
    setTimeout(function () {
      els.forEach(function (el) { el.classList.add('in'); });
    }, 2500);
    d.addEventListener('visibilitychange', function () {
      if (d.visibilityState === 'visible') onScroll();
    });
    w.addEventListener('load', function () {
      els.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.top < w.innerHeight && r.bottom > 0) el.classList.add('in');
      });
    });
  }

  /* hero plate expands to full-bleed as you scroll */
  var hfig = d.querySelector('.hero2-fig');
  if (hfig && !reduced && w.innerWidth >= 1024) {
    var hTick = false;
    function hExp() {
      var base = (w.innerWidth - Math.min(w.innerWidth, 1680)) / 2 + 48;
      var p = Math.min(w.scrollY / (w.innerHeight * 0.55), 1);
      hfig.style.setProperty('--hx', (base * (1 - p)) + 'px');
      hTick = false;
    }
    w.addEventListener('scroll', function () {
      if (!hTick) { hTick = true; requestAnimationFrame(hExp); }
    }, { passive: true });
    hExp();
  }

  /* statement quote — words brighten with scroll */
  var qs = d.getElementById('quoteScrub');
  if (qs) {
    var qws = [].slice.call(qs.querySelectorAll('.qw'));
    if (reduced || !qws.length) { qws.forEach(function (x) { x.classList.add('on'); }); }
    else {
      var qTick = false, qOn = -1;
      function qUpd() {
        var r = qs.getBoundingClientRect();
        var p = Math.min(Math.max((w.innerHeight * 0.86 - r.top) / (w.innerHeight * 0.62), 0), 1);
        var n = Math.round(p * qws.length);
        if (n !== qOn) {
          qws.forEach(function (x, i) { x.classList.toggle('on', i < n); });
          qOn = n;
        }
        qTick = false;
      }
      w.addEventListener('scroll', function () {
        if (!qTick) { qTick = true; requestAnimationFrame(qUpd); }
      }, { passive: true });
      qUpd();
    }
  }

  /* archive hover preview */
  var apst = d.getElementById('apStage');
  if (apst) {
    var apSlides = [].slice.call(apst.querySelectorAll('.ap-slide'));
    var apRows = [].slice.call(d.querySelectorAll('#alist .arow'));
    var apCur = 0;
    apRows.forEach(function (row, i) {
      row.addEventListener('mouseenter', function () {
        if (i === apCur || !apSlides[i]) return;
        apSlides[apCur].classList.remove('is-on');
        apSlides[i].classList.add('is-on');
        apCur = i;
      });
    });
  }

  /* essay wide-image parallax — media only, ≤5%, desktop */
  var plx = [].slice.call(d.querySelectorAll('.proj-hero--tall .imgw img'));
  if (plx.length && !reduced && w.innerWidth >= 1024) {
    var pTick = false;
    function doPlx() {
      var vh = w.innerHeight;
      plx.forEach(function (img) {
        var r = img.getBoundingClientRect();
        if (r.bottom < 0 || r.top > vh) return;
        var c = (r.top + r.height / 2 - vh / 2) / (vh / 2 + r.height / 2); /* -1..1 */
        img.style.transform = 'scale(1.05) translateY(' + (c * 2.2) + '%)';
      });
      pTick = false;
    }
    w.addEventListener('scroll', function () {
      if (!pTick) { pTick = true; requestAnimationFrame(doPlx); }
    }, { passive: true });
    w.addEventListener('load', doPlx);
  }

  /* archive filters */
  var filters = d.getElementById('filters');
  if (filters) {
    var state = { t: '', p: '' };
    var rows = [].slice.call(d.querySelectorAll('.arow'));
    filters.addEventListener('click', function (e) {
      var b = e.target.closest('.fbtn');
      if (!b) return;
      state[b.dataset.f] = b.dataset.v;
      [].slice.call(filters.querySelectorAll('.fbtn[data-f="' + b.dataset.f + '"]')).forEach(function (x) {
        x.classList.toggle('is-on', x === b);
      });
      var vi = 0;
      rows.forEach(function (r) {
        var ok = (!state.t || r.dataset.t === state.t) && (!state.p || r.dataset.p === state.p);
        r.classList.toggle('is-hid', !ok);
        r.classList.remove('reflow');
        if (ok) {
          void r.offsetWidth;
          r.style.animationDelay = Math.min(vi * 40, 240) + 'ms';
          r.classList.add('reflow');
          vi++;
        }
      });
    });
  }

  /* form (demo, inline success) */
  var form = d.getElementById('cform');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = d.getElementById('f-name'), ct = d.getElementById('f-contact');
      var err = d.getElementById('ferr');
      var bad = false;
      [name, ct].forEach(function (i) {
        var empty = !i.value.trim();
        i.classList.toggle('is-err', empty);
        if (empty) bad = true;
      });
      if (bad) { err.hidden = false; (name.value.trim() ? ct : name).focus(); return; }
      err.hidden = true;
      form.hidden = true;
      d.getElementById('fok').hidden = false;
    });
  }

  /* cross-page fade fallback + prefetch (View Transitions handles capable browsers) */
  var supportsVT = 'startViewTransition' in d || (w.CSS && CSS.supports && CSS.supports('view-transition-name: root'));
  var seen = {};
  d.addEventListener('pointerover', function (e) {
    var a = e.target.closest('a[href^="/"]');
    if (!a || seen[a.href]) return;
    seen[a.href] = 1;
    var l = d.createElement('link'); l.rel = 'prefetch'; l.href = a.href;
    d.head.appendChild(l);
  });
  if (!supportsVT && !reduced) {
    d.addEventListener('click', function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
      var a = e.target.closest('a');
      if (!a || a.target === '_blank') return;
      var href = a.getAttribute('href');
      if (!href || href.charAt(0) === '#' || /^(mailto:|tel:|http)/.test(href)) return;
      e.preventDefault();
      d.body.classList.add('leaving');
      setTimeout(function () { location.href = href; }, 230);
    });
    w.addEventListener('pageshow', function (e) {
      if (e.persisted) d.body.classList.remove('leaving');
    });
  }
})();
