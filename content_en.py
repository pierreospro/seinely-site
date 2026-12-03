# -*- coding: utf-8 -*-
"""English content for seinely.com."""

PAGES = []

home = """
<section class="hero">
  <div class="wrap">
    <div class="hero__grid">
      <div>
        <p class="label hero__eyebrow">Software product studio — France</p>
        <h1 class="display">We build our own software. And we run it <em>ourselves</em>.</h1>
        <div class="hero__foot">
          <p class="lead">Seinely is an independent studio. We design software for people and businesses — business
          tools, automation, applied artificial intelligence — and then we operate it end to end.</p>
          <div class="hero__actions">
            <a class="btn btn--solid" href="/en/products.html">See the products
              <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4" stroke="currentColor" stroke-width="1.3"/></svg>
            </a>
            <a class="btn btn--ghost" href="/en/contact.html">Get in touch</a>
          </div>
        </div>
      </div>
      <aside class="state" aria-label="Studio status">
        <p class="label label--plain">Studio status</p>
        <dl>
          <div class="state__row"><dt>In development</dt><dd>01</dd></div>
          <div class="state__row"><dt>Private beta</dt><dd>00</dd></div>
          <div class="state__row"><dt>On the market</dt><dd>00</dd></div>
        </dl>
        <p class="state__note">No invented numbers on this site. A product appears here only once it actually exists,
        with its real status.</p>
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
      <p class="label">§01 — Manifesto</p>
      <div>
        <h2>A studio, not an agency.</h2>
        <div class="grid-2 mt-m">
          <p class="lead">Most of the software we use was designed far away from us, for markets we don't know.
          Seinely does the opposite.</p>
          <div>
            <p>A small number of products, chosen carefully, built and operated by the same people. We don't sell
            development days, and we don't resell other people's software.</p>
            <p>We build tools we use ourselves, and we document their real state — including what doesn't work yet.</p>
            <p class="mt-s"><a class="link" href="/en/studio.html">Read the method and the principles</a></p>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec__head">
      <p class="label">§02 — Products</p>
      <div><h2>What exists, and what does not exist yet.</h2></div>
    </div>
    <div class="ledger">
      <a class="row" href="/en/products.html#fridgemind">
        <span class="row__no">01</span>
        <span class="row__name">FridgeMind<span>Household app</span></span>
        <p class="row__desc">Know what's in your kitchen, what's missing, and what to cook before it goes to waste.</p>
        <span class="row__end"><span class="chip chip--dev"><i></i>In development</span></span>
      </a>
      <a class="row" href="/en/products.html#next">
        <span class="row__no">02</span>
        <span class="row__name">Next product<span>Under selection</span></span>
        <p class="row__desc">We're choosing the next product now. No name, no date: nothing is announced before it has
        been validated with real users.</p>
        <span class="row__end"><span class="chip chip--plan"><i></i>Exploring</span></span>
      </a>
    </div>
    <p class="mt-m"><a class="link" href="/en/products.html">All products, with their exact status</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec__head">
      <p class="label">§03 — Method</p>
      <div><h2>Four rules that decide everything else.</h2></div>
    </div>
    <div class="principles">
      <div class="principle"><span class="principle__no">Rule 01</span><h3>The problem before the code.</h3>
        <p>No product starts without user interviews and evidence of pain. An intuition is not validation.</p></div>
      <div class="principle"><span class="principle__no">Rule 02</span><h3>One product at a time.</h3>
        <p>An independent studio can't launch nine products. It can make one work.</p></div>
      <div class="principle"><span class="principle__no">Rule 03</span><h3>We operate what we sell.</h3>
        <p>Support, billing, incidents: our names are on the page, not a subcontractor's.</p></div>
      <div class="principle"><span class="principle__no">Rule 04</span><h3>Nothing invented.</h3>
        <p>No fake testimonials, no customer logos, no inflated numbers. Every product's status is published as it is.</p></div>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="sec__head">
      <p class="label">Positioning</p>
      <div><h2>What Seinely is not.</h2></div>
    </div>
    <div class="nots">
      <div class="note-row"><span class="x">×</span><p><strong>A web agency.</strong> We don't take fixed-scope client
      work to fund our products.</p></div>
      <div class="note-row"><span class="x">×</span><p><strong>A reseller.</strong> We don't distribute software built
      by others.</p></div>
      <div class="note-row"><span class="x">×</span><p><strong>A coming-soon page.</strong> This site describes real
      work and a real status, not an intention.</p></div>
      <div class="note-row"><span class="x">×</span><p><strong>A game project.</strong> Games are a distant
      possibility, not current activity.</p></div>
    </div>
  </div>
</section>

<section class="statement">
  <div class="wrap reveal">
    <p class="label">Internal rule</p>
    <blockquote>“A product you can't explain in one sentence isn't a product yet.”</blockquote>
    <cite>— Seinely studio note</cite>
  </div>
</section>

<section class="band">
  <div class="wrap band__grid">
    <h2>Building something, or want to follow what we build?</h2>
    <div>
      <p class="small">One address, read by the person writing the code.</p>
      <a class="mail" href="mailto:contact@seinely.com">contact@seinely.com</a>
    </div>
  </div>
</section>
"""

