(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var on = function (el, ev, fn, o) { if (el) el.addEventListener(ev, fn, o); };
  var D = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var small = innerWidth < 760;
  var yr = $('#yr'); if (yr) yr.textContent = new Date().getFullYear();

  /* ================= Sound effects (Web Audio, no files) ================= */
  var ctx = null, soundOn = true;
  try { soundOn = localStorage.getItem('glSound') !== 'off'; } catch (e) {}
  var sndBtn = $('#snd');
  function setBtn() { if (sndBtn) sndBtn.setAttribute('aria-pressed', soundOn ? 'true' : 'false'); }
  setBtn();
  function ac(create) {
    if (!ctx && create) { var C = window.AudioContext || window.webkitAudioContext; if (C) ctx = new C(); }
    if (ctx && ctx.state === 'suspended' && create) ctx.resume();
    return ctx && ctx.state === 'running' ? ctx : null;
  }
  ['pointerdown', 'keydown', 'touchstart'].forEach(function (ev) { addEventListener(ev, function () { ac(true); }, { once: true, passive: true }); });
  function tone(f1, f2, dur, type, vol) {
    var a = ac(); if (!a) return;
    var t = a.currentTime, o = a.createOscillator(), g = a.createGain();
    o.type = type || 'sine'; o.frequency.setValueAtTime(f1, t);
    if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + dur);
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol || 0.08, t + 0.008);
    g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    o.connect(g).connect(a.destination); o.start(t); o.stop(t + dur + 0.02);
  }
  function noise(dur, from, to, vol) {
    var a = ac(); if (!a) return;
    var t = a.currentTime, n = Math.floor(a.sampleRate * dur), b = a.createBuffer(1, n, a.sampleRate), d = b.getChannelData(0);
    for (var i = 0; i < n; i++) d[i] = Math.random() * 2 - 1;
    var s = a.createBufferSource(); s.buffer = b;
    var f = a.createBiquadFilter(); f.type = 'bandpass'; f.Q.value = 1.2;
    f.frequency.setValueAtTime(from, t); f.frequency.exponentialRampToValueAtTime(to, t + dur);
    var g = a.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol || 0.1, t + dur * 0.4); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    s.connect(f).connect(g).connect(a.destination); s.start(t); s.stop(t + dur);
  }
  var SFX = {
    hover: function () { tone(1800, 2400, 0.05, 'sine', 0.02); },
    click: function () { tone(520, 980, 0.09, 'triangle', 0.08); },
    open: function () { noise(0.35, 400, 3200, 0.09); tone(330, 660, 0.25, 'sine', 0.035); },
    close: function () { noise(0.25, 2600, 300, 0.07); },
    tick: function () { tone(1250, 0, 0.03, 'square', 0.025); },
    drop: function () { tone(900 + Math.random() * 500, 0, 0.035, 'sine', 0.018); },
    pop: function () { tone(300, 900, 0.12, 'sine', 0.07); },
    success: function () { tone(660, 0, 0.12, 'sine', 0.06); setTimeout(function () { tone(990, 0, 0.18, 'sine', 0.06); }, 90); }
  };
  var last = {};
  function play(name) {
    if (!soundOn) return;
    var n = Date.now(); if (last[name] && n - last[name] < (name === 'drop' ? 60 : 70)) return; last[name] = n;
    try { SFX[name](); } catch (e) {}
  }
  on(sndBtn, 'click', function () {
    soundOn = !soundOn; setBtn();
    try { localStorage.setItem('glSound', soundOn ? 'on' : 'off'); } catch (e) {}
    if (soundOn) { ac(true); setTimeout(function () { play('success'); }, 30); }
  });
  if (matchMedia('(hover: hover)').matches) document.addEventListener('mouseover', function (e) {
    var t = e.target.closest && e.target.closest('a,button,.zoom,label');
    if (t && !t.contains(e.relatedTarget)) play('hover');
  });
  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('a,button,label');
    if (t && !t.classList.contains('zoom') && t.id !== 'snd' && !t.closest('.lb') && !t.classList.contains('play')) play('click');
  });

  /* ================= Scroll progress + active nav ================= */
  var bar = $('#progress'), navl = $$('.nav .l');
  var secIds = ['top', 'work', 'reels', 'learn', 'contact'].map(function (i) { return document.getElementById(i); }).filter(Boolean);
  function onScroll() {
    var h = D;
    if (bar) bar.style.width = (h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight) * 100) + '%';
    if (!secIds.length) return;
    var cur = '';
    secIds.forEach(function (s) { if (s.getBoundingClientRect().top < innerHeight * 0.4) cur = s.id; });
    navl.forEach(function (a) { var href = a.getAttribute('href') || ''; a.classList.toggle('on', cur && href.slice(-cur.length - 1) === '#' + cur); });
  }
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* ================= Count-up ================= */
  var cio = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return; cio.unobserve(e.target);
      var el = e.target, end = +el.getAttribute('data-count');
      if (reduce) { el.textContent = end; return; }
      var t0 = null;
      setTimeout(function () {
        requestAnimationFrame(function step(t) { if (!t0) t0 = t; var k = Math.min(1, (t - t0) / 1300); el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(step); });
      }, 500);
    });
  }, { threshold: 0.4 });
  $$('[data-count]').forEach(function (el) { cio.observe(el); });

  /* ================= Rotating role words ================= */
  $$('[data-words]').forEach(function (el) {
    var words = el.getAttribute('data-words').split('|'), wi = 0, ci = words[0].length, del = false;
    if (reduce) return;
    (function loop() {
      var w = words[wi];
      if (!del) { ci++; if (ci > w.length) { del = true; return setTimeout(loop, 1600); } }
      else { ci--; if (ci === 0) { del = false; wi = (wi + 1) % words.length; } }
      el.textContent = words[wi].slice(0, ci);
      setTimeout(loop, del ? 35 : 70);
    })();
  });

  /* ================= THE BUILDER: cursors draw frames, then content appears ================= */
  var LIST = '.hero .big,.hero .me,.hello,.name,.role,.hero .intro,.btns,.side,.trust,' +
    '.kicker,.head h2,.head p,.stats,.honest,.case-head,.case-hero,.case-info,.case-more .shot,.lab-card,.sub-h,' +
    '.reel,.stills .shot,.svc>a,.steps li,.track h2,.track .count,.track .mut,.chips,.m-item,.tabs,#p1,' +
    '.about h2,.about p,.facts,.tools-h,.tools,.sticky,.about-photo,.areas a,.faq details,' +
    '.contact h2,.links a,#quote,.contact-photo,' +
    '.crumbs,.ph h1,.ph-lead,.ph-chips,.ph-btns,.ph-visual,.card,.why li,.prose p,.rel a,.cta-band h2,.cta-band p,.cta-band .btns,.portrait,.timeline li';
  var targets = $$(LIST).filter(function (el) { return !el.closest('.searches,.foot,.nav,.lb,#intro'); });
  window.__glBuilt = true;

  function showAll() { targets.forEach(function (el) { el.classList.add('b-in'); }); }
  if (reduce || !('IntersectionObserver' in window)) { showAll(); D.classList.remove('intro'); return afterBuild(); }

  var NAMES = [['Govind', '#2A2685'], ['Client', '#E0457B'], ['Designer', '#7C3AED'], ['Editor', '#0EA5E9'], ['Layout', '#16A34A'],
    ['Canva', '#06B6D4'], ['Copy', '#F59E0B'], ['Motion', '#EF4444'], ['SEO', '#0F766E'], ['Reels', '#DB2777'], ['Brand', '#4F46E5'], ['Review', '#65A30D']];
  var NC = small ? 6 : 12;
  var layer = document.createElement('div'); layer.className = 'cur-layer'; layer.setAttribute('aria-hidden', 'true'); document.body.appendChild(layer);
  var wires = document.createElement('div'); wires.className = 'wire-layer'; wires.setAttribute('aria-hidden', 'true'); document.body.appendChild(wires);
  function arrow(c) { return '<svg viewBox="0 0 24 24"><path d="M3 2l7.5 19 2.6-7.6L21 11z" fill="' + c + '" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>'; }
  var curs = NAMES.slice(0, NC).map(function (n, i) {
    var el = document.createElement('div'); el.className = 'cur';
    el.innerHTML = arrow(n[1]) + '<span>' + n[0] + '</span>'; el.querySelector('span').style.background = n[1];
    layer.appendChild(el);
    var a = i / NC * Math.PI * 2, x = innerWidth / 2 + Math.cos(a) * innerWidth * 0.7, y = innerHeight / 2 + Math.sin(a) * innerHeight * 0.7;
    return { el: el, x: x, y: y, tx: x, ty: y, busy: 0, used: 0, next: 0 };
  });
  function wanderTarget(c) {
    var m = 40;
    if (small) c.tx = Math.random() < 0.5 ? 6 + Math.random() * innerWidth * 0.12 : innerWidth * 0.72 + Math.random() * (innerWidth * 0.28 - 80);
    else c.tx = m + Math.random() * (innerWidth - 2 * m - 80);
    c.ty = 80 + Math.random() * (innerHeight - 160);
    c.next = performance.now() + 2200 + Math.random() * 3500;
  }
  curs.forEach(function (c, i) { setTimeout(function () { wanderTarget(c); }, 200 + i * 60); });
  (function tick(now) {
    curs.forEach(function (c) {
      if (!c.busy && now > c.next) wanderTarget(c);
      var k = c.busy ? 0.2 : 0.03;
      c.x += (c.tx - c.x) * k; c.y += (c.ty - c.y) * k;
      c.el.style.transform = 'translate3d(' + c.x.toFixed(1) + 'px,' + c.y.toFixed(1) + 'px,0)';
      if (c.idle !== !c.busy) { c.idle = !c.busy; c.el.classList.toggle('idle', c.idle); }
    });
    requestAnimationFrame(tick);
  })(0);

  function label(el) {
    var t = el.tagName;
    if (el.matches('img,.me,.shot,.case-hero,.about-photo,.contact-photo,.ph-visual,.portrait,.m-item')) return 'Image';
    if (el.matches('.reel')) return 'Video';
    if (/^H[1-3]$/.test(t) || el.matches('.name,.big,.case-head,.count')) return 'Heading';
    if (el.matches('.btns,.ph-btns,a.btn')) return 'Button';
    if (t === 'FORM') return 'Form';
    if (t === 'P' || el.matches('.hello,.role,.intro,.ph-lead')) return 'Text';
    if (el.matches('.chips,.ph-chips,.tools,.stats,.tabs')) return 'Auto layout';
    return 'Frame';
  }
  var queue = [], ready = !D.classList.contains('intro'), lastPick = 0;
  function pick() {
    var free = curs.filter(function (c) { return !c.busy; });
    var pool = free.length ? free : curs;
    pool.sort(function (a, b) { return a.used - b.used; });
    var c = pool[0]; c.used = ++lastPick; return c;
  }
  function build(el) {
    var r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2 || r.bottom < -50 || r.top > innerHeight + 50) { el.classList.add('b-in'); return; }
    var c = pick(); c.busy++;
    c.tx = Math.min(innerWidth - 90, r.left + 8); c.ty = Math.max(70, r.top + 6);
    setTimeout(function () {
      var q = el.getBoundingClientRect();
      var w = document.createElement('div'); w.className = 'wire';
      w.style.left = (q.left + scrollX) + 'px'; w.style.top = (q.top + scrollY) + 'px';
      w.style.width = q.width + 'px'; w.style.height = q.height + 'px';
      w.innerHTML = '<b>' + label(el) + ' <i>' + Math.round(q.width) + '×' + Math.round(q.height) + '</i></b><s></s><s></s><s></s><s></s>';
      w.style.setProperty('--c', c.el.querySelector('span').style.background);
      wires.appendChild(w);
      requestAnimationFrame(function () { w.classList.add('draw'); });
      c.tx = Math.min(innerWidth - 90, q.right - 4); c.ty = Math.min(innerHeight - 40, Math.max(70, q.bottom - 4));
      play('drop');
      setTimeout(function () { el.classList.add('b-in'); }, 260);
      setTimeout(function () { c.busy = Math.max(0, c.busy - 1); c.next = performance.now() + 600 + Math.random() * 1200; }, 520);
      setTimeout(function () { w.classList.add('out'); setTimeout(function () { w.remove(); }, 450); }, 950);
    }, 330);
  }
  (function pump() {
    if (ready && queue.length) {
      queue.sort(function (a, b) { return a.compareDocumentPosition(b) & 4 ? -1 : 1; });
      build(queue.shift());
    }
    setTimeout(pump, queue.length > 10 ? 40 : queue.length > 4 ? 75 : 110);
  })();
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); queue.push(e.target); } });
  }, { rootMargin: '0px 0px -6% 0px', threshold: 0.05 });
  targets.forEach(function (el) { io.observe(el); });
  // never leave content hidden when someone jumps far down quickly
  addEventListener('scroll', function () {
    if (queue.length > 24) queue.splice(0, queue.length - 12).forEach(function (el) { el.classList.add('b-in'); });
  }, { passive: true });

  /* ---- intro loader (first visit to the homepage) ---- */
  var intro = $('#intro');
  if (D.classList.contains('intro') && intro) {
    var num = $('#introN', intro), fill = $('#introBar', intro), t0 = performance.now();
    (function step(t) {
      var k = Math.min(1, (t - t0) / 1100), v = Math.round(100 * (1 - Math.pow(1 - k, 2)));
      if (num) num.textContent = v; if (fill) fill.style.width = v + '%';
      if (k < 1) return requestAnimationFrame(step);
      intro.classList.add('done'); play('open');
      setTimeout(function () { D.classList.remove('intro'); ready = true; }, 420);
    })(t0);
  } else { D.classList.remove('intro'); ready = true; }

  afterBuild();

  function afterBuild() {
    /* ================= Lightbox ================= */
    var lb = $('#lb'), lbImg = $('#lbImg'), lbCap = $('#lbCap'), group = [], gi = 0;
    function show(i) {
      gi = (i + group.length) % group.length; var b = group[gi];
      lbImg.src = b.getAttribute('data-full'); lbImg.alt = b.getAttribute('data-cap'); lbCap.textContent = b.getAttribute('data-cap');
    }
    if (lb) {
      document.addEventListener('click', function (e) {
        var z = e.target.closest && e.target.closest('.zoom'); if (!z) return;
        var g = z.getAttribute('data-group');
        group = $$('.zoom[data-group="' + g + '"]').filter(function (b) { return !b.closest('.m-item.hide'); });
        show(group.indexOf(z)); lb.hidden = false; document.body.style.overflow = 'hidden'; play('open'); $('.lb-x').focus();
      });
      var closeLb = function () { lb.hidden = true; document.body.style.overflow = ''; play('close'); };
      on($('.lb-x'), 'click', closeLb);
      on($('.lb-prev'), 'click', function () { show(gi - 1); play('tick'); });
      on($('.lb-next'), 'click', function () { show(gi + 1); play('tick'); });
      on(lb, 'click', function (e) { if (e.target === lb) closeLb(); });
      document.addEventListener('keydown', function (e) {
        if (lb.hidden) return;
        if (e.key === 'Escape') closeLb();
        if (e.key === 'ArrowRight') { show(gi + 1); play('tick'); }
        if (e.key === 'ArrowLeft') { show(gi - 1); play('tick'); }
      });
      var sx = 0;
      on(lb, 'touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
      on(lb, 'touchend', function (e) { var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) { show(gi + (dx < 0 ? 1 : -1)); play('tick'); } });
    }

    /* ================= Reels ================= */
    var reels = $$('.reel');
    function stopOthers(keep) { reels.forEach(function (r) { if (r !== keep) { var v = $('video', r); v.pause(); v.muted = true; r.classList.remove('playing'); } }); }
    reels.forEach(function (r) {
      var v = $('video', r), b = $('.play', r);
      on(b, 'click', function () {
        if (r.classList.contains('playing') && !v.muted) { v.pause(); r.classList.remove('playing'); play('close'); return; }
        stopOthers(r); v.muted = false; v.preload = 'auto'; v.play().catch(function () {}); r.classList.add('playing'); play('pop');
      });
    });
    if (!reduce) {
      var rio = new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          var r = e.target, v = $('video', r);
          if (e.isIntersecting && e.intersectionRatio > 0.7) { if (v.muted) { v.preload = 'auto'; v.play().catch(function () {}); } }
          else { v.pause(); if (!v.muted) { v.muted = true; r.classList.remove('playing'); } }
        });
      }, { threshold: [0, 0.7] });
      reels.forEach(function (r) { rio.observe(r); });
    }

    /* ================= Archive filter ================= */
    var chips = $$('.chip');
    chips.forEach(function (c) {
      on(c, 'click', function () {
        chips.forEach(function (x) { x.classList.toggle('on', x === c); });
        var f = c.getAttribute('data-f');
        $$('.m-item').forEach(function (m) { m.classList.add('b-in'); m.classList.toggle('hide', f !== 'all' && m.getAttribute('data-cat') !== f); });
      });
    });

    /* ================= Learn: tabs, checklist, copy ================= */
    var tabs = $$('.tabs button');
    tabs.forEach(function (b) {
      on(b, 'click', function () {
        tabs.forEach(function (x) { x.classList.toggle('on', x === b); });
        $$('.panel').forEach(function (p) { p.classList.add('b-in'); p.classList.toggle('on', p.id === b.getAttribute('data-p')); });
      });
    });
    var boxes = $$('#checklist input');
    if (boxes.length) {
      try { var saved = JSON.parse(localStorage.getItem('glScore') || '[]'); boxes.forEach(function (b, i) { b.checked = !!saved[i]; }); } catch (e) {}
      var score = function (sound) {
        var n = boxes.filter(function (b) { return b.checked; }).length;
        $('#scoreN').textContent = n + '/10'; $('#scoreBar').style.width = (n * 10) + '%';
        $('#scoreMsg').textContent = n < 4 ? 'Big room to grow. Start with the name field and bio.' : n < 7 ? 'Good base. Fix highlights and pinned posts next.' : n < 10 ? 'Strong profile. Now post consistently.' : 'Excellent. Your profile is ready for ads.';
        if (sound) play(n === 10 ? 'success' : 'tick');
        try { localStorage.setItem('glScore', JSON.stringify(boxes.map(function (b) { return b.checked; }))); } catch (e) {}
      };
      boxes.forEach(function (b) { on(b, 'change', function () { score(true); }); }); score(false);
    }
    $$('.prompt button').forEach(function (b) {
      on(b, 'click', function () {
        var t = $('pre', b.parentNode).innerText;
        (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () {
          b.textContent = 'Copied ✓'; play('success'); setTimeout(function () { b.textContent = 'Copy'; }, 1500);
        }).catch(function () { b.textContent = 'Select & copy'; });
      });
    });

    /* ================= Quote form -> WhatsApp ================= */
    on($('#quote'), 'submit', function (e) {
      e.preventDefault();
      var g = function (id) { var x = $('#' + id); return x ? x.value.trim() : ''; };
      var msg = "Hi Govind, I'm " + g('qn') + ' (' + g('qb') + '). I need: ' + g('qs') + '. ' + g('qm');
      play('success');
      window.open('https://wa.me/916378884929?text=' + encodeURIComponent(msg), '_blank', 'noopener');
    });
  }
})();
