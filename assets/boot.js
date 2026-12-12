(function () {
  var d = document.documentElement; d.classList.add('js');
  var p = location.pathname, home = p === '/' || p === '/index.html';
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (home && !reduce) {
    try { if (!sessionStorage.getItem('glIntro')) { d.classList.add('intro'); sessionStorage.setItem('glIntro', '1'); } }
    catch (e) { d.classList.add('intro'); }
  }
  // safety net: if the build script never runs, show everything
  setTimeout(function () { if (!window.__glBuilt) d.classList.add('b-fail'); }, 6000);
})();