products = """
<header class="phead">
  <div class="wrap">
    <p class="label">Products</p>
    <h1>Four statuses, no blur.</h1>
    <p>Every product is published with its exact status. A product in development is not a product available; a lead
    is not a promise.</p>
  </div>
</header>

<section class="section section--tight">
  <div class="wrap">
    <div class="grid-4">
      <div class="principle" style="border-left:1px solid var(--line)">
        <span class="principle__no">Status 01</span><h3 style="font-size:1.15rem">In development</h3>
        <p>Built, tested internally. Not open yet.</p>
      </div>
      <div class="principle">
        <span class="principle__no">Status 02</span><h3 style="font-size:1.15rem">Private beta</h3>
        <p>Open to a small group of users, by invitation.</p>
      </div>
      <div class="principle">
        <span class="principle__no">Status 03</span><h3 style="font-size:1.15rem">Live</h3>
        <p>On the market, with public pricing and support.</p>
      </div>
      <div class="principle">
        <span class="principle__no">Status 04</span><h3 style="font-size:1.15rem">Exploring</h3>
        <p>Being studied. No public name, no announced date.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec__head">
      <p class="label">Portfolio</p>
      <div><h2>One product being built, one being chosen.</h2></div>
    </div>

    <article id="fridgemind" style="border-top:1px solid var(--ink);padding-top:clamp(24px,3vw,36px)">
      <div class="grid-2" style="align-items:start">
        <div>
          <p class="label label--plain" style="margin-bottom:14px"><span class="chip chip--dev"><i></i>In development</span></p>
          <h3 class="display" style="font-size:clamp(2rem,4vw,3rem)">FridgeMind</h3>
          <p class="small" style="margin-top:10px">Household app · web · French and English</p>
        </div>
        <div>
          <p class="lead">Stop running your fridge from memory: know what you have, what's missing, and what to cook
          first before it goes to waste.</p>
          <p>FridgeMind is in development. It isn't open to the public and no launch date is announced. This page will
          be updated the day the product is genuinely available.</p>
          <dl class="mt-s" style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line)">
            <div style="background:var(--paper);padding:12px 14px"><dt class="label label--plain" style="font-size:9.5px">Platform</dt><dd style="margin:4px 0 0;font-size:.92rem">Web app</dd></div>
            <div style="background:var(--paper);padding:12px 14px"><dt class="label label--plain" style="font-size:9.5px">Access</dt><dd style="margin:4px 0 0;font-size:.92rem">Closed for now</dd></div>
            <div style="background:var(--paper);padding:12px 14px"><dt class="label label--plain" style="font-size:9.5px">Public site</dt><dd style="margin:4px 0 0;font-size:.92rem">Coming later</dd></div>
            <div style="background:var(--paper);padding:12px 14px"><dt class="label label--plain" style="font-size:9.5px">Pricing</dt><dd style="margin:4px 0 0;font-size:.92rem">Not announced</dd></div>
          </dl>
        </div>
      </div>
    </article>

    <article id="next" style="border-top:1px solid var(--line);margin-top:clamp(36px,5vw,60px);padding-top:clamp(24px,3vw,36px)">
      <div class="grid-2" style="align-items:start">
        <div>
          <p class="label label--plain" style="margin-bottom:14px"><span class="chip chip--plan"><i></i>Exploring</span></p>
          <h3 class="display" style="font-size:clamp(2rem,4vw,3rem)">The next product</h3>
          <p class="small" style="margin-top:10px">Under selection</p>
        </div>
        <div>
          <p class="lead">We're comparing several directions — tools for freelancers, personal assistants — on real
          pain, willingness to pay and cost to build.</p>
          <p>The next product will only be announced once the problem has been validated with real users. So it has no
          public name, no date, no dedicated page. That's deliberate: a product announced too early becomes a
          promise.</p>
          <p class="mt-s"><a class="link" href="/en/contact.html">Suggest a problem worth solving</a></p>
        </div>
      </div>
    </article>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec__head">
      <p class="label">Selection</p>
      <div><h2>How we choose a product.</h2></div>
    </div>
    <div class="principles">
      <div class="principle"><span class="principle__no">Criterion 01</span><h3>Frequent pain</h3><p>A problem faced every week, not once a year.</p></div>
      <div class="principle"><span class="principle__no">Criterion 02</span><h3>A reachable segment</h3><p>Users we can contact directly, without an ad budget.</p></div>
      <div class="principle"><span class="principle__no">Criterion 03</span><h3>A narrow MVP</h3><p>A useful first version in weeks, not years.</p></div>
      <div class="principle"><span class="principle__no">Criterion 04</span><h3>Plausible recurring revenue</h3><p>Someone would pay monthly to stop having this problem.</p></div>
      <div class="principle"><span class="principle__no">Criterion 05</span><h3>Controlled cost</h3><p>No dependency on a regulated partner, no expensive infrastructure to start.</p></div>
      <div class="principle"><span class="principle__no">Criterion 06</span><h3>A clear difference</h3><p>A precise reason to prefer this over the tool already installed.</p></div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap band__grid">
    <h2>A product to follow, a problem to report?</h2>
    <div>
      <p class="small">Write to us — messages go straight to the studio.</p>
      <a class="mail" href="mailto:contact@seinely.com">contact@seinely.com</a>
    </div>
  </div>
</section>
"""

