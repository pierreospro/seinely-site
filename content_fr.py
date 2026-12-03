# -*- coding: utf-8 -*-
"""French content for seinely.com."""

PAGES = []


def typo(s):
    """French typography: narrow no-break spaces before high punctuation."""
    for a, b in ((" :", "\u202f:"), (" ;", "\u202f;"), (" ?", "\u202f?"), (" !", "\u202f!")):
        s = s.replace(a, b)
    return s.replace("« ", "«\u00a0").replace(" »", "\u00a0»")


# ---------------------------------------------------------------- home ------
home = """
<section class="hero">
  <div class="wrap">
    <div class="hero__grid">
      <div>
        <p class="label hero__eyebrow">Studio de produits numériques — France</p>
        <h1 class="display">Nous construisons nos logiciels. Et nous les exploitons <em>nous-mêmes</em>.</h1>
        <div class="hero__foot">
          <p class="lead">Seinely est un studio indépendant. Nous concevons des logiciels pour les particuliers et les
          entreprises — outils métier, automatisation, intelligence artificielle appliquée — puis nous les opérons de
          bout en bout.</p>
          <div class="hero__actions">
            <a class="btn btn--solid" href="/produits.html">Voir les produits
              <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4" stroke="currentColor" stroke-width="1.3"/></svg>
            </a>
            <a class="btn btn--ghost" href="/contact.html">Nous écrire</a>
          </div>
        </div>
      </div>
      <aside class="state" aria-label="État du studio">
        <p class="label label--plain">État du studio</p>
        <dl>
          <div class="state__row"><dt>Produits en développement</dt><dd>01</dd></div>
          <div class="state__row"><dt>En bêta privée</dt><dd>00</dd></div>
          <div class="state__row"><dt>Commercialisés</dt><dd>00</dd></div>
        </dl>
        <p class="state__note">Aucun chiffre inventé sur ce site. Un produit n'apparaît ici que lorsqu'il existe
        réellement, avec son état exact.</p>
      </aside>
    </div>
  </div>
  <svg class="river" width="560" height="320" viewBox="0 0 560 320" aria-hidden="true">
    <path d="M-20 250 C 80 250, 90 150, 180 150 S 280 250, 360 210 S 470 90, 580 110" stroke-width="1"/>
  </svg>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec__head">
      <p class="label">§01 — Manifeste</p>
      <div>
        <h2>Un studio, pas une agence.</h2>
        <div class="grid-2 mt-m">
          <p class="lead">La plupart des logiciels que nous utilisons ont été conçus loin de nous, pour des marchés que
          nous ne connaissons pas. Seinely fait l'inverse.</p>
          <div>
            <p>Un petit nombre de produits, choisis avec soin, construits et exploités par les mêmes personnes. Nous ne
            vendons pas de jours de développement ; nous ne distribuons pas de logiciels tiers.</p>
            <p>Nous construisons des outils que nous utilisons nous-mêmes, et nous documentons leur état réel — y compris
            ce qui ne fonctionne pas encore.</p>
            <p class="mt-s"><a class="link" href="/studio.html">Lire la méthode et les principes</a></p>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec__head">
      <p class="label">§02 — Produits</p>
      <div>
        <h2>Ce qui existe, et ce qui n'existe pas encore.</h2>
      </div>
    </div>
    <div class="ledger">
      <a class="row" href="/produits.html#fridgemind">
        <span class="row__no">01</span>
        <span class="row__name">FridgeMind<span>Application domestique</span></span>
        <p class="row__desc">Savoir ce qu'il y a dans sa cuisine, ce qui manque, et ce qu'il faut cuisiner avant que
        ça ne se perde.</p>
        <span class="row__end"><span class="chip chip--dev"><i></i>En développement</span></span>
      </a>
      <a class="row" href="/produits.html#next">
        <span class="row__no">02</span>
        <span class="row__name">Prochain produit<span>Sélection en cours</span></span>
        <p class="row__desc">Nous choisissons actuellement le prochain produit. Aucun nom, aucune date : rien n'est
        annoncé avant d'être validé auprès d'utilisateurs réels.</p>
        <span class="row__end"><span class="chip chip--plan"><i></i>En exploration</span></span>
      </a>
    </div>
    <p class="mt-m"><a class="link" href="/produits.html">Tous les produits, avec leur état exact</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec__head">
      <p class="label">§03 — Méthode</p>
      <div><h2>Quatre règles qui décident de tout le reste.</h2></div>
    </div>
    <div class="principles">
      <div class="principle">
        <span class="principle__no">Règle 01</span>
        <h3>Le problème avant le code.</h3>
        <p>Aucun produit ne démarre sans entretiens utilisateurs et preuves de douleur. Une intuition n'est pas une
        validation.</p>
      </div>
      <div class="principle">
        <span class="principle__no">Règle 02</span>
        <h3>Un produit à la fois.</h3>
        <p>Un studio indépendant n'a pas les moyens de lancer neuf produits. Il a les moyens d'en réussir un.</p>
      </div>
      <div class="principle">
        <span class="principle__no">Règle 03</span>
        <h3>Nous opérons ce que nous vendons.</h3>
        <p>Support, facturation, incidents : ce sont nos noms sur la page. Pas ceux d'un prestataire.</p>
      </div>
      <div class="principle">
        <span class="principle__no">Règle 04</span>
        <h3>Rien d'inventé.</h3>
        <p>Pas de faux témoignages, pas de logos clients, pas de chiffres gonflés. L'état de chaque produit est publié
        tel quel.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="sec__head">
      <p class="label">Positionnement</p>
      <div><h2>Ce que Seinely n'est pas.</h2></div>
    </div>
    <div class="nots">
      <div class="note-row"><span class="x">×</span><p><strong>Une agence web.</strong> Nous ne prenons pas de missions
      au forfait pour financer nos produits.</p></div>
      <div class="note-row"><span class="x">×</span><p><strong>Un revendeur.</strong> Nous ne distribuons pas de
      logiciels conçus par d'autres.</p></div>
      <div class="note-row"><span class="x">×</span><p><strong>Une page « coming soon ».</strong> Ce site décrit un
      travail réel et un état réel, pas une intention.</p></div>
      <div class="note-row"><span class="x">×</span><p><strong>Un projet de jeu vidéo.</strong> Le jeu est une piste
      lointaine, pas une activité actuelle.</p></div>
    </div>
  </div>
</section>

<section class="statement">
  <div class="wrap reveal">
    <p class="label">Règle interne</p>
    <blockquote>« Un produit qu'on ne peut pas expliquer en une phrase n'est pas encore un produit. »</blockquote>
    <cite>— Seinely, note de studio</cite>
  </div>
</section>

<section class="band">
  <div class="wrap band__grid">
    <h2>Vous construisez quelque chose, ou vous voulez suivre ce qu'on construit ?</h2>
    <div>
      <p class="small">Une seule adresse, lue par la personne qui écrit le code.</p>
      <a class="mail" href="mailto:contact@seinely.com">contact@seinely.com</a>
    </div>
  </div>
</section>
"""

