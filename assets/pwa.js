/* ==========================================================================
   Seinely — enregistrement du service worker (/assets/pwa.js)
   --------------------------------------------------------------------------
   Défensif par construction : si le navigateur ne connaît pas serviceWorker,
   si la page est ouverte en file:// ou si /sw.js a disparu du déploiement, il
   ne se passe rien et aucune erreur n'apparaît dans la console. Le site ne
   dépend jamais du worker : c'est un bonus de vitesse et de hors-ligne.
   ========================================================================== */
(function () {
  'use strict';

  if (!('serviceWorker' in navigator)) return;

  // http n'est autorisé par les navigateurs que pour localhost / 127.0.0.1.
  // On enregistre quand même dans ce cas : c'est le seul moyen de mesurer le
  // comportement hors ligne avant la mise en ligne.
  const local = location.hostname === 'localhost' || location.hostname === '127.0.0.1';
  if (location.protocol !== 'https:' && !(location.protocol === 'http:' && local)) return;

  function register() {
    // Le worker appelle skipWaiting() à l'installation : aucun état « en
    // attente » ne subsiste, donc pas de rechargement à orchestrer ici.
    navigator.serviceWorker.register('/sw.js', { scope: '/' })
      .catch(function () { /* /sw.js absent ou enregistrement refusé : on ignore */ });
  }

  if (document.readyState === 'complete') register();
  else window.addEventListener('load', register, { once: true });
})();