studio = """
<header class="phead">
  <div class="wrap">
    <p class="label">The studio</p>
    <h1>Small, independent, accountable for what it publishes.</h1>
    <p>Seinely is a software product studio based in France. We build software we use ourselves, for individuals and
    for businesses.</p>
  </div>
</header>

<section class="section">
  <div class="wrap">
    <div class="grid-2">
      <div>
        <p class="label">Why independent</p>
        <h2 style="font-family:var(--serif);font-size:clamp(1.7rem,3vw,2.4rem);line-height:1.05;margin-top:18px">
        Deciding what to build, and when to stop.</h2>
      </div>
      <div class="prose">
        <p>An independent studio depends neither on a single client nor on a growth target set by someone else. That
        freedom has a price: we have to be profitable through our products, not through client work.</p>
        <p>That constraint is the one we chose. It forces us to build few things, build them properly, and handle
        ourselves whatever breaks.</p>
        <p>Seinely is not a game project, and not an agency dressed up as a publisher. It's a software house: a few
        products, one standard, one person to talk to.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="grid-2">
      <div>
        <p class="label">Artificial intelligence</p>
        <h2 style="font-family:var(--serif);font-size:clamp(1.7rem,3vw,2.4rem);line-height:1.05;margin-top:18px">
        A means, not an argument.</h2>
      </div>
      <div class="prose">
        <p>We use AI where it genuinely reduces work: sorting, search, drafting, automation, assistance. When a simple
        rule does better, we write the rule.</p>
        <p>No product will be presented as “AI-powered” just because it's in the title. What counts is what the user no
        longer has to do by hand.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec__head">
      <p class="label">Timeline</p>
      <div><h2>Where we are.</h2></div>
    </div>
    <div style="border-top:1px solid var(--ink)">
      <div class="note-row" style="grid-template-columns:110px minmax(0,1fr)"><span class="mono" style="color:var(--muted)">2026</span><p>Seinely is created: name, domains, structure and working principles.</p></div>
      <div class="note-row" style="grid-template-columns:110px minmax(0,1fr)"><span class="mono" style="color:var(--muted)">2026</span><p>Development of the first product, FridgeMind.</p></div>
      <div class="note-row" style="grid-template-columns:110px minmax(0,1fr)"><span class="mono" style="color:var(--muted)">2026</span><p>This site goes live, with the real status of the products.</p></div>
      <div class="note-row" style="grid-template-columns:110px minmax(0,1fr)"><span class="mono" style="color:var(--muted)">Next</span><p>Validate the next product with users before writing the first line of code.</p></div>
    </div>
    <p class="small mt-m" style="max-width:52ch">No past milestone is presented as a commercial success: the studio
    doesn't have a product on the market yet. We'd rather write it than imply otherwise.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="grid-2">
      <div>
        <p class="label">The company</p>
        <h2 style="font-family:var(--serif);font-size:clamp(1.7rem,3vw,2.4rem);line-height:1.05;margin-top:18px">
        What can be verified, and what can't yet.</h2>
      </div>
      <div>
        <dl style="border-top:1px solid var(--ink);margin:0">
          <div class="state__row"><dt>Trading name</dt><dd style="font-family:var(--sans);font-size:.95rem">Seinely</dd></div>
          <div class="state__row"><dt>Activity</dt><dd style="font-family:var(--sans);font-size:.95rem">Software publishing</dd></div>
          <div class="state__row"><dt>Based in</dt><dd style="font-family:var(--sans);font-size:.95rem">France</dd></div>
          <div class="state__row"><dt>Legal form</dt><dd style="font-family:var(--sans);font-size:.95rem">Being finalised</dd></div>
          <div class="state__row"><dt>Contact</dt><dd style="font-family:var(--sans);font-size:.95rem"><a class="link" href="mailto:contact@seinely.com">contact@seinely.com</a></dd></div>
        </dl>
        <p class="small" style="margin-top:16px;max-width:44ch">No registration number, address or legal representative
        is published until it is verified. The legal notice lists the fields still to be completed.</p>
      </div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap band__grid">
    <h2>A question about the method, a partnership, a beta?</h2>
    <div>
      <p class="small">One address, read by the person building the products.</p>
      <a class="mail" href="mailto:contact@seinely.com">contact@seinely.com</a>
    </div>
  </div>
</section>
"""

