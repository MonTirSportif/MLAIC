/* Interface du site MLAIC (en) — fichier écrit par outils/traduire.py : ne pas le modifier à la main. */
(function () {
  var D = {};
  function un(s) {
    if (D.hasOwnProperty(s)) return D[s];
    var m = /^(\s*)([\s\S]*?)(\s*)$/.exec(s);
    return D.hasOwnProperty(m[2]) ? m[1] + D[m[2]] + m[3] : s;
  }
  window.MTS_UTR = function (s) {
    s = String(s);
    if (s.indexOf('<') < 0) return un(s);
    return s.replace(/(^|>)([^<]+)/g, function (_, a, b) { return a + un(b); }).replace(/aria-label="([^"]*)"/g, function (_, a) { return 'aria-label="' + un(a) + '"'; });
  };
  window.MTS_END = window.MTS_UTR;
  window.MTS_TT = {"index.html": "Home", "plan-du-site.html": "Site map", "a-propos.html": "About", "epreuves.html": "The events", "comptage-des-points.html": "Scoring", "outils.html": "The tools", "minuterie.html": "The timer", "carnet-de-match.html": "The match log", "commandements.html": "The range commands", "videotheque.html": "The video library", "securite.html": "Safety", "armes.html": "The firearms", "chargement.html": "Loading", "epreuve-cominazzo.html": "Cominazzo", "epreuve-kuchenreuter.html": "Kuchenreuter", "epreuve-colt.html": "Colt", "epreuve-mariette.html": "Mariette", "epreuve-tanzutsu.html": "Tanzutsu", "epreuve-miquelet.html": "Miquelet", "epreuve-tanegashima.html": "Tanegashima", "epreuve-hizadai.html": "Hizadai", "epreuve-vetterli.html": "Vetterli", "epreuve-pennsylvania.html": "Pennsylvania", "epreuve-lamarmora.html": "Lamarmora", "epreuve-donald-malson.html": "Donald Malson", "epreuve-maximilien.html": "Maximilien", "epreuve-minie.html": "Minié", "epreuve-whitworth.html": "Whitworth", "epreuve-walkyrie.html": "Walkyrie", "epreuve-manton.html": "Manton", "epreuve-lorenzoni.html": "Lorenzoni"};
})();
