/* Scripted speed-to-lead demo (fictional renovation company). Nothing leaves the page. */
(function () {
  var form = document.getElementById('slForm');
  if (!form) return;
  var sms = document.getElementById('slSms'), opts = document.getElementById('slOpts'),
      timer = document.getElementById('slTimer'), rows = document.getElementById('slRows'),
      alertEl = document.getElementById('slAlert'), nameIn = document.getElementById('slName'),
      projIn = document.getElementById('slProj');
  var name, proj, row, run = 0;

  function el(tag, cls, text) { var x = document.createElement(tag); if (cls) x.className = cls; if (text) x.textContent = text; return x; }
  function scroll() { sms.scrollTop = sms.scrollHeight; }
  function add(cls, text) { var m = el('p', 'sl-msg ' + cls, text); sms.appendChild(m); scroll(); return m; }
  function later(id, ms, fn) { setTimeout(function () { if (id === run) fn(); }, ms); }

  function bot(lines, choices, id) {
    var t = add('sl-in sl-typing', '…');
    later(id, 900, function () {
      t.remove();
      lines.forEach(function (l) { add('sl-in', l); });
      opts.innerHTML = '';
      (choices || []).forEach(function (c) {
        var b = el('button', '', c[0]); b.type = 'button';
        b.addEventListener('click', function () { opts.innerHTML = ''; add('sl-out', c[0]); c[1](); });
        opts.appendChild(b);
      });
    });
  }

  function setRow(tag, status) {
    row.querySelector('.sl-tag').className = 'sl-tag sl-' + tag.toLowerCase();
    row.querySelector('.sl-tag').textContent = tag;
    row.querySelector('.sl-st').textContent = status;
    row.classList.add('sl-flash'); setTimeout(function () { row.classList.remove('sl-flash'); }, 900);
  }
  function alertOwner(text) { alertEl.textContent = text; alertEl.hidden = false; }

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var id = ++run;
    name = (nameIn.value || '').trim().replace(/[^A-Za-z\u00C0-\u017F' -]/g, '').slice(0, 20) || 'there';
    proj = projIn.value;
    sms.innerHTML = ''; opts.innerHTML = ''; alertEl.hidden = true;
    var old = rows.querySelector('.sl-new'); if (old) old.remove();
    row = el('li', 'sl-new');
    var who = el('span', 'sl-who', name === 'there' ? 'New lead' : name); who.appendChild(el('small', '', proj));
    row.appendChild(who); row.appendChild(el('span', 'sl-tag sl-new-tag', 'New')); row.appendChild(el('span', 'sl-st', 'Texting now'));
    rows.insertBefore(row, rows.firstChild);
    if (window.innerWidth <= 980) sms.parentNode.scrollIntoView({ behavior: 'smooth', block: 'center' });

    var s = 0; timer.textContent = 'New lead · 0s';
    var tick = setInterval(function () { if (id !== run) return clearInterval(tick); s++; timer.textContent = 'New lead · ' + s + 's'; }, 1000);
    var p = proj.toLowerCase();
    later(id, 3000, function () {
      clearInterval(tick);
      timer.textContent = 'Replied in ' + (s || 3) + ' seconds';
      setRow('New', 'Chatting');
      bot(['Hi ' + name + ", it's Ridgeline Renovations. Thanks for asking about your " + p + ' project! When are you hoping to start?'], [
        ['Next month', function () { setRow('Warm', 'Chatting'); budget(id); }],
        ['Just browsing', function () { warm(id); }]
      ], id);
    });
  });

  function budget(id) {
    bot(['Great. Roughly what budget do you have in mind?'], [
      ['$20k to $40k', function () { book(id); }],
      ['Over $40k', function () { book(id); }],
      ['Not sure yet', function () { book(id); }]
    ], id);
  }
  function book(id) {
    setRow('Hot', 'Picking a time');
    alertOwner('Hot lead: ' + (name === 'there' ? 'New lead' : name) + ', ' + proj.toLowerCase() + ', starting next month');
    bot(['Perfect. Our designer can come by for a free estimate. Does Thursday 4:00 pm or Saturday 10:00 am work?'], [
      ['Thursday 4:00 pm', function () { booked(id, 'Thu 4:00 pm'); }],
      ['Saturday 10:00 am', function () { booked(id, 'Sat 10:00 am'); }]
    ], id);
  }
  function booked(id, when) {
    bot(["You're booked for " + when + ". We'll text a reminder the day before."], null, id);
    later(id, 1000, function () { setRow('Hot', 'Booked ' + when); alertOwner('Booked: ' + (name === 'there' ? 'New lead' : name) + ', ' + when + ', added to calendar'); });
  }
  function warm(id) {
    setRow('Warm', 'Chatting');
    bot(['No rush. Want a few ' + proj.toLowerCase() + ' ideas and price ranges? I can check back in a few days.'], [
      ['Sure', function () {
        bot(["Sent! I'll check in on Monday."], null, id);
        later(id, 1000, function () { setRow('Warm', 'Follow-ups day 1, 3, 7'); });
      }]
    ], id);
  }
})();