# ------------------------------------------------------------ products ------
products = """
<header class="phead">
  <div class="wrap">
    <p class="label">Produits</p>
    <h1>Quatre états, aucun flou.</h1>
    <p>Chaque produit est publié avec son état exact. Un produit en développement n'est pas un produit disponible ;
    une piste n'est pas une promesse.</p>
  </div>
</header>

<section class="section section--tight">
  <div class="wrap">
    <div class="grid-4">
      <div class="principle" style="border-left:1px solid var(--line)">
        <span class="principle__no">État 01</span>
        <h3 style="font-size:1.15rem">En développement</h3>
        <p>Construit, testé en interne. Pas encore ouvert à l'extérieur.</p>
      </div>
      <div class="principle">
        <span class="principle__no">État 02</span>
        <h3 style="font-size:1.15rem">Bêta privée</h3>
        <p>Ouvert à un petit groupe d'utilisateurs, sur invitation.</p>
      </div>
      <div class="principle">
        <span class="principle__no">État 03</span>
        <h3 style="font-size:1.15rem">En ligne</h3>
        <p>Commercialisé, avec un prix public et un support.</p>
      </div>
      <div class="principle">
        <span class="principle__no">État 04</span>
        <h3 style="font-size:1.15rem">En exploration</h3>
        <p>À l'étude. Pas de nom public, pas de date annoncée.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec__head">
      <p class="label">Le portefeuille</p>
      <div><h2>Un produit en construction, un produit en sélection.</h2></div>
    </div>

    <article id="fridgemind" style="border-top:1px solid var(--ink);padding-top:clamp(24px,3vw,36px)">
      <div class="grid-2" style="align-items:start">
        <div>
          <p class="label label--plain" style="margin-bottom:14px"><span class="chip chip--dev"><i></i>En développement</span></p>
          <h3 class="display" style="font-size:clamp(2rem,4vw,3rem)">FridgeMind</h3>
          <p class="small" style="margin-top:10px">Application domestique · web · français et anglais</p>
        </div>
        <div>
          <p class="lead">Arrêter de gérer son frigo de mémoire : savoir ce qu'on a, ce qui manque, et ce qu'il faut
          cuisiner en priorité avant que ça ne se perde.</p>
          <p>FridgeMind est en cours de développement. Il n'est pas encore ouvert au public et aucune date d'ouverture
          n'est annoncée. Cette page sera mise à jour le jour où le produit sera réellement accessible.</p>
          <dl class="mt-s" style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line)">
            <div style="background:var(--paper);padding:12px 14px"><dt class="label label--plain" style="font-size:9.5px">Plateforme</dt><dd style="margin:4px 0 0;font-size:.92rem">Application web</dd></div>
            <div style="background:var(--paper);padding:12px 14px"><dt class="label label--plain" style="font-size:9.5px">Accès</dt><dd style="margin:4px 0 0;font-size:.92rem">Fermé pour l'instant</dd></div>
            <div style="background:var(--paper);padding:12px 14px"><dt class="label label--plain" style="font-size:9.5px">Site public</dt><dd style="margin:4px 0 0;font-size:.92rem">À venir</dd></div>
            <div style="background:var(--paper);padding:12px 14px"><dt class="label label--plain" style="font-size:9.5px">Tarif</dt><dd style="margin:4px 0 0;font-size:.92rem">Non annoncé</dd></div>
          </dl>
        </div>
      </div>
    </article>

    <article id="next" style="border-top:1px solid var(--line);margin-top:clamp(36px,5vw,60px);padding-top:clamp(24px,3vw,36px)">
      <div class="grid-2" style="align-items:start">
        <div>
          <p class="label label--plain" style="margin-bottom:14px"><span class="chip chip--plan"><i></i>En exploration</span></p>
          <h3 class="display" style="font-size:clamp(2rem,4vw,3rem)">Le prochain produit</h3>
          <p class="small" style="margin-top:10px">En cours de sélection</p>
        </div>
        <div>
          <p class="lead">Nous comparons plusieurs pistes — outils pour indépendants, assistants personnels — sur la
          douleur réelle, la volonté de payer et le coût de construction.</p>
          <p>Le prochain produit ne sera annoncé qu'une fois le problème vérifié auprès d'utilisateurs réels. Il n'a
          donc ni nom public, ni date, ni page dédiée. C'est volontaire : un produit annoncé trop tôt devient une
          promesse.</p>
          <p class="mt-s"><a class="link" href="/contact.html">Suggérer un problème à résoudre</a></p>
        </div>
      </div>
    </article>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec__head">
      <p class="label">Sélection</p>
      <div><h2>Comment nous choisissons un produit.</h2></div>
    </div>
    <div class="principles">
      <div class="principle"><span class="principle__no">Critère 01</span><h3>Une douleur fréquente</h3><p>Un problème rencontré chaque semaine, pas une fois par an.</p></div>
      <div class="principle"><span class="principle__no">Critère 02</span><h3>Un segment joignable</h3><p>Des utilisateurs qu'on peut contacter directement, sans budget publicitaire.</p></div>
      <div class="principle"><span class="principle__no">Critère 03</span><h3>Un MVP étroit</h3><p>Une première version utile en quelques semaines, pas en quelques années.</p></div>
      <div class="principle"><span class="principle__no">Critère 04</span><h3>Un revenu récurrent plausible</h3><p>Quelqu'un accepterait de payer chaque mois pour ne plus avoir ce problème.</p></div>
      <div class="principle"><span class="principle__no">Critère 05</span><h3>Un coût maîtrisé</h3><p>Pas de dépendance à un partenaire réglementé, pas d'infrastructure hors de prix pour démarrer.</p></div>
      <div class="principle"><span class="principle__no">Critère 06</span><h3>Une différence claire</h3><p>Une raison précise de préférer ce produit à l'outil déjà installé.</p></div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap band__grid">
    <h2>Un produit à suivre, un problème à signaler ?</h2>
    <div>
      <p class="small">Écrivez-nous : les messages arrivent directement au studio.</p>
      <a class="mail" href="mailto:contact@seinely.com">contact@seinely.com</a>
    </div>
  </div>
</section>
"""

