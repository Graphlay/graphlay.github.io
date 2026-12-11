(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var yr = $('#yr'); if (yr) yr.textContent = new Date().getFullYear();

  /* ---------- Sound effects (synthesised with Web Audio, no files) ---------- */
  var ctx = null, soundOn = true;
  try { soundOn = localStorage.getItem('glSound') !== 'off'; } catch (e) {}
  var sndBtn = $('#snd');
  function setBtn() { if (sndBtn) sndBtn.setAttribute('aria-pressed', soundOn ? 'true' : 'false'); }
  setBtn();
  function ac() {
    if (!ctx) { var C = window.AudioContext || window.webkitAudioContext; if (!C) return null; ctx = new C(); }
    if (ctx.state === 'suspended') ctx.resume();
    return ctx;
  }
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
    var g = a.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol || 0.12, t + dur * 0.4); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    s.connect(f).connect(g).connect(a.destination); s.start(t); s.stop(t + dur);
  }
  var SFX = {
    hover: function () { tone(1800, 2400, 0.05, 'sine', 0.025); },
    click: function () { tone(520, 980, 0.09, 'triangle', 0.09); },
    open: function () { noise(0.35, 400, 3200, 0.10); tone(330, 660, 0.25, 'sine', 0.04); },
    close: function () { noise(0.25, 2600, 300, 0.08); },
    tick: function () { tone(1250, 0, 0.03, 'square', 0.03); },
    pop: function () { tone(300, 900, 0.12, 'sine', 0.08); },
    success: function () { tone(660, 0, 0.12, 'sine', 0.07); setTimeout(function () { tone(990, 0, 0.18, 'sine', 0.07); }, 90); }
  };
  var lastHover = 0;
  function play(name) {
    if (!soundOn) return;
    if (name === 'hover') { var n = Date.now(); if (n - lastHover < 70) return; lastHover = n; }
    try { SFX[name](); } catch (e) {}
  }
  if (sndBtn) sndBtn.addEventListener('click', function () {
    soundOn = !soundOn; setBtn();
    try { localStorage.setItem('glSound', soundOn ? 'on' : 'off'); } catch (e) {}
    if (soundOn) { ac(); play('success'); }
  });
  var fine = window.matchMedia('(hover: hover)').matches;
  if (fine) document.addEventListener('mouseover', function (e) {
    var t = e.target.closest && e.target.closest('a,button,.zoom,label');
    if (t && !t.contains(e.relatedTarget)) play('hover');
  });
  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('a,button,label');
    if (t && !t.classList.contains('zoom') && t.id !== 'snd' && !t.closest('.lb') && !t.classList.contains('play')) play('click');
  });

  /* ---------- Scroll progress + active nav ---------- */
  var bar = $('#progress'), navl = $$('.nav .l');
  var ids = ['top', 'work', 'reels', 'archive', 'learn', 'about', 'contact'].map(function (i) { return document.getElementById(i); });
  function onScroll() {
    var h = document.documentElement;
    if (bar) bar.style.width = (h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight) * 100) + '%';
    var cur = 'top';
    ids.forEach(function (s) { if (s && s.getBoundingClientRect().top < innerHeight * 0.4) cur = s.id; });
    navl.forEach(function (a) { a.classList.toggle('on', a.getAttribute('href') === '#' + cur); });
  }
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* ---------- Reveal + count-up ---------- */
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.classList.add('in'); io.unobserve(e.target);
      $$('[data-count]', e.target).forEach(countUp);
    });
  }, { threshold: 0.12 });
  $$('.reveal').forEach(function (el) { io.observe(el); });
  function countUp(el) {
    var end = +el.getAttribute('data-count'); if (reduce) { el.textContent = end; return; }
    var t0 = null;
    function step(t) { if (!t0) t0 = t; var k = Math.min(1, (t - t0) / 1300); el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(step); }
    requestAnimationFrame(step);
  }

  /* ---------- Multiplayer cursors (like a live design file) ---------- */
  var CUR = [['Govind', '#2A2685'], ['Client', '#E0457B'], ['Veo', '#0EA5E9'], ['ElevenLabs', '#16A34A'], ['Canva', '#7C3AED'], ['Caption', '#F59E0B']];
  function arrow(c) { return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 2l7.5 19 2.6-7.6L21 11z" fill="' + c + '" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>'; }
  function spawn(host, list) {
    if (!host) return [];
    return list.map(function (d) {
      var el = document.createElement('div'); el.className = 'cursor'; el.setAttribute('aria-hidden', 'true');
      el.innerHTML = arrow(d[1]) + '<span>' + d[0] + '</span>';
      el.querySelector('span').style.background = d[1];
      host.appendChild(el);
      return { el: el, host: host, x: Math.random(), y: Math.random(), tx: Math.random(), ty: Math.random() };
    });
  }
  if (!reduce) {
    var small = innerWidth < 700;
    var all = [].concat(
      spawn($('#top'), small ? CUR.slice(0, 3) : CUR),
      spawn($('#process'), [CUR[0], CUR[3]]),
      spawn($('#contact'), [CUR[1], CUR[5]])
    );
    (function tick() {
      all.forEach(function (c) {
        if ((Math.abs(c.tx - c.x) < 0.01 && Math.abs(c.ty - c.y) < 0.01) || Math.random() < 0.004) { c.tx = 0.05 + Math.random() * 0.82; c.ty = 0.1 + Math.random() * 0.75; }
        c.x += (c.tx - c.x) * 0.012; c.y += (c.ty - c.y) * 0.012;
        c.el.style.transform = 'translate(' + (c.x * c.host.clientWidth) + 'px,' + (c.y * c.host.clientHeight) + 'px)';
      });
      requestAnimationFrame(tick);
    })();
  }

  /* ---------- Lightbox ---------- */
  var lb = $('#lb'), lbImg = $('#lbImg'), lbCap = $('#lbCap'), group = [], gi = 0;
  function show(i) {
    gi = (i + group.length) % group.length; var b = group[gi];
    lbImg.src = b.getAttribute('data-full'); lbImg.alt = b.getAttribute('data-cap'); lbCap.textContent = b.getAttribute('data-cap');
  }
  document.addEventListener('click', function (e) {
    var z = e.target.closest && e.target.closest('.zoom'); if (!z) return;
    var g = z.getAttribute('data-group');
    group = $$('.zoom[data-group="' + g + '"]').filter(function (b) { return !b.closest('.m-item.hide'); });
    show(group.indexOf(z)); lb.hidden = false; document.body.style.overflow = 'hidden'; play('open');
    $('.lb-x').focus();
  });
  function closeLb() { lb.hidden = true; document.body.style.overflow = ''; play('close'); }
  $('.lb-x').addEventListener('click', closeLb);
  $('.lb-prev').addEventListener('click', function () { show(gi - 1); play('tick'); });
  $('.lb-next').addEventListener('click', function () { show(gi + 1); play('tick'); });
  lb.addEventListener('click', function (e) { if (e.target === lb) closeLb(); });
  document.addEventListener('keydown', function (e) {
    if (lb.hidden) return;
    if (e.key === 'Escape') closeLb();
    if (e.key === 'ArrowRight') { show(gi + 1); play('tick'); }
    if (e.key === 'ArrowLeft') { show(gi - 1); play('tick'); }
  });
  var sx = 0;
  lb.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener('touchend', function (e) { var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) { show(gi + (dx < 0 ? 1 : -1)); play('tick'); } });

  /* ---------- Reels: muted preview in view, tap for sound ---------- */
  var reels = $$('.reel');
  function stopOthers(keep) { reels.forEach(function (r) { if (r !== keep) { var v = $('video', r); v.pause(); v.muted = true; r.classList.remove('playing'); } }); }
  reels.forEach(function (r) {
    var v = $('video', r), b = $('.play', r);
    b.addEventListener('click', function () {
      if (r.classList.contains('playing') && !v.muted) { v.pause(); r.classList.remove('playing'); play('close'); return; }
      stopOthers(r); v.muted = false; v.preload = 'auto'; v.play().catch(function () {}); r.classList.add('playing'); play('pop');
    });
  });
  if (!reduce && 'IntersectionObserver' in window) {
    var rio = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var r = e.target, v = $('video', r);
        if (e.isIntersecting && e.intersectionRatio > 0.7) { if (v.muted) { v.preload = 'auto'; v.play().catch(function () {}); } }
        else { v.pause(); if (!v.muted) { v.muted = true; r.classList.remove('playing'); } }
      });
    }, { threshold: [0, 0.7] });
    reels.forEach(function (r) { rio.observe(r); });
  }

  /* ---------- Archive filter ---------- */
  var chips = $$('.chip');
  chips.forEach(function (c) {
    c.addEventListener('click', function () {
      chips.forEach(function (x) { x.classList.toggle('on', x === c); });
      var f = c.getAttribute('data-f');
      $$('.m-item').forEach(function (m) { m.classList.toggle('hide', f !== 'all' && m.getAttribute('data-cat') !== f); });
    });
  });

  /* ---------- Learn: tabs, checklist, copy ---------- */
  var tabs = $$('.tabs button');
  tabs.forEach(function (b) {
    b.addEventListener('click', function () {
      tabs.forEach(function (x) { x.classList.toggle('on', x === b); });
      $$('.panel').forEach(function (p) { p.classList.toggle('on', p.id === b.getAttribute('data-p')); });
    });
  });
  var boxes = $$('#checklist input');
  try { var saved = JSON.parse(localStorage.getItem('glScore') || '[]'); boxes.forEach(function (b, i) { b.checked = !!saved[i]; }); } catch (e) {}
  function score(sound) {
    var n = boxes.filter(function (b) { return b.checked; }).length;
    $('#scoreN').textContent = n + '/10'; $('#scoreBar').style.width = (n * 10) + '%';
    $('#scoreMsg').textContent = n < 4 ? 'Big room to grow. Start with the name field and bio.' : n < 7 ? 'Good base. Fix highlights and pinned posts next.' : n < 10 ? 'Strong profile. Now post consistently.' : 'Excellent. Your profile is ready for ads.';
    if (sound) play(n === 10 ? 'success' : 'tick');
    try { localStorage.setItem('glScore', JSON.stringify(boxes.map(function (b) { return b.checked; }))); } catch (e) {}
  }
  boxes.forEach(function (b) { b.addEventListener('change', function () { score(true); }); }); score(false);
  $$('.prompt button').forEach(function (b) {
    b.addEventListener('click', function () {
      var t = $('pre', b.parentNode).innerText;
      (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () {
        b.textContent = 'Copied ✓'; play('success'); setTimeout(function () { b.textContent = 'Copy'; }, 1500);
      }).catch(function () { b.textContent = 'Select & copy'; });
    });
  });

  /* ---------- Quote form -> WhatsApp ---------- */
  var q = $('#quote');
  if (q) q.addEventListener('submit', function (e) {
    e.preventDefault();
    var g = function (id) { return $('#' + id).value.trim(); };
    var msg = "Hi Govind, I'm " + g('qn') + ' (' + g('qb') + '). I need: ' + g('qs') + '. ' + g('qm');
    play('success');
    window.open('https://wa.me/916378884929?text=' + encodeURIComponent(msg), '_blank', 'noopener');
  });
})();
