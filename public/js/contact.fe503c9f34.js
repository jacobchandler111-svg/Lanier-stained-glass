// Contact form: sends to Web3Forms, which emails Ricky, then goes to the thank-you page.
// Without JavaScript the form still posts normally and Web3Forms redirects.
(function () {
  'use strict';
  var form = document.getElementById('lsg-contact');
  if (!form || !window.fetch) return;
  var error = document.getElementById('lsg-form-error');
  var button = form.querySelector('[type="submit"]');
  var label = button.textContent;

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    error.hidden = true;
    button.disabled = true;
    button.textContent = 'Sending...';
    var data = {};
    new FormData(form).forEach(function (value, key) { if (key !== 'redirect') data[key] = value; });

    fetch(form.action, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(data)
    })
      .then(function (r) { return r.json(); })
      .then(function (result) {
        if (!result.success) throw new Error('not sent');
        window.location.href = '/contact/thanks/';
      })
      .catch(function () {
        error.hidden = false;
        button.disabled = false;
        button.textContent = label;
      });
  });
})();