# -------------------------------------------------------------- studio ------
studio = """
<header class="phead">
  <div class="wrap">
    <p class="label">Le studio</p>
    <h1>Petit, indépendant, responsable de ce qu'il publie.</h1>
    <p>Seinely est un studio de produits numériques basé en France. Nous créons des logiciels que nous utilisons
    nous-mêmes, pour les particuliers comme pour les entreprises.</p>
  </div>
</header>

<section class="section">
  <div class="wrap">
    <div class="grid-2">
      <div>
        <p class="label">Pourquoi indépendant</p>
        <h2 style="font-family:var(--serif);font-size:clamp(1.7rem,3vw,2.4rem);line-height:1.05;margin-top:18px">
        Décider de ce qu'on construit, et de quand on l'arrête.</h2>
      </div>
      <div class="prose">
        <p>Un studio indépendant ne dépend ni d'un client unique, ni d'un objectif de croissance fixé par quelqu'un
        d'autre. Cette liberté a un prix : nous devons être rentables par nos produits, pas par des missions.</p>
        <p>C'est la contrainte que nous avons choisie. Elle impose de construire peu, de construire bien, et de
        s'occuper soi-même de ce qui casse.</p>
        <p>Seinely n'est pas un projet de jeu vidéo, ni une agence déguisée en éditeur. C'est une maison de logiciels :
        quelques produits, une même exigence, et un interlocuteur unique.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="grid-2">
      <div>
        <p class="label">Intelligence artificielle</p>
        <h2 style="font-family:var(--serif);font-size:clamp(1.7rem,3vw,2.4rem);line-height:1.05;margin-top:18px">
        Un moyen, pas un argument.</h2>
      </div>
      <div class="prose">
        <p>Nous utilisons l'IA là où elle réduit réellement le travail : tri, recherche, rédaction, automatisation,
        assistance. Quand une règle simple fait mieux, nous écrivons la règle.</p>
        <p>Aucun produit ne sera présenté comme « propulsé par l'IA » pour la seule raison que c'est dans le titre. Ce
        qui compte, c'est ce que l'utilisateur n'a plus à faire à la main.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec__head">
      <p class="label">Chronologie</p>
      <div><h2>Où nous en sommes.</h2></div>
    </div>
    <div style="border-top:1px solid var(--ink)">
      <div class="note-row" style="grid-template-columns:110px minmax(0,1fr)"><span class="mono" style="color:var(--muted)">2026</span><p>Création de Seinely : nom, domaines, structure et principes de travail.</p></div>
      <div class="note-row" style="grid-template-columns:110px minmax(0,1fr)"><span class="mono" style="color:var(--muted)">2026</span><p>Développement du premier produit, FridgeMind.</p></div>
      <div class="note-row" style="grid-template-columns:110px minmax(0,1fr)"><span class="mono" style="color:var(--muted)">2026</span><p>Mise en ligne de ce site, avec l'état réel des produits.</p></div>
      <div class="note-row" style="grid-template-columns:110px minmax(0,1fr)"><span class="mono" style="color:var(--muted)">Ensuite</span><p>Valider le prochain produit auprès d'utilisateurs avant d'écrire la première ligne de code.</p></div>
    </div>
    <p class="small mt-m" style="max-width:52ch">Aucun jalon passé n'est présenté comme une réussite commerciale : le studio n'a pas encore de produit
    commercialisé. Nous préférons l'écrire que le laisser croire.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="grid-2">
      <div>
        <p class="label">L'entreprise</p>
        <h2 style="font-family:var(--serif);font-size:clamp(1.7rem,3vw,2.4rem);line-height:1.05;margin-top:18px">
        Ce qui est vérifiable, et ce qui ne l'est pas encore.</h2>
      </div>
      <div>
        <dl style="border-top:1px solid var(--ink);margin:0">
          <div class="state__row"><dt>Nom commercial</dt><dd style="font-family:var(--sans);font-size:.95rem">Seinely</dd></div>
          <div class="state__row"><dt>Activité</dt><dd style="font-family:var(--sans);font-size:.95rem">Édition de logiciels</dd></div>
          <div class="state__row"><dt>Implantation</dt><dd style="font-family:var(--sans);font-size:.95rem">France</dd></div>
          <div class="state__row"><dt>Forme juridique</dt><dd style="font-family:var(--sans);font-size:.95rem">En cours de finalisation</dd></div>
          <div class="state__row"><dt>Contact</dt><dd style="font-family:var(--sans);font-size:.95rem"><a class="link" href="mailto:contact@seinely.com">contact@seinely.com</a></dd></div>
        </dl>
        <p class="small" style="margin-top:16px;max-width:44ch">Aucun numéro d'immatriculation, aucune adresse et aucun
        représentant légal ne sont publiés tant qu'ils ne sont pas vérifiés. Les mentions légales indiquent les champs
        restant à compléter.</p>
      </div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap band__grid">
    <h2>Une question sur la méthode, un partenariat, une bêta ?</h2>
    <div>
      <p class="small">Une seule adresse, lue par la personne qui construit les produits.</p>
      <a class="mail" href="mailto:contact@seinely.com">contact@seinely.com</a>
    </div>
  </div>
</section>
"""