contact = """
<header class="phead">
  <div class="wrap">
    <p class="label">Contact</p>
    <h1>One address, read by the person building the products.</h1>
    <p>Partnership, press, beta access or a simple question: write to us. Messages land directly in the studio inbox.</p>
  </div>
</header>

<section class="section">
  <div class="wrap contact">
    <div>
      <a class="contact__mail" href="mailto:contact@seinely.com">contact@seinely.com</a>
      <p style="margin-top:10px"><button class="copy" type="button" data-copy="contact@seinely.com" data-copied="Address copied">Copy address</button></p>
      <hr class="rule mt-m">
      <div class="mt-m">
        <p class="label">What helps us answer well</p>
        <ul class="mt-s" style="display:grid;gap:10px">
          <li class="small">The product concerned, if there is one.</li>
          <li class="small">What you're trying to do, and what blocks you.</li>
          <li class="small">If you're asking for beta access: how you'd use it.</li>
        </ul>
      </div>
      <p class="small mt-m" style="max-width:40ch">We usually reply within a few working days. No response time is
      promised, because a small structure can't guarantee one.</p>
    </div>
    <div>
      <form class="form" data-mailto="contact@seinely.com" data-subject="Seinely — contact">
        <div class="field">
          <label for="f-name">Name</label>
          <input id="f-name" name="name" type="text" autocomplete="name" placeholder="Your name" required>
        </div>
        <div class="field">
          <label for="f-email">Email</label>
          <input id="f-email" name="email" type="email" autocomplete="email" placeholder="you@example.com" required>
        </div>
        <div class="field">
          <label for="f-message">Message</label>
          <textarea id="f-message" name="message" placeholder="What you'd like to tell us." required></textarea>
        </div>
        <button class="btn btn--solid" type="submit">Open in my mail app
          <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4" stroke="currentColor" stroke-width="1.3"/></svg>
        </button>
        <p class="form__note">This form sends nothing to a server: it opens your mail app with the message pre-filled.
        No data is collected, stored or shared with a third party.</p>
      </form>
    </div>
  </div>
</section>
"""

