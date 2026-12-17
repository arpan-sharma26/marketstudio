/* AI integration page: before/after slider and industry picker. */
(function () {
  var ba = document.querySelector('.ba');
  if (ba) {
    var r = ba.querySelector('.ba-range');
    var set = function () { ba.style.setProperty('--pos', r.value + '%'); };
    r.addEventListener('input', set); set();
  }
  var tabs = document.querySelectorAll('.ind-tab');
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () {
      tabs.forEach(function (x, j) {
        x.setAttribute('aria-selected', j === i ? 'true' : 'false');
        document.getElementById('ind-p' + j).hidden = j !== i;
      });
    });
  });
})();