# ------------------------------------------------------------- contact ------
contact = """
<header class="phead">
  <div class="wrap">
    <p class="label">Contact</p>
    <h1>Une adresse, lue par la personne qui construit les produits.</h1>
    <p>Partenariat, presse, accès bêta ou simple question : écrivez-nous. Les messages arrivent directement dans la
    boîte du studio.</p>
  </div>
</header>

<section class="section">
  <div class="wrap contact">
    <div>
      <a class="contact__mail" href="mailto:contact@seinely.com">contact@seinely.com</a>
      <p style="margin-top:10px"><button class="copy" type="button" data-copy="contact@seinely.com" data-copied="Adresse copiée">Copier l'adresse</button></p>
      <hr class="rule mt-m">
      <div class="mt-m">
        <p class="label">Ce qui aide une réponse utile</p>
        <ul class="mt-s" style="display:grid;gap:10px">
          <li class="small">Le produit concerné, s'il y en a un.</li>
          <li class="small">Ce que vous essayez de faire, et ce qui bloque.</li>
          <li class="small">Si vous écrivez pour un accès bêta : le contexte d'usage.</li>
        </ul>
      </div>
      <p class="small mt-m" style="max-width:40ch">Nous répondons généralement en quelques jours ouvrés. Aucune
      promesse de délai n'est affichée, parce qu'une petite structure ne peut pas la tenir.</p>
    </div>
    <div>
      <form class="form" data-mailto="contact@seinely.com" data-subject="Seinely — contact">
        <div class="field">
          <label for="f-name">Nom</label>
          <input id="f-name" name="name" type="text" autocomplete="name" placeholder="Votre nom" required>
        </div>
        <div class="field">
          <label for="f-email">E-mail</label>
          <input id="f-email" name="email" type="email" autocomplete="email" placeholder="vous@exemple.com" required>
        </div>
        <div class="field">
          <label for="f-message">Message</label>
          <textarea id="f-message" name="message" placeholder="Ce que vous voulez nous dire." required></textarea>
        </div>
        <button class="btn btn--solid" type="submit">Ouvrir dans ma messagerie
          <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4" stroke="currentColor" stroke-width="1.3"/></svg>
        </button>
        <p class="form__note">Ce formulaire n'envoie rien à un serveur : il ouvre votre logiciel de messagerie avec le
        message prérempli. Aucune donnée n'est collectée, ni stockée, ni transmise à un tiers.</p>
      </form>
    </div>
  </div>
</section>
"""

