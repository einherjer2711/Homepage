// Podcast-Seiten: eigener Player, Kapitel anspringen, Feed-Adresse kopieren.
// Kein Tracking, keine fremden Server, nichts wird gespeichert.
// Ohne JavaScript bleibt einfach der normale Player des Browsers sichtbar.

// ---------- Feed-Adresse kopieren ----------
document.querySelectorAll('[data-kopieren]').forEach(function (knopf) {
  knopf.addEventListener('click', function () {
    var feld = document.getElementById(knopf.dataset.kopieren);
    var fertig = function () {
      var alt = knopf.textContent;
      knopf.textContent = '✓ Kopiert';
      setTimeout(function () { knopf.textContent = alt; }, 2000);
    };
    var markieren = function () {
      var bereich = document.createRange();
      bereich.selectNodeContents(feld);
      var auswahl = window.getSelection();
      auswahl.removeAllRanges();
      auswahl.addRange(bereich);
    };
    if (navigator.clipboard) {
      navigator.clipboard.writeText(feld.textContent.trim()).then(fertig, markieren);
    } else {
      markieren();
    }
  });
});

// ---------- Player ----------
(function () {
  var huelle = document.querySelector('.spieler');
  var audio = document.getElementById('spieler');
  if (!huelle || !audio) return;

  var dauer = Number(huelle.dataset.dauer) || 0;
  var kapitel = [];
  try { kapitel = JSON.parse(huelle.dataset.kapitel || '[]'); } catch (e) { kapitel = []; }
  var eintraege = document.querySelectorAll('.kapitel li[data-sek]');

  var ICON_PLAY = '<svg class="ic-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13a1 1 0 0 0 1.5.86l10.6-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5z"/></svg>';
  var ICON_PAUSE = '<svg class="ic-pause" viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="5" width="4.2" height="14" rx="1.2"/><rect x="13.8" y="5" width="4.2" height="14" rx="1.2"/></svg>';

  var sp = document.createElement('div');
  sp.className = 'sp';
  sp.innerHTML =
    '<div class="sp-oben">' +
      '<button type="button" class="sp-play" aria-label="Abspielen">' + ICON_PLAY + ICON_PAUSE + '</button>' +
      '<div class="sp-mitte">' +
        '<div class="sp-kap" aria-live="polite"></div>' +
        '<input class="sp-balken" type="range" min="0" step="1" value="0" aria-label="Stelle in der Folge">' +
        '<div class="sp-zeiten"><span class="sp-jetzt">0:00</span><span class="sp-rest"></span></div>' +
      '</div>' +
    '</div>' +
    '<div class="sp-unten">' +
      '<button type="button" class="sp-zurueck" aria-label="15 Sekunden zurück">−15 s</button>' +
      '<button type="button" class="sp-tempo" aria-label="Geschwindigkeit">1×</button>' +
      '<button type="button" class="sp-vor" aria-label="30 Sekunden vor">+30 s</button>' +
    '</div>';
  huelle.appendChild(sp);
  huelle.classList.add('bereit');

  var play = sp.querySelector('.sp-play');
  var balken = sp.querySelector('.sp-balken');
  var jetztEl = sp.querySelector('.sp-jetzt');
  var restEl = sp.querySelector('.sp-rest');
  var kapEl = sp.querySelector('.sp-kap');
  var tempoKnopf = sp.querySelector('.sp-tempo');
  var tempi = [1, 1.25, 1.5, 0.75];
  var tempoNr = 0;
  var ziehtGerade = false;

  function zeit(s) {
    s = Math.max(0, Math.floor(s));
    var h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), sek = s % 60;
    return (h ? h + ':' + String(m).padStart(2, '0') : m) + ':' + String(sek).padStart(2, '0');
  }
  function gesamt() { return (isFinite(audio.duration) && audio.duration > 0) ? audio.duration : dauer; }

  function kapitelBei(t) {
    var nr = -1;
    for (var i = 0; i < kapitel.length; i++) { if (t >= kapitel[i][0]) nr = i; }
    return nr;
  }

  var letztesKapitel = null;
  var gestartet = false;
  function zeichnen(t) {
    var g = gesamt();
    balken.max = Math.round(g);
    if (!ziehtGerade) balken.value = Math.round(t);
    balken.style.setProperty('--p', (g ? (t / g) * 100 : 0) + '%');
    jetztEl.textContent = zeit(t);
    restEl.textContent = '−' + zeit(g - t);
    var nr = kapitelBei(t);
    if (nr !== letztesKapitel) {
      letztesKapitel = nr;
      kapEl.textContent = nr >= 0 ? kapitel[nr][1] : '';
    }
    eintraege.forEach(function (li, i) { li.classList.toggle('aktiv', gestartet && i === nr); });
  }

  // Erst laden, wenn wirklich gespielt wird (vorher holt die Seite nichts von audio.pastfive.app)
  function springe(t, abspielen) {
    gestartet = true;
    var los = function () {
      audio.currentTime = Math.min(Math.max(0, t), gesamt());
      if (abspielen) audio.play();
      zeichnen(audio.currentTime);
    };
    if (audio.readyState >= 1) { los(); }
    else {
      audio.preload = 'metadata';
      audio.addEventListener('loadedmetadata', los, { once: true });
      audio.load();
      zeichnen(t);
    }
  }

  function zustand() {
    var laeuft = !audio.paused && !audio.ended;
    sp.classList.toggle('spielt', laeuft);
    play.setAttribute('aria-label', laeuft ? 'Pause' : 'Abspielen');
  }

  play.addEventListener('click', function () {
    gestartet = true;
    if (audio.paused) { audio.play(); } else { audio.pause(); }
  });
  ['play', 'pause', 'ended'].forEach(function (n) { audio.addEventListener(n, zustand); });
  audio.addEventListener('timeupdate', function () { zeichnen(audio.currentTime); });
  audio.addEventListener('loadedmetadata', function () {
    audio.playbackRate = tempi[tempoNr];
    zeichnen(audio.currentTime);
  });

  balken.addEventListener('input', function () {
    ziehtGerade = true;
    var t = Number(balken.value);
    balken.style.setProperty('--p', (t / gesamt()) * 100 + '%');
    jetztEl.textContent = zeit(t);
  });
  balken.addEventListener('change', function () {
    ziehtGerade = false;
    springe(Number(balken.value), !audio.paused);
  });

  sp.querySelector('.sp-zurueck').addEventListener('click', function () { springe(audio.currentTime - 15, !audio.paused); });
  sp.querySelector('.sp-vor').addEventListener('click', function () { springe(audio.currentTime + 30, !audio.paused); });
  tempoKnopf.addEventListener('click', function () {
    tempoNr = (tempoNr + 1) % tempi.length;
    audio.playbackRate = tempi[tempoNr];
    tempoKnopf.textContent = String(tempi[tempoNr]).replace('.', ',') + '×';
  });

  document.querySelectorAll('.kapitel .zeit').forEach(function (knopf) {
    knopf.addEventListener('click', function () {
      springe(Number(knopf.dataset.sek), true);
      sp.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
  });

  // Sperrbildschirm und Kopfhörer-Tasten am Handy
  if ('mediaSession' in navigator && window.MediaMetadata) {
    var bild = new URL(huelle.dataset.bild, location.href).href;
    navigator.mediaSession.metadata = new MediaMetadata({
      title: huelle.dataset.titel, artist: 'Kopf auf Umwegen', album: 'pastfive',
      artwork: [{ src: bild, sizes: '600x600', type: 'image/webp' }]
    });
    var aktion = function (name, fn) { try { navigator.mediaSession.setActionHandler(name, fn); } catch (e) {} };
    aktion('play', function () { audio.play(); });
    aktion('pause', function () { audio.pause(); });
    aktion('seekbackward', function () { springe(audio.currentTime - 15, !audio.paused); });
    aktion('seekforward', function () { springe(audio.currentTime + 30, !audio.paused); });
    aktion('seekto', function (d) { springe(d.seekTime, !audio.paused); });
  }

  zeichnen(0);
})();