legal = """
<header class="phead">
  <div class="wrap">
    <p class="label">Legal information</p>
    <h1>Legal notice</h1>
    <p>Publisher, hosting and intellectual property for seinely.com.</p>
  </div>
</header>

<section class="section">
  <div class="wrap">
    <div class="notice">
      <p><strong>Draft, pending review.</strong> Highlighted fields must be completed with the company's real
      information before publication. This document has not been legally reviewed and does not replace a
      professional's review.</p>
    </div>
    <div class="prose">
      <h2>1. Publisher</h2>
      <p>The website <strong>seinely.com</strong> is published by Seinely, a software product studio.</p>
      <ul>
        <li>Legal name: <span class="fill">to be completed</span></li>
        <li>Legal form: <span class="fill">to be completed</span></li>
        <li>Share capital: <span class="fill">to be completed if applicable</span></li>
        <li>Registered office: <span class="fill">address to be completed</span></li>
        <li>SIREN / SIRET: <span class="fill">to be completed</span></li>
        <li>Trade register: <span class="fill">to be completed if applicable</span></li>
        <li>VAT number: <span class="fill">to be completed if applicable</span></li>
        <li>Publication director: <span class="fill">to be completed</span></li>
        <li>Contact: <a href="mailto:contact@seinely.com">contact@seinely.com</a></li>
      </ul>

      <h2>2. Hosting</h2>
      <p>The site is hosted by IONOS.</p>
      <ul>
        <li>Company: IONOS <span class="fill">contracting entity to be specified</span></li>
        <li>Address: <span class="fill">host address to be completed</span></li>
        <li>Phone: <span class="fill">to be completed</span></li>
      </ul>

      <h2>3. Intellectual property</h2>
      <p>All content on this site — text, visual identity, interface, code — is protected by copyright and remains the
      property of Seinely unless stated otherwise. Any reproduction or representation, in whole or in part, without
      prior written permission is prohibited.</p>

      <h2>4. Liability</h2>
      <p>The information published here describes the real state of the products as of its update date. It constitutes
      neither a commercial offer nor a contractual commitment. Seinely cannot be held liable for indirect damage
      resulting from use of the site.</p>
      <p>External links are provided for information only; Seinely has no control over their content.</p>

      <h2>5. Personal data</h2>
      <p>Data processing is described in the <a href="/en/privacy.html">privacy policy</a>. This site sets no cookies
      and uses no analytics.</p>

      <h2>6. Governing law</h2>
      <p>This site is governed by French law. In the event of a dispute, and failing amicable resolution, French courts
      have jurisdiction.</p>

      <p class="small mt-l">Last updated: 3 December 2026.</p>
    </div>
  </div>
</section>
"""

