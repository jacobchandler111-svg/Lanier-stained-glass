// Small helpers used on every page.
(function () {
  'use strict';

  // Phone menu: close it when someone taps outside it or presses Escape.
  var menu = document.querySelector('header details');
  if (menu) {
    document.addEventListener('click', function (e) { if (menu.open && !menu.contains(e.target)) menu.open = false; });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') menu.open = false; });
  }

  // Many computers have no email app set up, so an email link can look dead there.
  // Phones are left alone. On a computer the email link still runs, and this box offers other ways.
  if (!window.matchMedia || !window.matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  var box;

  function build() {
    box = document.createElement('div');
    box.id = 'lsg-mail';
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-label', 'Email Lanier Stained Glass');
    box.className = 'fixed bottom-5 right-5 z-50 w-80 bg-white border border-brass-600/40 rounded shadow-xl p-5 text-sm text-lead-900';
    box.innerHTML =
      '<p class="font-semibold text-navy-900">Did your email open?</p>' +
      '<p class="mt-1">If not, write to us here:</p>' +
      '<p class="mt-2 font-semibold break-all" data-address></p>' +
      '<div class="mt-4 flex flex-wrap gap-2">' +
      '<button type="button" data-copy class="bg-navy-700 text-white font-semibold px-3 py-2 rounded hover:bg-cobalt-500">Copy address</button>' +
      '<a data-gmail target="_blank" rel="noopener" class="border border-navy-700 text-navy-700 font-semibold px-3 py-2 rounded hover:bg-navy-900/5">Open Gmail</a>' +
      '<button type="button" data-close class="px-3 py-2 text-navy-700 font-semibold hover:underline">Close</button></div>';
    document.body.appendChild(box);
    box.querySelector('[data-close]').addEventListener('click', function () { box.hidden = true; });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') box.hidden = true; });
    box.querySelector('[data-copy]').addEventListener('click', function () {
      var button = this, address = box.querySelector('[data-address]');
      function select() {
        var range = document.createRange();
        range.selectNodeContents(address);
        window.getSelection().removeAllRanges();
        window.getSelection().addRange(range);
        button.textContent = 'Press Ctrl+C';
      }
      if (!navigator.clipboard) return select();
      navigator.clipboard.writeText(address.textContent).then(function () { button.textContent = 'Copied'; }, select);
    });
  }

  document.addEventListener('click', function (e) {
    var link = e.target.closest && e.target.closest('a[href^="mailto:"]');
    if (!link) return;
    if (!box) build();
    var parts = link.getAttribute('href').slice(7).split('?');
    var query = new URLSearchParams(parts[1] || '');
    var gmail = 'https://mail.google.com/mail/?view=cm&fs=1&to=' + encodeURIComponent(parts[0]);
    if (query.get('subject')) gmail += '&su=' + encodeURIComponent(query.get('subject'));
    if (query.get('body')) gmail += '&body=' + encodeURIComponent(query.get('body'));
    box.querySelector('[data-address]').textContent = parts[0];
    box.querySelector('[data-gmail]').href = gmail;
    box.querySelector('[data-copy]').textContent = 'Copy address';
    box.hidden = false;
  });
})();
