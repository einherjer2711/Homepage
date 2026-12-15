// Podcast-Seiten: Feed-Adresse kopieren und Kapitel anspringen. Kein Tracking, keine fremden Server.
document.querySelectorAll('[data-kopieren]').forEach(function (knopf) {
  knopf.addEventListener('click', function () {
    var text = document.getElementById(knopf.dataset.kopieren).textContent.trim();
    var fertig = function () {
      var alt = knopf.textContent;
      knopf.textContent = '✓ Kopiert';
      setTimeout(function () { knopf.textContent = alt; }, 2000);
    };
    if (navigator.clipboard) {
      navigator.clipboard.writeText(text).then(fertig, function () { markieren(knopf); });
    } else {
      markieren(knopf);
    }
  });
});

// Falls Kopieren nicht erlaubt ist: Adresse markieren, damit man sie selbst kopieren kann
function markieren(knopf) {
  var feld = document.getElementById(knopf.dataset.kopieren);
  var bereich = document.createRange();
  bereich.selectNodeContents(feld);
  var auswahl = window.getSelection();
  auswahl.removeAllRanges();
  auswahl.addRange(bereich);
}

var spieler = document.getElementById('spieler');
document.querySelectorAll('.kapitel .zeit').forEach(function (knopf) {
  knopf.addEventListener('click', function () {
    if (!spieler) return;
    var ziel = Number(knopf.dataset.sek);
    var los = function () { spieler.currentTime = ziel; spieler.play(); };
    if (spieler.readyState >= 1) { los(); }
    else { spieler.preload = 'metadata'; spieler.addEventListener('loadedmetadata', los, { once: true }); spieler.load(); }
  });
});