# --------------------------------------------------------------- legal ------
legal = """
<header class="phead">
  <div class="wrap">
    <p class="label">Informations légales</p>
    <h1>Mentions légales</h1>
    <p>Éditeur, hébergement et propriété intellectuelle du site seinely.com.</p>
  </div>
</header>

<section class="section">
  <div class="wrap">
    <div class="notice">
      <p><strong>Brouillon à faire relire.</strong> Les champs surlignés doivent être complétés avec les informations
      réelles de l'entreprise avant publication. Ce document n'a pas été validé juridiquement et ne remplace pas la
      relecture d'un professionnel.</p>
    </div>
    <div class="prose">
      <h2>1. Éditeur du site</h2>
      <p>Le site <strong>seinely.com</strong> est édité par Seinely, studio de produits numériques.</p>
      <ul>
        <li>Dénomination : <span class="fill">à compléter</span></li>
        <li>Forme juridique : <span class="fill">à compléter</span></li>
        <li>Capital social : <span class="fill">à compléter si applicable</span></li>
        <li>Siège social : <span class="fill">adresse à compléter</span></li>
        <li>SIREN / SIRET : <span class="fill">à compléter</span></li>
        <li>Immatriculation RCS : <span class="fill">à compléter si applicable</span></li>
        <li>N° de TVA intracommunautaire : <span class="fill">à compléter si applicable</span></li>
        <li>Directeur de la publication : <span class="fill">à compléter</span></li>
        <li>Contact : <a href="mailto:contact@seinely.com">contact@seinely.com</a></li>
      </ul>

      <h2>2. Hébergement</h2>
      <p>Le site est hébergé par IONOS.</p>
      <ul>
        <li>Raison sociale : IONOS <span class="fill">entité contractante à préciser</span></li>
        <li>Adresse : <span class="fill">adresse de l'hébergeur à compléter</span></li>
        <li>Téléphone : <span class="fill">à compléter</span></li>
      </ul>

      <h2>3. Propriété intellectuelle</h2>
      <p>L'ensemble des contenus du site — textes, identité visuelle, interface, code — est protégé par le droit
      d'auteur et reste la propriété de Seinely, sauf mention contraire. Toute reproduction ou représentation, totale
      ou partielle, sans autorisation écrite préalable est interdite.</p>

      <h2>4. Responsabilité</h2>
      <p>Les informations publiées sur ce site décrivent l'état réel des produits à leur date de mise à jour. Elles
      ne constituent ni une offre commerciale, ni un engagement contractuel. Seinely ne peut être tenue responsable
      des dommages indirects résultant de l'utilisation du site.</p>
      <p>Les liens externes sont fournis à titre informatif ; Seinely n'exerce aucun contrôle sur leur contenu.</p>

      <h2>5. Données personnelles</h2>
      <p>Le traitement des données est décrit dans la <a href="/confidentialite.html">politique de confidentialité</a>.
      Ce site ne dépose aucun cookie et n'utilise aucun outil de mesure d'audience.</p>

      <h2>6. Droit applicable</h2>
      <p>Le présent site est soumis au droit français. En cas de litige, et à défaut de résolution amiable, les
      tribunaux français sont compétents.</p>

      <p class="small mt-l">Dernière mise à jour : 3 décembre 2026.</p>
    </div>
  </div>
</section>
"""

