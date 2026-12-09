/* Applies a palette to a preview page: reads ?p=<id> and overrides the site's colour variables. */
(function () {
  var PALETTES = {
  "ocean": {
    "navy-900": "#07263b",
    "navy-800": "#0b3c5d",
    "navy-700": "#1b5a86",
    "navy-600": "#2a74a6",
    "navy-300": "#9ab9d0",
    "navy-200": "#c9dbe8",
    "navy-100": "#e1ebf3",
    "navy-50": "#f4f8fb",
    "gold-500": "#f2a65a",
    "gold-400": "#f6bd82",
    "gold-300": "#fadcb8",
    "gold-700": "#a65d12",
    "ink": "#0b3c5d",
    "text": "#2f3e4c",
    "text-2": "#566677",
    "muted": "#7d8b99",
    "line": "#e1ebf3",
    "line-2": "#cfdde9"
  },
  "teal": {
    "navy-900": "#082a2b",
    "navy-800": "#0f3d3e",
    "navy-700": "#1b5b5c",
    "navy-600": "#2a7a7b",
    "navy-300": "#94b8b8",
    "navy-200": "#c4dcdb",
    "navy-100": "#e0eeed",
    "navy-50": "#eef6f5",
    "gold-500": "#e76f51",
    "gold-400": "#ee917a",
    "gold-300": "#f5c1b3",
    "gold-700": "#b3432a",
    "ink": "#0f3d3e",
    "text": "#2c3f40",
    "text-2": "#566a6a",
    "muted": "#7c8e8e",
    "line": "#e0eeed",
    "line-2": "#cfe2e1"
  },
  "forest": {
    "navy-900": "#12261c",
    "navy-800": "#1f3a2e",
    "navy-700": "#2f5d46",
    "navy-600": "#417a5d",
    "navy-300": "#9fbbab",
    "navy-200": "#cbddd2",
    "navy-100": "#e3eee7",
    "navy-50": "#f1f5f0",
    "gold-500": "#b87333",
    "gold-400": "#cf955e",
    "gold-300": "#e5c4a1",
    "gold-700": "#8a5120",
    "ink": "#1f3a2e",
    "text": "#2f3d35",
    "text-2": "#5b6a61",
    "muted": "#809087",
    "line": "#e3eee7",
    "line-2": "#d2e1d8"
  }
};
  var id = new URLSearchParams(location.search).get('p');
  if (PALETTES[id]) {
    var css = ':root{' + Object.keys(PALETTES[id]).map(function (k) { return '--' + k + ':' + PALETTES[id][k]; }).join(';') + '}';
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  }
  /* ?show=about|contact|footer: hide what sits above that part so every panel shows exactly the same thing */
  var show = new URLSearchParams(location.search).get('show');
  var HIDE = {
    about: '#hero',
    contact: '#hero,#about,.collab-side',
    footer: '#main'
  };
  if (HIDE[show]) {
    var st2 = document.createElement('style');
    st2.textContent = HIDE[show] + '{display:none!important} body{padding-top:100px}' +
      /* the home menu is white for the dark hero; with the hero hidden, show it dark on a white bar */
      '#header{background:#fff!important}' +
      '#header .logo h1 a,#header .navbar>ul>li>a:not(.getstarted){color:var(--ink)!important}' +
      '#header .navbar>ul>li>a.active{color:var(--gold-700)!important}';
    document.head.appendChild(st2);
  }
  /* jump straight to a section instead of scrolling smoothly (cleaner in a small preview) */
  var nativeScrollTo = window.scrollTo.bind(window);
  window.scrollTo = function (a, b) {
    if (a && typeof a === 'object') { a = Object.assign({}, a, { behavior: 'auto' }); return nativeScrollTo(a); }
    return nativeScrollTo(a, b);
  };
  /* keep the preview in place: links and buttons do not navigate */
  document.addEventListener('click', function (e) { if (e.target.closest('a')) e.preventDefault(); }, true);
})();
