// Seinely — minimal, dependency-free page behaviour.
// Motion is opt-in: the inline head script adds `html.motion` only when the
// visitor has not asked for reduced motion, and only the styles gated on that
// class animate. Without JS the page is complete and static.
(function () {
  'use strict';

  var root = document.documentElement;
  var motion = root.classList.contains('motion');
  var reduced = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
  var raf = window.requestAnimationFrame || function (fn) { return setTimeout(fn, 16); };

  // 1. Header hairline, reading progress, river drift — one rAF-throttled pass
  var head = document.querySelector('.head');
  var river = document.querySelector('.river');
  var ticking = false;

  function onFrame() {
    ticking = false;
    var y = window.pageYOffset || root.scrollTop || 0;
    var max = (document.body.scrollHeight - window.innerHeight) || 1;
    var progress = Math.max(0, Math.min(1, y / max));

    root.style.setProperty('--progress', progress.toFixed(4));
    if (head) head.setAttribute('data-scrolled', y > 8 ? 'true' : 'false');
    if (river && motion) {
      var shift = Math.max(-90, Math.min(40, -y * 0.06));
      river.style.setProperty('--river-shift', shift.toFixed(1) + 'px');
    }
  }

  function requestFrame() {
    if (!ticking) { ticking = true; raf(onFrame); }
  }

  onFrame();
  window.addEventListener('scroll', requestFrame, { passive: true });
  window.addEventListener('resize', requestFrame, { passive: true });

  // 2. Mobile menu (animate height, close on Escape and on navigation)
  var burger = document.querySelector('.burger');
  var mobile = document.querySelector('.mobile');
  if (burger && mobile) {
    var setOpen = function (open) {
      burger.setAttribute('aria-expanded', String(open));
      mobile.setAttribute('data-open', String(open));
    };
    burger.addEventListener('click', function () {
      setOpen(burger.getAttribute('aria-expanded') !== 'true');
    });
    mobile.addEventListener('click', function (e) {
      if (e.target && e.target.closest && e.target.closest('a')) setOpen(false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && burger.getAttribute('aria-expanded') === 'true') {
        setOpen(false);
        burger.focus();
      }
    });
  }

  // 3. Scroll reveal.
  //    Marked .reveal elements are observed as-is; the repeated structures
  //    below receive the class from JS, so a JS failure leaves the page fully
  //    visible rather than blank.
  var AUTO = [
    '.sec__head > *',
    '.ledger .row',
    '.principles .principle',
    '.nots .note-row',
    '.statement blockquote',
    '.statement cite',
    '.band h2',
    '.band .mail',
    '.contact > *',
    '.grid-2 > *',
    '.grid-3 > *',
    '.grid-4 > *',
    '.foot__top > *'
  ];

  var targets = [].slice.call(document.querySelectorAll('.reveal'));

  if (motion && !reduced) {
    AUTO.forEach(function (sel) {
      [].slice.call(document.querySelectorAll(sel)).forEach(function (el) {
        if (el.classList.contains('reveal') || el.closest('.hero')) return;
        el.classList.add('reveal');
        targets.push(el);
      });
    });
  }

  if (targets.length) {
    var canObserve = ('IntersectionObserver' in window) && motion && !reduced;

    // stagger siblings: each reveal takes an index within its own parent
    targets.forEach(function (el) {
      var parent = el.parentNode;
      if (!parent) return;
      var peers = 0;
      for (var n = parent.firstElementChild; n && n !== el; n = n.nextElementSibling) {
        if (n.classList && n.classList.contains('reveal')) peers++;
      }
      el.style.setProperty('--i', String(Math.min(peers, 6)));
    });

    if (!canObserve) {
      targets.forEach(function (el) { el.classList.add('is-in'); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          entry.target.classList.add('is-in');
          io.unobserve(entry.target);
        });
      }, { rootMargin: '0px 0px -6% 0px', threshold: 0.06 });

      targets.forEach(function (el) { io.observe(el); });

      // safety net: if the observer never fires for something already on
      // screen, show just those — below-the-fold reveals stay armed
      window.setTimeout(function () {
        targets.forEach(function (el) {
          if (el.classList.contains('is-in')) return;
          var r = el.getBoundingClientRect();
          if (r.top < window.innerHeight && r.bottom > 0) el.classList.add('is-in');
        });
      }, 2500);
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
        copyBtn.classList.add('is-copied');
        window.setTimeout(function () {
          copyBtn.textContent = original;
          copyBtn.classList.remove('is-copied');
        }, 1800);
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