privacy = """
<header class="phead">
  <div class="wrap">
    <p class="label">Personal data</p>
    <h1>Privacy policy</h1>
    <p>This site collects almost nothing. Here is exactly what, and why.</p>
  </div>
</header>

<section class="section">
  <div class="wrap">
    <div class="notice">
      <p><strong>Draft, pending review.</strong> This document describes how the site actually works, but must be
      completed with the publisher's identity and reviewed before publication.</p>
    </div>
    <div class="prose">
      <h2>1. Data controller</h2>
      <p>Seinely, <span class="fill">legal name and registered office to be completed</span> — contact:
      <a href="mailto:contact@seinely.com">contact@seinely.com</a>.</p>

      <h2>2. What this site does not do</h2>
      <ul>
        <li>No cookies are set — technical, analytical or advertising.</li>
        <li>No analytics tool is installed.</li>
        <li>No resource is loaded from a third-party domain: fonts are served from this server.</li>
        <li>No form sends data to a server: the contact form opens your own mail app.</li>
      </ul>

      <h2>3. Data we receive</h2>
      <p>The only data processed is what you voluntarily send by email: your address, your name if you give it, and
      the content of your message.</p>
      <p><strong>Purpose:</strong> replying to your message and, where relevant, continuing the exchange.
      <strong>Legal basis:</strong> your own initiative (legitimate interest in answering an enquiry).</p>
      <p><strong>Retention:</strong> for as long as the exchange requires, then deleted no later than
      <span class="fill">period to validate — 12 months suggested</span> after the last contact, unless a legal
      obligation requires otherwise.</p>

      <h2>4. Recipients</h2>
      <p>Your messages are never sold, shared with partners, or used for marketing. They are accessible to the person
      running the studio and, where applicable, to the mail provider acting as a processor.</p>
      <p>No transfer of data outside the European Union is organised by this site.</p>

      <h2>5. Your rights</h2>
      <p>Under the General Data Protection Regulation (GDPR) and the French Data Protection Act, you have the right to
      access, rectify, erase, restrict, object and port your data. To exercise these rights:
      <a href="mailto:contact@seinely.com">contact@seinely.com</a>.</p>
      <p>You may also lodge a complaint with the CNIL: <a href="https://www.cnil.fr" rel="noopener">cnil.fr</a>.</p>

      <h2>6. Security</h2>
      <p>The site is served over HTTPS. Email exchanges are protected by standard mail transport mechanisms; they are
      not end-to-end encrypted.</p>

      <h2>7. Changes</h2>
      <p>This policy may evolve with the site. The last update date is shown below.</p>

      <p class="small mt-l">Last updated: 3 December 2026.</p>
    </div>
  </div>
</section>
"""

PAGES = [
    dict(key="home", title="Seinely — Independent software product studio",
         desc="Seinely is an independent studio based in France. We design, build and operate our own software: business tools, automation and applied artificial intelligence.",
         body=home),
    dict(key="products", title="Products — Seinely",
         desc="The exact status of every Seinely product: in development, private beta, live or exploring. Nothing announced before it exists.",
         body=products),
    dict(key="studio", title="The studio — Seinely",
         desc="An independent software product studio based in France. Our method, our principles, and the real state of the company.",
         body=studio),
    dict(key="contact", title="Contact — Seinely",
         desc="Write to Seinely: partnership, press, beta access or a question. One address, read by the person building the products.",
         body=contact),
    dict(key="legal", title="Legal notice — Seinely",
         desc="Publisher, hosting, intellectual property and liability for seinely.com.",
         body=legal),
    dict(key="privacy", title="Privacy policy — Seinely",
         desc="What this site collects, what it does not collect, and how to exercise your GDPR rights.",
         body=privacy),
]
