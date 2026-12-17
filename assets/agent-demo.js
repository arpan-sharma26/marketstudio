/* Scripted demo of a customer service agent (fictional clinic). No data leaves the page. */
(function () {
  var log = document.getElementById('chatLog'), opts = document.getElementById('chatOpts');
  if (!log || !opts) return;
  var day = '';
  var S = {
    start: { bot: ["Hi, I'm the assistant for Northside Clinic. How can I help?"], opts: [['Book an appointment', 'book'], ['What are your hours?', 'hours'], ['Do you direct-bill insurance?', 'ins']] },
    book: { bot: ['Sure. What day works best?'], opts: [['Tomorrow', 'tom'], ['Saturday', 'sat']] },
    tom: { set: 'tomorrow', bot: ['Tomorrow I have 10:30 am or 3:15 pm.'], opts: [['10:30 am', 'b1030'], ['3:15 pm', 'b315']] },
    sat: { set: 'Saturday', bot: ['Saturday I have 9:45 am or 11:30 am.'], opts: [['9:45 am', 'b945'], ['11:30 am', 'b1130']] },
    hours: { bot: ['Monday to Friday 8 am to 7 pm, and Saturday 9 am to 1 pm.'], opts: [['Book an appointment', 'book'], ['Talk to a person', 'human']] },
    ins: { bot: ['Yes, we direct-bill most major insurers. Want the front desk to confirm your plan?'], opts: [['Yes, please', 'human'], ['Book an appointment', 'book']] },
    human: { bot: ["Done. I've passed your question and details to the front desk. They'll reply today."], done: ['Handed to the team', 'Ticket created'], opts: [['Start over', 'start']] }
  };
  ['b1030:10:30 am', 'b315:3:15 pm', 'b945:9:45 am', 'b1130:11:30 am'].forEach(function (x) {
    var k = x.split(':')[0], t = x.slice(k.length + 1);
    S[k] = { time: t, done: ['Added to calendar', 'Text confirmation sent', 'CRM updated'], opts: [['Start over', 'start']] };
  });
  function add(cls, text) {
    var p = document.createElement('p'); p.className = 'msg ' + cls; p.textContent = text;
    log.appendChild(p); log.scrollTop = log.scrollHeight; return p;
  }
  function go(key, label) {
    var st = S[key];
    opts.innerHTML = '';
    if (key === 'start' && label) { log.innerHTML = ''; }
    if (label && key !== 'start') add('msg-user', label);
    if (st.set) day = st.set;
    var lines = st.bot ? st.bot.slice() : ['Booked for ' + day + ' at ' + st.time + '. See you then!'];
    var typing = add('msg-bot msg-typing', '…');
    setTimeout(function () {
      typing.remove();
      lines.forEach(function (l) { add('msg-bot', l); });
      if (st.done) {
        var d = document.createElement('ul'); d.className = 'msg-done';
        st.done.forEach(function (t) { var li = document.createElement('li'); li.textContent = t; d.appendChild(li); });
        log.appendChild(d); log.scrollTop = log.scrollHeight;
      }
      st.opts.forEach(function (o) {
        var b = document.createElement('button'); b.type = 'button'; b.textContent = o[0];
        b.addEventListener('click', function () { go(o[1], o[0]); });
        opts.appendChild(b);
      });
    }, label ? 650 : 250);
  }
  go('start');
})();
