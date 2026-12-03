// Seinely — minimal, dependency-free page behaviour.
(function () {
  'use strict';

  // 1. Header hairline on scroll
  var head = document.querySelector('.head');
  if (head) {
    var onScroll = function () {
      head.setAttribute('data-scrolled', window.scrollY > 8 ? 'true' : 'false');
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  // 2. Mobile menu
  var burger = document.querySelector('.burger');
  var mobile = document.querySelector('.mobile');
  if (burger && mobile) {
    burger.addEventListener('click', function () {
      var open = burger.getAttribute('aria-expanded') === 'true';
      burger.setAttribute('aria-expanded', String(!open));
      mobile.setAttribute('data-open', String(!open));
    });
  }

  // 3. Scroll reveal
  var items = document.querySelectorAll('.reveal');
  if (items.length) {
    if (!('IntersectionObserver' in window) ||
        window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      items.forEach(function (el) { el.classList.add('is-in'); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) {
            e.target.classList.add('is-in');
            io.unobserve(e.target);
          }
        });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
      items.forEach(function (el) { io.observe(el); });
    }
  }

  // 4. Copy e-mail address
  var copyBtn = document.querySelector('[data-copy]');
  if (copyBtn) {
    var original = copyBtn.textContent;
    copyBtn.addEventListener('click', function () {
      var value = copyBtn.getAttribute('data-copy');
      var done = function () {
        copyBtn.textContent = copyBtn.getAttribute('data-copied') || 'Copied';
        setTimeout(function () { copyBtn.textContent = original; }, 1800);
      };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(value).then(done, done);
      } else {
        var t = document.createElement('textarea');
        t.value = value; t.setAttribute('readonly', '');
        t.style.position = 'absolute'; t.style.left = '-9999px';
        document.body.appendChild(t); t.select();
        try { document.execCommand('copy'); } catch (e) {}
        document.body.removeChild(t); done();
      }
    });
  }

  // 5. Contact form -> mailto (no backend, nothing stored, no third party)
  var form = document.querySelector('[data-mailto]');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var to = form.getAttribute('data-mailto');
      var name = (form.elements.name || {}).value || '';
      var from = (form.elements.email || {}).value || '';
      var msg = (form.elements.message || {}).value || '';
      var subject = (form.getAttribute('data-subject') || 'Contact') + ' — ' + (name || 'sans nom');
      var body = msg + '\n\n—\n' + name + (from ? ' <' + from + '>' : '');
      window.location.href = 'mailto:' + to +
        '?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(body);
    });
  }

  // 6. Year
  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });
})();
