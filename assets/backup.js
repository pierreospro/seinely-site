/* ==========================================================================
   Seinely — sauvegarde et restauration globale (/assets/backup.js)
   --------------------------------------------------------------------------
   Un seul fichier JSON, versionné, empreinté (SHA-256) et lisible à la main.
   Chiffrement optionnel : PBKDF2-SHA256 (300 000 itérations) + AES-GCM 256.

   Règles tenues par ce module :
     · aucune écriture avant validation complète et confirmation explicite ;
     · toute anomalie (troncature, empreinte fausse, mauvaise phrase, version
       inconnue) produit un message explicite et laisse le stockage intact ;
     · l'état courant est copié dans « seinely.__preRestore » avant écrasement ;
     · aucune phrase de secours n'est stockée nulle part.

   Format en clair :
     {format:"seinely.backup", version:1, created:ISO, tools:{slug:{clé:valeur}},
      checksum:"sha256-<base64>"}
   Format chiffré (le fichier commence par l'en-tête magique SEINELY1) :
     SEINELY1{"format":"seinely.backup","version":1,"encrypted":true,
              "created":ISO,"kdf":"PBKDF2-SHA256","iterations":300000,
              "salt":"…","iv":"…","data":"…"}
   ========================================================================== */
(function () {
  'use strict';

  const FORMAT = 'seinely.backup';
  const VERSION = 1;
  const MAGIC = 'SEINELY1';
  const PRE_RESTORE = 'seinely.__preRestore';
  const ITERATIONS = 300000;
  const SALT_BYTES = 16;
  const IV_BYTES = 12;

  /* Les 9 outils et leurs clés réelles. « montage » et « images » écrivent une
     sous-clé (préférences, options) : elle fait partie de la sauvegarde, sinon
     l'aller-retour ne serait pas fidèle. */
  const TOOLS = [
    { slug: 'montage',   name: 'Montage vidéo',            keys: ['seinely.montage.prefs'] },
    { slug: 'images',    name: 'Studio d\u2019images',     keys: ['seinely.images.opts'] },
    { slug: 'depenses',  name: 'Suivi des dépenses',       keys: ['seinely.depenses'] },
    { slug: 'reunions',  name: 'Notes de réunion',         keys: ['seinely.reunions'] },
    { slug: 'factures',  name: 'Générateur de factures',   keys: ['seinely.factures'] },
    { slug: 'analytics', name: 'Tableau de bord',          keys: ['seinely.analytics'] },
    { slug: 'crm',       name: 'CRM',                      keys: ['seinely.crm'] },
    { slug: 'tendances', name: 'Analyseur de tendances',   keys: ['seinely.tendances'] },
    { slug: 'espace',    name: 'Espace de travail',        keys: ['seinely.espace'] }
  ];
  const KNOWN = new Map(TOOLS.map(t => [t.slug, t]));

  /* Champs qui portent des enregistrements, pour le récapitulatif. Un outil
     sans tableau (montage, images) n'affiche que des réglages. */
  const FIELDS = {
    montage: [], images: [],
    depenses: ['tx'], reunions: ['meetings'],
    factures: ['invoices', 'clients'], analytics: ['metrics', 'points'],
    crm: ['contacts', 'deals'], tendances: ['items', 'ideas'],
    espace: ['pages', 'tasks']
  };

  const $ = (s, r) => (r || document).querySelector(s);
  const el = (tag, cls, text) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  };
  const esc = s => String(s == null ? '' : s)
    .replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  function bytes(n) {
    if (typeof n !== 'number' || !isFinite(n)) return '—';
    if (n < 1024) return n + ' o';
    const u = ['ko', 'Mo', 'Go'];
    let i = -1, v = n;
    do { v /= 1024; i++; } while (v >= 1024 && i < u.length - 1);
    return v.toLocaleString('fr-FR', { maximumFractionDigits: v < 10 ? 1 : 0 }) + ' ' + u[i];
  }

  function pct(part, whole) {
    if (!whole) return 0;
    return Math.min(100, Math.round((part / whole) * 1000) / 10);
  }

  /* ------------------------------------------------------------- état global */
  const state = {
    storageOk: true,
    cryptoOk: !!(window.crypto && window.crypto.subtle),
    pending: null,        // sauvegarde validée en attente de confirmation
    pendingPhrase: null   // phrase utilisée pour déchiffrer
  };

  const live = msg => {
    const n = $('#bLive');
    if (!n) return;
    n.textContent = msg || '';
    n.classList.toggle('on', !!msg);
  };

  const note = (id, msg, kind) => {
    const n = $(id);
    if (!n) return;
    n.textContent = msg || '';
    n.className = 'note-inline' + (msg ? ' on' : '') + (kind ? ' ' + kind : '');
    n.hidden = !msg;
  };

  /* ------------------------------------------------------------- JSON canonique
     Clés triées à chaque niveau : l'empreinte ne dépend pas de l'ordre
     d'écriture, donc un fichier réenregistré par un éditeur reste valide. */
  function canonical(v) {
    if (v === null || typeof v !== 'object') return JSON.stringify(v);
    if (Array.isArray(v)) return '[' + v.map(canonical).join(',') + ']';
    const keys = Object.keys(v).sort();
    return '{' + keys.map(k => JSON.stringify(k) + ':' + canonical(v[k])).join(',') + '}';
  }

  /* --------------------------------------------------------------- WebCrypto */
  function b64(buf) {
    const b = new Uint8Array(buf);
    let s = '';
    for (let i = 0; i < b.length; i += 0x8000) {
      s += String.fromCharCode.apply(null, b.subarray(i, i + 0x8000));
    }
    return btoa(s);
  }

  function unb64(str) {
    const bin = atob(String(str || ''));
    const out = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
    return out;
  }

  async function sha256(text) {
    const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
    return 'sha256-' + b64(buf);
  }

  async function deriveKey(phrase, salt, iterations) {
    const base = await crypto.subtle.importKey(
      'raw', new TextEncoder().encode(phrase), 'PBKDF2', false, ['deriveKey']);
    return crypto.subtle.deriveKey(
      { name: 'PBKDF2', salt: salt, iterations: iterations, hash: 'SHA-256' },
      base, { name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
  }

  function rand(n) {
    const b = new Uint8Array(n);
    crypto.getRandomValues(b);
    return b;
  }

  /* ------------------------------------------------------------- stockage local */
  function probeStorage() {
    try {
      const k = 'seinely.__probe';
      localStorage.setItem(k, '1');
      localStorage.removeItem(k);
      return true;
    } catch (e) { return false; }
  }

  function readAll() {
    const tools = {};
    const skipped = [];
    let keys = 0;
    for (const t of TOOLS) {
      const entry = {};
      for (const k of t.keys) {
        let raw = null;
        try { raw = localStorage.getItem(k); } catch (e) { raw = null; }
        if (raw === null) continue;
        try { entry[k] = JSON.parse(raw); keys++; }
        catch (e) { skipped.push(k); }
      }
      if (Object.keys(entry).length) tools[t.slug] = entry;
    }
    return { tools: tools, keys: keys, skipped: skipped };
  }

  function countTool(slug, entry) {
    const fields = FIELDS[slug] || [];
    let n = 0;
    if (!entry) return 0;
    for (const key of Object.keys(entry)) {
      const v = entry[key];
      if (!v || typeof v !== 'object') continue;
      for (const f of fields) if (Array.isArray(v[f])) n += v[f].length;
    }
    return n;
  }

  function totalOf(tools) {
    let n = 0;
    for (const slug of Object.keys(tools)) n += countTool(slug, tools[slug]);
    return n;
  }

  /* =========================================================== 1. inventaire */
  function renderInventory() {
    const body = $('#bInvBody');
    const empty = $('#bInvEmpty');
    const sum = $('#bInvSum');
    if (!body) return;
    body.textContent = '';
    if (!state.storageOk) {
      if (empty) { empty.hidden = false; empty.textContent = 'Stockage local indisponible : rien à inventorier.'; }
      if (sum) sum.textContent = '';
      return;
    }
    const data = readAll();
    const slugs = Object.keys(data.tools);
    let records = 0;

    for (const t of TOOLS) {
      const entry = data.tools[t.slug];
      const n = countTool(t.slug, entry);
      records += n;
      const tr = el('tr');
      tr.appendChild(el('td', null, t.name));
      const present = entry ? Object.keys(entry).length : 0;
      tr.appendChild(el('td', 'num', present ? String(present) : '—'));
      const td = el('td', 'num');
      if (!entry) td.textContent = '—';
      else if (n > 0) td.textContent = String(n);
      else td.innerHTML = '<span class="muted">réglages</span>';
      tr.appendChild(td);
      if (!entry) tr.classList.add('off');
      body.appendChild(tr);
    }

    if (empty) {
      empty.hidden = slugs.length > 0;
      empty.textContent = 'Aucune donnée pour le moment : les neuf outils sont vides.';
    }
    if (sum) {
      sum.textContent = slugs.length
        ? slugs.length + (slugs.length > 1 ? ' outils renseignés' : ' outil renseigné') +
          ' · ' + records + (records > 1 ? ' enregistrements' : ' enregistrement') +
          ' · ' + data.keys + (data.keys > 1 ? ' clés' : ' clé')
        : 'Rien à sauvegarder pour l\u2019instant.';
    }
    return { tools: data.tools, keys: data.keys, records: records, skipped: data.skipped };
  }

  /* ================================================================ 2. export */
  async function doExport() {
    if (!state.storageOk) { live('Stockage local indisponible : export impossible.'); return; }
    if (!state.cryptoOk) { live('Ce navigateur ne fournit pas WebCrypto : export impossible.'); return; }

    const phrase = ($('#bPhrase').value || '');
    const confirmPhrase = ($('#bPhrase2').value || '');
    if (phrase && phrase !== confirmPhrase) {
      note('#bExportNote', 'Les deux phrases diffèrent : rien n\u2019a été exporté.', 'bad');
      live('Les deux phrases de secours diffèrent.');
      $('#bPhrase2').focus();
      return;
    }
    if (phrase && phrase.length < 8) {
      note('#bExportNote', 'Phrase trop courte : huit caractères au minimum.', 'bad');
      live('Phrase de secours trop courte.');
      $('#bPhrase').focus();
      return;
    }

    const data = readAll();
    const payload = {
      format: FORMAT,
      version: VERSION,
      created: new Date().toISOString(),
      tools: data.tools,
      checksum: await sha256(canonical(data.tools))
    };
    if (data.skipped.length) {
      note('#bExportNote', 'Clés ignorées (JSON illisible) : ' + data.skipped.join(', ') + '.', 'warn');
    } else {
      note('#bExportNote', '', '');
    }

    let text = JSON.stringify(payload, null, 2);
    if (phrase) {
      const salt = rand(SALT_BYTES);
      const iv = rand(IV_BYTES);
      const key = await deriveKey(phrase, salt, ITERATIONS);
      const ct = await crypto.subtle.encrypt(
        { name: 'AES-GCM', iv: iv }, key, new TextEncoder().encode(text));
      const header = {
        format: FORMAT,
        version: VERSION,
        encrypted: true,
        created: payload.created,
        kdf: 'PBKDF2-SHA256',
        iterations: ITERATIONS,
        salt: b64(salt),
        iv: b64(iv),
        data: b64(ct)
      };
      text = MAGIC + JSON.stringify(header);
    }

    const name = 'seinely-sauvegarde-' + new Date().toISOString().slice(0, 10) + '.json';
    const blob = new Blob([text], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = name;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);

    const n = Object.keys(data.tools).length;
    const msg = 'Sauvegarde exportée : ' + name + ' — ' + bytes(blob.size) + ', ' +
      n + (n > 1 ? ' outils' : ' outil') + ', ' + totalOf(data.tools) + ' enregistrements' +
      (phrase ? ', chiffrée (AES-GCM 256).' : ', en clair.');
    note('#bExportNote', msg, 'ok');
    live(msg);
    renderInventory();
  }

  /* =========================================================== 3. validation */
  class BackupError extends Error {}

  function validate(payload) {
    if (!payload || typeof payload !== 'object' || Array.isArray(payload)) {
      throw new BackupError('Fichier illisible : un objet JSON était attendu.');
    }
    if (payload.format !== FORMAT) {
      throw new BackupError('Ce fichier n\u2019est pas une sauvegarde Seinely (format « ' +
        String(payload.format) + ' »).');
    }
    const v = payload.version;
    if (!Number.isInteger(v) || v !== VERSION) {
      throw new BackupError('Version de sauvegarde non prise en charge (' + String(v) +
        '). Ce site lit la version ' + VERSION + ' ; le fichier vient peut-être d\u2019une version plus récente.');
    }
    if (!payload.tools || typeof payload.tools !== 'object' || Array.isArray(payload.tools)) {
      throw new BackupError('Sauvegarde incomplète : le bloc « tools » est absent ou mal formé.');
    }
    const slugs = Object.keys(payload.tools);
    for (const slug of slugs) {
      if (!KNOWN.has(slug)) {
        throw new BackupError('Outil inconnu dans la sauvegarde : « ' + slug + ' ». Rien n\u2019a été écrit.');
      }
      const entry = payload.tools[slug];
      if (!entry || typeof entry !== 'object' || Array.isArray(entry)) {
        throw new BackupError('Données mal formées pour l\u2019outil « ' + slug + ' ». Rien n\u2019a été écrit.');
      }
      for (const key of Object.keys(entry)) {
        // Seules les clés réellement écrites par cet outil sont acceptées :
        // un fichier bricolé ne peut pas injecter une clé arbitraire.
        const t = KNOWN.get(slug);
        if (t.keys.indexOf(key) === -1) {
          throw new BackupError('Clé de stockage inattendue pour « ' + slug + ' » : « ' + key + ' ».');
        }
        const val = entry[key];
        if (val !== null && (typeof val !== 'object')) {
          throw new BackupError('Valeur mal typée pour « ' + key + ' » (objet ou tableau attendu).');
        }
      }
    }
    if (typeof payload.checksum !== 'string' || payload.checksum.indexOf('sha256-') !== 0) {
      throw new BackupError('Empreinte absente : le fichier n\u2019a pas été produit par cet export.');
    }
    const created = new Date(payload.created);
    if (!payload.created || isNaN(created.getTime())) {
      throw new BackupError('Date de création illisible dans la sauvegarde.');
    }
    return payload;
  }

  async function verifyChecksum(payload) {
    const expected = await sha256(canonical(payload.tools));
    if (expected !== payload.checksum) {
      throw new BackupError('Empreinte invalide : le fichier a été modifié, tronqué ou corrompu. ' +
        'Aucune donnée n\u2019a été écrite.');
    }
  }

  /* ========================================================= 4. restauration */
  async function readFile(file) {
    const text = await file.text();
    if (!text || !text.trim()) throw new BackupError('Fichier vide.');

    if (text.slice(0, MAGIC.length) === MAGIC) {
      let header;
      try { header = JSON.parse(text.slice(MAGIC.length)); }
      catch (e) { throw new BackupError('En-tête chiffré illisible : le fichier est incomplet ou corrompu.'); }

      if (header.format !== FORMAT) {
        throw new BackupError('Ce fichier n\u2019est pas une sauvegarde Seinely.');
      }
      if (Number(header.version) !== VERSION) {
        throw new BackupError('Version de sauvegarde non prise en charge (' + String(header.version) + ').');
      }
      if (String(header.kdf || '').toUpperCase().indexOf('PBKDF2') !== 0) {
        throw new BackupError('Méthode de chiffrement inconnue : « ' + String(header.kdf) + ' ».');
      }
      const it = Number(header.iterations);
      if (!isFinite(it) || it < 100000) {
        throw new BackupError('Paramètres de chiffrement invalides (itérations = ' + String(header.iterations) + ').');
      }
      let salt, iv, ct;
      try { salt = unb64(header.salt); iv = unb64(header.iv); ct = unb64(header.data); }
      catch (e) { throw new BackupError('En-tête chiffré illisible : sel, IV ou données non décodables.'); }
      if (salt.length < 8 || iv.length !== IV_BYTES || !ct.length) {
        throw new BackupError('En-tête chiffré incomplet : sel, IV ou données manquants.');
      }

      const phrase = ($('#bPhraseRestore').value || '');
      if (!phrase) {
        const e = new BackupError('Sauvegarde chiffrée : saisis la phrase de secours pour continuer.');
        e.needsPhrase = true;
        throw e;
      }
      let plain;
      try {
        const key = await deriveKey(phrase, salt, it);
        const buf = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: iv }, key, ct);
        plain = new TextDecoder().decode(buf);
      } catch (e) {
        throw new BackupError('Phrase de secours incorrecte, ou fichier altéré après chiffrement. ' +
          'Aucune donnée n\u2019a été écrite.');
      }
      let payload;
      try { payload = JSON.parse(plain); }
      catch (e) { throw new BackupError('Contenu déchiffré illisible (JSON invalide).'); }
      payload = validate(payload);
      await verifyChecksum(payload);
      return payload;
    }

    let payload;
    try { payload = JSON.parse(text); }
    catch (e) {
      throw new BackupError('Fichier illisible : le JSON est incomplet ou corrompu (fichier tronqué ?).');
    }
    payload = validate(payload);
    await verifyChecksum(payload);
    return payload;
  }

  function renderRecap(payload) {
    const box = $('#bRecap');
    const body = $('#bRecapBody');
    const meta = $('#bRecapMeta');
    body.textContent = '';

    const created = new Date(payload.created);
    const dateTxt = created.toLocaleString('fr-FR', {
      day: '2-digit', month: 'long', year: 'numeric', hour: '2-digit', minute: '2-digit'
    });
    const slugs = Object.keys(payload.tools);
    let records = 0;

    for (const slug of slugs) {
      const t = KNOWN.get(slug);
      const n = countTool(slug, payload.tools[slug]);
      records += n;
      const tr = el('tr');
      tr.appendChild(el('td', null, t ? t.name : slug));
      tr.appendChild(el('td', 'num', n ? String(n) : '—'));
      tr.appendChild(el('td', 'num', String(Object.keys(payload.tools[slug]).length)));
      body.appendChild(tr);
    }
    if (!slugs.length) {
      const tr = el('tr');
      const td = el('td', null, 'Aucun outil renseigné dans ce fichier');
      td.colSpan = 3;
      tr.appendChild(td);
      body.appendChild(tr);
    }

    meta.textContent = 'Fichier du ' + dateTxt + ' · ' + slugs.length +
      (slugs.length > 1 ? ' outils' : ' outil') + ' · ' + records +
      (records > 1 ? ' enregistrements' : ' enregistrement') +
      ' · empreinte vérifiée.';
    box.hidden = false;
    $('#bDoRestore').disabled = false;
    state.pending = payload;
  }

  function clearRecap(keepFile) {
    state.pending = null;
    const box = $('#bRecap');
    if (box) box.hidden = true;
    const btn = $('#bDoRestore');
    if (btn) btn.disabled = true;
    if (!keepFile) {
      state.file = null;
      const file = $('#bFile');
      if (file) file.value = '';
    }
  }

  /* Une seule porte d'entrée : le fichier choisi. Le même parcours sert quand
     la phrase de secours arrive après coup (saisie déclenchant une nouvelle
     lecture du fichier déjà mémorisé). */
  async function attempt(file) {
    note('#bRestoreNote', '', '');
    clearRecap(true);
    if (!file) return;

    if (!state.storageOk) {
      note('#bRestoreNote', 'Stockage local indisponible : restauration impossible.', 'bad');
      return;
    }
    if (file.size > 40 * 1024 * 1024) {
      note('#bRestoreNote', 'Fichier trop volumineux (plus de 40 Mo) : ce n\u2019est pas une sauvegarde Seinely.', 'bad');
      return;
    }

    $('#bRestoreBusy').hidden = false;
    try {
      const payload = await readFile(file);
      renderRecap(payload);
      note('#bRestoreNote', 'Fichier valide. Vérifie le récapitulatif, puis confirme le remplacement.', 'ok');
      live('Fichier valide : ' + Object.keys(payload.tools).length + ' outils dans la sauvegarde.');
    } catch (e) {
      const msg = e && e.message ? e.message : 'Fichier refusé.';
      note('#bRestoreNote', msg, e && e.needsPhrase ? 'warn' : 'bad');
      live(msg);
      if (e && e.needsPhrase) $('#bPhraseRestore').focus();
    } finally {
      $('#bRestoreBusy').hidden = true;
    }
  }

  function onFile(ev) {
    state.file = (ev.target.files || [])[0] || null;
    attempt(state.file);
  }

  /* Clic sur « Restaurer » : on ouvre le dialogue de confirmation, jamais
     d'écriture directe. */
  function askRestore() {
    const p = state.pending;
    if (!p) return;
    const nb = Object.keys(p.tools).length;
    const rec = totalOf(p.tools);
    $('#bDlgText').textContent =
      'Les données actuelles des neuf outils vont être remplacées par la sauvegarde du ' +
      new Date(p.created).toLocaleDateString('fr-FR') + ' (' + nb +
      (nb > 1 ? ' outils, ' : ' outil, ') + rec +
      (rec > 1 ? ' enregistrements' : ' enregistrement') + '). Une copie de l\u2019état actuel ' +
      'est conservée dans le navigateur (clé seinely.__preRestore).';
    const dlg = $('#bDlg');
    if (dlg && dlg.showModal) dlg.showModal();
    else confirmRestore();
  }

  function confirmRestore() {
    const p = state.pending;
    const dlg = $('#bDlg');
    if (dlg && dlg.open) dlg.close();
    if (!p) return;

    const before = {};
    for (const t of TOOLS) {
      for (const k of t.keys) {
        try { before[k] = localStorage.getItem(k); } catch (e) { before[k] = null; }
      }
    }

    // 1. copie de sécurité de l'état courant
    try {
      localStorage.setItem(PRE_RESTORE, JSON.stringify({
        created: new Date().toISOString(),
        source: p.created,
        data: before
      }));
    } catch (e) {
      note('#bRestoreNote', 'Copie de sécurité impossible (stockage plein) : restauration annulée, ' +
        'rien n\u2019a été modifié.', 'bad');
      live('Restauration annulée : copie de sécurité impossible.');
      return;
    }

    // 2. remplacement complet des clés connues
    let written = 0, failed = [];
    for (const t of TOOLS) {
      for (const k of t.keys) { try { localStorage.removeItem(k); } catch (e) { /* ignore */ } }
    }
    for (const slug of Object.keys(p.tools)) {
      for (const k of Object.keys(p.tools[slug])) {
        try { localStorage.setItem(k, JSON.stringify(p.tools[slug][k])); written++; }
        catch (e) { failed.push(k); }
      }
    }

    // 3. relecture : on ne déclare pas un succès sans avoir relu
    let mismatch = [];
    for (const slug of Object.keys(p.tools)) {
      for (const k of Object.keys(p.tools[slug])) {
        let back = null;
        try { back = localStorage.getItem(k); } catch (e) { back = null; }
        if (back !== JSON.stringify(p.tools[slug][k])) mismatch.push(k);
      }
    }

    if (failed.length || mismatch.length) {
      const liste = (failed.concat(mismatch)).join(', ');
      note('#bRestoreNote', 'Restauration partielle : ' + written + ' clés écrites, problème sur ' +
        liste + '. L\u2019état précédent reste disponible dans seinely.__preRestore.', 'bad');
      live('Restauration partielle — ' + liste + '.');
    } else {
      const rec = totalOf(p.tools);
      note('#bRestoreNote', 'Restauration terminée : ' + written +
        (written > 1 ? ' clés écrites' : ' clé écrite') + ', ' + rec +
        (rec > 1 ? ' enregistrements' : ' enregistrement') +
        ', relecture identique. Recharge un outil pour voir ses données.', 'ok');
      live('Restauration terminée : ' + written + ' clés, relecture identique.');
    }
    clearRecap();
    renderInventory();
    renderHealth();
  }

  /* ========================================================= 5. santé stockage */
  async function renderHealth() {
    const usageEl = $('#bUsage');
    const bar = $('#bBar');
    const fill = $('#bBarFill');
    const persistEl = $('#bPersistState');
    const warn = $('#bHealthWarn');
    if (!usageEl) return;

    if (!state.storageOk) {
      usageEl.textContent = 'Stockage local indisponible.';
      if (warn) {
        warn.hidden = false;
        warn.className = 'note-inline on bad';
        warn.textContent = 'Le navigateur refuse le stockage local (navigation privée, ' +
          'cookies bloqués ou quota à zéro). Les outils ne peuvent rien conserver : ' +
          'exporte depuis chaque outil tant que la fenêtre reste ouverte.';
      }
      if (bar) bar.hidden = true;
      if (persistEl) persistEl.textContent = '';
      $('#bPersist').disabled = true;
      return;
    }

    if (!navigator.storage || !navigator.storage.estimate) {
      usageEl.textContent = 'Ce navigateur ne communique pas son quota de stockage.';
      if (bar) bar.hidden = true;
      if (persistEl) persistEl.textContent = '';
      $('#bPersist').disabled = true;
      return;
    }

    let est;
    try { est = await navigator.storage.estimate(); }
    catch (e) { est = null; }
    if (!est) {
      usageEl.textContent = 'Quota indisponible (mesure refusée).';
      if (bar) bar.hidden = true;
      return;
    }

    const used = est.usage || 0;
    const quota = est.quota || 0;
    const p = pct(used, quota);
    usageEl.textContent = bytes(used) + ' utilisés sur ' + bytes(quota) + ' (' + p + ' %)';
    if (bar) {
      bar.hidden = false;
      fill.style.width = Math.max(1, p) + '%';
      fill.className = 'meter__fill' + (p >= 70 ? ' bad' : p >= 50 ? ' warn' : '');
      bar.setAttribute('aria-valuenow', String(p));
      bar.setAttribute('aria-valuetext', bytes(used) + ' sur ' + bytes(quota) + ', ' + p + ' %');
    }

    if (warn) {
      if (p >= 70) {
        warn.hidden = false;
        warn.className = 'note-inline on bad';
        warn.textContent = 'Stockage à ' + p + ' % : proche de la saturation. Exporte une sauvegarde ' +
          'puis supprime les enregistrements les plus anciens dans les outils concernés.';
      } else {
        warn.hidden = true;
        warn.textContent = '';
      }
    }

    if (navigator.storage.persisted) {
      let persisted = false;
      try { persisted = await navigator.storage.persisted(); } catch (e) { persisted = false; }
      persistEl.textContent = persisted
        ? 'Protection active : le navigateur ne purgera pas ces données sans ton accord.'
        : 'Protection non accordée : le navigateur peut purger ces données s\u2019il manque de place.';
      persistEl.className = 'hint ' + (persisted ? 'ok' : '');
    }
  }

  async function protect() {
    if (!navigator.storage || !navigator.storage.persist) {
      live('Ce navigateur ne permet pas de demander un stockage persistant.');
      return;
    }
    let granted = false;
    try { granted = await navigator.storage.persist(); } catch (e) { granted = false; }
    const msg = granted
      ? 'Stockage persistant accordé : les données ne seront pas purgées automatiquement.'
      : 'Le navigateur a refusé le stockage persistant. Exporte une sauvegarde régulièrement.';
    live(msg);
    note('#bHealthNote', msg, granted ? 'ok' : 'warn');
    renderHealth();
  }

  /* ================================================================== démarrage */
  function boot() {
    state.storageOk = probeStorage();

    if (!state.cryptoOk) {
      note('#bExportNote', 'WebCrypto indisponible (page non sécurisée) : ni empreinte ni chiffrement. ' +
        'Ouvre le site en https.', 'bad');
      $('#bExport').disabled = true;
      $('#bFile').disabled = true;
    }
    if (!state.storageOk) {
      $('#bExport').disabled = true;
      $('#bFile').disabled = true;
    }

    $('#bExport').addEventListener('click', () => {
      doExport().catch(e => {
        const msg = 'Export interrompu : ' + (e && e.message ? e.message : 'erreur inconnue') + '.';
        note('#bExportNote', msg, 'bad');
        live(msg);
      });
    });

    $('#bFile').addEventListener('change', onFile);
    $('#bDoRestore').addEventListener('click', askRestore);
    $('#bDlgOk').addEventListener('click', confirmRestore);
    $('#bDlgCancel').addEventListener('click', () => {
      $('#bDlg').close();
      live('Restauration annulée.');
    });
    $('#bPersist').addEventListener('click', protect);
    $('#bCancel').addEventListener('click', () => {
      clearRecap();
      note('#bRestoreNote', '', '');
      live('Sélection annulée.');
    });

    // La phrase de déchiffrement peut arriver après le choix du fichier : on
    // relit alors le fichier mémorisé (jamais de valeur conservée en mémoire).
    const retry = (function () {
      let t;
      return function () {
        clearTimeout(t);
        t = setTimeout(function () {
          if (state.file) attempt(state.file);
        }, 350);
      };
    })();
    $('#bPhraseRestore').addEventListener('input', retry);

    renderInventory();
    renderHealth();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot, { once: true });
  else boot();
})();