# ------------------------------------------------------------- privacy ------
privacy = """
<header class="phead">
  <div class="wrap">
    <p class="label">Données personnelles</p>
    <h1>Politique de confidentialité</h1>
    <p>Ce site ne collecte presque rien. Voici exactement quoi, et pourquoi.</p>
  </div>
</header>

<section class="section">
  <div class="wrap">
    <div class="notice">
      <p><strong>Brouillon à faire relire.</strong> Ce document décrit le fonctionnement réel du site, mais doit être
      complété avec l'identité de l'éditeur et validé avant publication.</p>
    </div>
    <div class="prose">
      <h2>1. Responsable du traitement</h2>
      <p>Seinely, <span class="fill">dénomination et siège à compléter</span> — contact :
      <a href="mailto:contact@seinely.com">contact@seinely.com</a>.</p>

      <h2>2. Ce que ce site ne fait pas</h2>
      <ul>
        <li>Aucun cookie n'est déposé, ni technique, ni analytique, ni publicitaire.</li>
        <li>Aucun outil de mesure d'audience n'est installé.</li>
        <li>Aucune ressource n'est chargée depuis un domaine tiers : les polices de caractères sont hébergées sur ce
        serveur.</li>
        <li>Aucun formulaire ne transmet de données à un serveur : le formulaire de contact ouvre votre logiciel de
        messagerie.</li>
      </ul>

      <h2>3. Les données que nous recevons</h2>
      <p>Les seules données traitées sont celles que vous nous envoyez volontairement par e-mail : votre adresse, votre
      nom si vous le précisez, et le contenu de votre message.</p>
      <p><strong>Finalité :</strong> répondre à votre message et, le cas échéant, donner suite à l'échange.
      <strong>Base légale :</strong> votre démarche volontaire (intérêt légitime à répondre à une sollicitation).</p>
      <p><strong>Conservation :</strong> le temps nécessaire à l'échange, puis suppression au plus tard
      <span class="fill">durée à valider — 12 mois suggérés</span> après le dernier contact, sauf obligation légale
      contraire.</p>

      <h2>4. Destinataires</h2>
      <p>Vos messages ne sont ni revendus, ni transmis à des partenaires, ni utilisés pour du marketing. Ils sont
      accessibles à la personne qui exploite le studio et, le cas échéant, à son hébergeur de messagerie agissant comme
      sous-traitant.</p>
      <p>Aucun transfert de données hors de l'Union européenne n'est organisé par ce site.</p>

      <h2>5. Vos droits</h2>
      <p>Conformément au Règlement général sur la protection des données (RGPD) et à la loi Informatique et Libertés,
      vous disposez d'un droit d'accès, de rectification, d'effacement, de limitation, d'opposition et de portabilité.
      Pour l'exercer : <a href="mailto:contact@seinely.com">contact@seinely.com</a>.</p>
      <p>Vous pouvez également introduire une réclamation auprès de la CNIL :
      <a href="https://www.cnil.fr" rel="noopener">cnil.fr</a>.</p>

      <h2>6. Sécurité</h2>
      <p>Le site est servi en HTTPS. Les échanges par e-mail sont protégés par les mécanismes standards du transport
      de messagerie ; ils ne bénéficient pas d'un chiffrement de bout en bout.</p>

      <h2>7. Modifications</h2>
      <p>Cette politique peut évoluer avec le site. La date de dernière mise à jour figure ci-dessous.</p>

      <p class="small mt-l">Dernière mise à jour : 3 décembre 2026.</p>
    </div>
  </div>
</section>
"""

