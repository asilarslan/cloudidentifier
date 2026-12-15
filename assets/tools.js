// Cloud type finder quiz + cloud base calculator.
(function () {
  var qz = document.querySelector('[data-quiz]');
  if (qz) {
    var QD = JSON.parse(qz.querySelector('.quiz-data').textContent), qo = qz.querySelector('[data-out]'), rs = qz.querySelector('[data-reset]');
    var qe = function (s) { var x = document.createElement('div'); x.textContent = s; return x.innerHTML; };
    qz.querySelector('[data-go]').addEventListener('click', function () {
      var tally = {}, order = [];
      qz.querySelectorAll('input[type=radio]:checked').forEach(function (r) {
        if (!(r.value in tally)) { tally[r.value] = 0; order.push(r.value); }
        tally[r.value]++;
      });
      if (!order.length) { var f = qz.querySelector('.chk-q'); if (f) f.scrollIntoView({ behavior: 'smooth', block: 'center' }); return; }
      var best = order.reduce(function (a, b) { return tally[b] > tally[a] ? b : a; });
      var r = QD.res[best];
      qo.hidden = false;
      qo.innerHTML = '<div class="qres">' + (r.img ? '<img src="/assets/img/' + r.img + '.webp" alt="" width="120" height="120">' : '') +
        '<div><div>' + qe(QD.result) + '</div><div class="lvl">' + qe(r.h) + '</div><p>' + qe(r.p) + '</p>' +
        '<a class="btn btn-primary" href="' + r.u + '">' + qe(QD.read) + ' →</a></div></div>';
      if (rs) rs.hidden = false;
      qo.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
    if (rs) rs.addEventListener('click', function () {
      qz.querySelectorAll('input[type=radio]').forEach(function (r) { r.checked = false; });
      qo.hidden = true; rs.hidden = true; qz.scrollIntoView({ behavior: 'smooth' });
    });
  }

  var cb = document.querySelector('[data-cbase]');
  if (cb) {
    var D = JSON.parse(cb.querySelector('.cb-data').textContent);
    var T = cb.querySelector('[data-t]'), W = cb.querySelector('[data-d]'), U = cb.querySelector('[data-u]'), O = cb.querySelector('[data-out]');
    var nf = function (n) { return Math.round(n).toLocaleString(document.documentElement.lang); };
    var go = function () {
      var t = parseFloat(T.value), d = parseFloat(W.value);
      if (isNaN(t) || isNaN(d)) { O.hidden = true; return; }
      O.hidden = false;
      if (d > t) { O.innerHTML = '<p>' + D.dewHigh + '</p>'; return; }
      var c = U.value === 'f';
      var m = c ? (t - d) * 400 * 0.3048 : (t - d) * 125;
      var ft = m / 0.3048;
      var main = c ? nf(Math.round(ft / 100) * 100) + ' ft' : nf(Math.round(m / 10) * 10) + ' m';
      var sub = c ? '≈ ' + nf(Math.round(m / 10) * 10) + ' m' : '≈ ' + nf(Math.round(ft / 100) * 100) + ' ft';
      O.innerHTML = '<div>' + D.result + '</div><div class="big">' + main + '</div><div>' + sub + ' · ' + D.agl + '</div>';
    };
    cb.querySelector('[data-go]').addEventListener('click', go);
    U.addEventListener('change', function () {
      var f = U.value === 'f';
      [T, W].forEach(function (i) { if (i.value !== '') i.value = Math.round(f ? i.value * 9 / 5 + 32 : (i.value - 32) * 5 / 9); });
      cb.querySelectorAll('[data-unit]').forEach(function (s) { s.textContent = f ? '°F' : '°C'; });
      go();
    });
  }
})();
