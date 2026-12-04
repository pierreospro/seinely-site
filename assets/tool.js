/* ==========================================================================
   Seinely — helpers partagés par les outils (/assets/tool.js)
   Volontairement minuscule : formatage, stockage local, export, notifications.
   Aucune dépendance, aucune requête réseau.
   ========================================================================== */
(function () {
  'use strict';

  const nf0 = new Intl.NumberFormat('fr-FR', { maximumFractionDigits: 0 });
  const nf2 = new Intl.NumberFormat('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const df = new Intl.DateTimeFormat('fr-FR', { day: '2-digit', month: 'short', year: 'numeric' });

  const S = {
    num: (n, d) => (d === 2 ? nf2 : nf0).format(Number(n) || 0),
    money: (n, cur) => nf2.format(Number(n) || 0) + ' ' + (cur || '€'),
    bytes(n) {
      if (!n && n !== 0) return '—';
      if (n < 1024) return n + ' o';
      const u = ['ko', 'Mo', 'Go'];
      let i = -1, v = n;
      do { v /= 1024; i++; } while (v >= 1024 && i < u.length - 1);
      return v.toLocaleString('fr-FR', { maximumFractionDigits: v < 10 ? 1 : 0 }) + ' ' + u[i];
    },
    date(iso) {
      if (!iso) return '';
      const d = new Date(iso);
      return isNaN(d) ? '' : df.format(d);
    },
    today: () => new Date().toISOString().slice(0, 10),
    esc(s) {
      return String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    },
    uid: () => Date.now().toString(36) + Math.random().toString(36).slice(2, 7),
    clamp: (v, a, b) => Math.min(b, Math.max(a, v)),
    debounce(fn, ms) {
      let t;
      return (...a) => { clearTimeout(t); t = setTimeout(() => fn(...a), ms || 150); };
    },

    /* stockage local, une clé par outil */
    store(key) {
      const k = key;
      const read = () => {
        try { return JSON.parse(localStorage.getItem(k)) || null; }
        catch (e) { return null; }
      };
      return {
        get: read,
        set(v) {
          try { localStorage.setItem(k, JSON.stringify(v)); return true; }
          catch (e) { S.toast('Stockage plein — exporte tes données.'); return false; }
        },
        clear() { localStorage.removeItem(k); }
      };
    },

    /* annonce discrète : écrite dans une région aria-live, jamais affichée */
    announce(msg) {
      let n = document.getElementById('srLive');
      if (!n) {
        n = document.createElement('div');
        n.id = 'srLive';
        n.className = 'sr';
        n.setAttribute('role', 'status');
        n.setAttribute('aria-live', 'polite');
        n.setAttribute('aria-atomic', 'true');
        document.body.appendChild(n);
      }
      n.textContent = '';
      setTimeout(() => { n.textContent = String(msg); }, 40);
    },

    toast(msg, ms) {
      let t = document.getElementById('toast');
      if (!t) {
        t = document.createElement('div');
        t.id = 'toast';
        t.setAttribute('role', 'status');
        document.body.appendChild(t);
      }
      t.textContent = msg;
      t.classList.add('on');
      if (S.announce) S.announce(msg);
      clearTimeout(t._h);
      t._h = setTimeout(() => t.classList.remove('on'), ms || 2400);
    },

    dl(blob, name) {
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = name;
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    },

    exportJSON(data, name) {
      S.dl(new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' }), name);
    },

    /* lit un fichier JSON choisi par l'utilisateur */
    importJSON() {
      return new Promise((resolve) => {
        const inp = document.createElement('input');
        inp.type = 'file';
        inp.accept = '.json,application/json';
        inp.onchange = () => {
          const f = inp.files && inp.files[0];
          if (!f) return resolve(null);
          const r = new FileReader();
          r.onload = () => { try { resolve(JSON.parse(r.result)); } catch (e) { S.toast('Fichier illisible'); resolve(null); } };
          r.readAsText(f);
        };
        inp.click();
      });
    },

    /* CSV -> tableau d'objets (séparateur , ou ; détecté) */
    parseCSV(text) {
      const clean = text.replace(/^\ufeff/, '').replace(/\r\n?/g, '\n').trim();
      if (!clean) return [];
      const first = clean.split('\n')[0];
      const sep = (first.split(';').length > first.split(',').length) ? ';' : ',';
      const rows = [];
      let row = [], cell = '', q = false;
      for (let i = 0; i < clean.length; i++) {
        const c = clean[i];
        if (q) {
          if (c === '"' && clean[i + 1] === '"') { cell += '"'; i++; }
          else if (c === '"') q = false;
          else cell += c;
        } else if (c === '"') q = true;
        else if (c === sep) { row.push(cell); cell = ''; }
        else if (c === '\n') { row.push(cell); rows.push(row); row = []; cell = ''; }
        else cell += c;
      }
      row.push(cell);
      rows.push(row);
      const head = rows.shift().map(h => h.trim().replace(/^"|"$/g, ''));
      return rows.filter(r => r.some(v => v !== '')).map(r => {
        const o = {};
        head.forEach((h, i) => { o[h] = (r[i] || '').trim(); });
        return o;
      });
    },

    download(name, text, type) {
      S.dl(new Blob([text], { type: type || 'text/csv;charset=utf-8' }), name);
    },

    /* nombre lisible : 1 240,5 k€ */
    compact(n) {
      const v = Number(n) || 0;
      if (Math.abs(v) >= 1e6) return (v / 1e6).toLocaleString('fr-FR', { maximumFractionDigits: 1 }) + ' M';
      if (Math.abs(v) >= 1e4) return (v / 1e3).toLocaleString('fr-FR', { maximumFractionDigits: 1 }) + ' k';
      return nf0.format(v);
    }
  };

  /* Restitution du focus : <dialog>.showModal() déplace le focus dans la boîte,
     mais un déclencheur ouvert par script (ou un Échap) le laisse parfois sur <body>.
     On mémorise l'élément actif avant l'ouverture et on le refocalise à la fermeture.
     On confine aussi la tabulation dans la boîte : sans ça, un lecteur d'écran ou un
     parcours clavier sort du dialogue et atteint la page derrière. */
  const FOCUSABLE = 'a[href],button:not([disabled]),input:not([disabled]):not([type="hidden"]),select:not([disabled]),textarea:not([disabled]),[tabindex]:not([tabindex="-1"])';

  function focusables(root) {
    return Array.prototype.slice.call(root.querySelectorAll(FOCUSABLE))
      .filter(el => el.offsetWidth || el.offsetHeight || el.getClientRects().length);
  }

  function trapTab(e) {
    if (e.key !== 'Tab' || !this.open) return;
    const f = focusables(this);
    if (!f.length) { e.preventDefault(); return; }
    const first = f[0], last = f[f.length - 1], a = document.activeElement;
    if (e.shiftKey) {
      if (a === first || !this.contains(a)) { e.preventDefault(); last.focus(); }
    } else if (a === last || !this.contains(a)) {
      e.preventDefault(); first.focus();
    }
  }

  if (typeof HTMLDialogElement !== 'undefined') {
    const showModal = HTMLDialogElement.prototype.showModal;
    HTMLDialogElement.prototype.showModal = function () {
      this.__prevFocus = document.activeElement;
      this.addEventListener('keydown', trapTab);
      this.addEventListener('close', () => {
        this.removeEventListener('keydown', trapTab);
        const p = this.__prevFocus;
        this.__prevFocus = null;
        if (p && p.isConnected && typeof p.focus === 'function') p.focus();
      }, { once: true });
      return showModal.call(this);
    };
  }

  window.S = S;
})();