PAGES = [
    dict(key="home", title="Seinely — Studio de produits numériques indépendant",
         desc="Seinely est un studio indépendant basé en France. Nous concevons, construisons et exploitons nos propres logiciels : outils métier, automatisation, intelligence artificielle appliquée.",
         body=home),
    dict(key="products", title="Produits — Seinely",
         desc="L'état exact de chaque produit Seinely : en développement, en bêta privée, en ligne ou en exploration. Aucun produit annoncé avant d'exister.",
         body=products),
    dict(key="studio", title="Le studio — Seinely",
         desc="Un studio de produits numériques indépendant, basé en France. Notre méthode, nos principes, et l'état réel de l'entreprise.",
         body=studio),
    dict(key="contact", title="Contact — Seinely",
         desc="Écrire à Seinely : partenariat, presse, accès bêta ou question. Une seule adresse, lue par la personne qui construit les produits.",
         body=contact),
    dict(key="legal", title="Mentions légales — Seinely",
         desc="Éditeur, hébergement, propriété intellectuelle et responsabilité du site seinely.com.",
         body=legal),
    dict(key="privacy", title="Politique de confidentialité — Seinely",
         desc="Ce que le site collecte, ce qu'il ne collecte pas, et comment exercer vos droits RGPD.",
         body=privacy),
]

for _p in PAGES:
    _p["body"] = typo(_p["body"])
