#!/usr/bin/env python3
"""Builds the Costa Mesa Jiu Jitsu landing pages from shared parts.

Usage: python3 tools/build.py        (run from anywhere; no arguments needed)
Writes: assets/site.css, assets/pages.js, the landing pages (including /beginners-course/), terms-of-service,
privacy-policy (from tools/legal-*.html), _redirects, sitemap.xml, robots.txt.
"""
import html, json, os, re, sys

REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # repo root
OLD = sys.argv[2] if len(sys.argv) > 2 else '/no-old-pages'   # folder of old WordPress pages, no longer used
SITE = 'https://costamesajiujitsu.com'            # canonical domain (search engines)
SHARE = SITE  # domain now on Netlify
TODAY = '2026-12-22'
GTAG = 'GT-5TGJHX46'
PHONE, PHONE_TEL, EMAIL = '949-556-1178', '+19495561178', 'info@costamesajiujitsu.com'
BOOK = 'https://eldojo.ossdojo.com/member'
STRIPE_KIDS = 'https://buy.stripe.com/14A8wO9kZ0Kv40heN23Nm1X'   # Unlimited Kids checkout (same link as the Kids card in index.html)   # El Dojo member portal: booking, memberships, payments
STRIPE_KIDS_12 = 'https://buy.stripe.com/28E7sKap3al5aoFbAQ3Nm20'  # Kids, 12 months paid in full
STRIPE_KIDS_M2M = 'https://buy.stripe.com/4gM3cuap33WH54lcEU3Nm26'  # Kids, month-to-month (same link as the Kids card in index.html)
STRIPE_BEGINNERS = 'https://buy.stripe.com/3cIbJ09kZ78TbsJawM3Nm2o'  # 4-Week Adult Beginners Course

index = open(os.path.join(REPO, 'index.html'), encoding='utf-8').read()

def w(path, text):
    full = os.path.join(REPO, path)
    os.makedirs(os.path.dirname(full) or '.', exist_ok=True)
    open(full, 'w', encoding='utf-8').write(text)

# ---------------------------------------------------------------- shared CSS
css = index[index.index('<style>') + 7: index.index('</style>')]
css += '''
/* ===== Inner pages ===== */
.header.on-page { --hfg: var(--fg); }
.page-hero { padding-block: calc(env(safe-area-inset-top, 0px) + 112px) clamp(40px, 6vw, 72px); }
.page-hero .wrap { display: grid; gap: 28px; align-items: center; grid-template-columns: minmax(0, 1fr); }
.page-hero h1 em { font-style: normal; color: var(--accent); }
.page-hero .h1 { font-size: clamp(40px, 7.4vw, 80px); }
.page-hero-copy { display: grid; gap: 18px; justify-items: start; }
.page-hero-media { position: relative; border-radius: var(--radius-lg); overflow: hidden; background: var(--bg-raised); aspect-ratio: 4 / 3; max-width: 100%; }
.page-hero-media img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.page-hero .price-tag .display { font-size: 72px; }
.crumbs { font-size: 13px; color: var(--fg-muted); display: flex; gap: 8px; flex-wrap: wrap; }
.crumbs a { color: var(--fg-muted); text-decoration: none; }
.crumbs a:hover { color: var(--accent); }
@media (min-width: 900px) {
  .page-hero { padding-top: calc(env(safe-area-inset-top, 0px) + 148px); }
  .page-hero .wrap { max-width: 1240px; grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr); gap: clamp(40px, 5vw, 80px); }
  .page-hero-media { aspect-ratio: 4 / 5; }
  .page-hero-media.wide { aspect-ratio: 4 / 3; }
}
@media (max-width: 899px) {
  .page-hero-copy { justify-items: center; text-align: center; }
  .page-hero-copy .kicker { justify-content: center; }
  .page-hero-copy .lead { margin-inline: auto; }
  .page-hero-copy .hero-actions { justify-self: stretch; justify-content: center; }
  .page-hero-copy .checks { text-align: left; }
  .crumbs { justify-content: center; }
}
.cards3 { display: grid; gap: 16px; grid-template-columns: minmax(0, 1fr); }
@media (min-width: 760px) { .cards3 { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.info-card { background: var(--bg-card); border: 1px solid var(--line); border-radius: var(--radius-md); padding: 24px 22px; display: grid; gap: 10px; align-content: start; }
.info-card h3 { font-family: var(--font-display); font-weight: 800; text-transform: uppercase; font-size: 19px; line-height: 1.15; color: var(--fg); margin: 0; }
.info-card p { font-size: 15px; margin: 0; }
.info-card .num { font-family: var(--font-condensed); font-size: 40px; line-height: 1; color: var(--accent); }
@media (max-width: 899px) { .info-card { text-align: center; justify-items: center; } }
.split2 { display: grid; gap: 20px; grid-template-columns: minmax(0, 1fr); }
@media (min-width: 900px) { .split2 { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 28px; align-items: start; } }
.panel { background: var(--bg-card); border: 1px solid var(--line); border-radius: var(--radius-md); padding: 26px 24px; display: grid; gap: 14px; align-content: start; }
.panel h2, .panel h3 { margin: 0; }
@media (min-width: 760px) { .programs-2 { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; } }
.gallery { display: grid; gap: 12px; grid-template-columns: repeat(2, minmax(0, 1fr)); }
.gallery img { width: 100%; height: 100%; aspect-ratio: 3 / 2; object-fit: cover; border-radius: var(--radius-md); display: block; max-width: 100%; }
@media (min-width: 760px) { .gallery { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.bio { display: grid; gap: 16px; font-size: 17px; max-width: 68ch; }
.bio p { margin: 0; }
.cta-band { text-align: center; display: grid; gap: 16px; justify-items: center; }
.cta-band .hero-actions { justify-content: center; }
.coach-grid { display: grid; gap: 18px; grid-template-columns: minmax(0, 1fr); max-width: 1000px; margin-inline: auto; }
.coach-grid.one { max-width: 520px; grid-template-columns: minmax(0, 1fr) !important; }
@media (min-width: 760px) { .coach-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
.coach-grid .coach { grid-template-columns: minmax(0, 1fr) !important; }
.coach-grid .coach-photo { aspect-ratio: 4 / 3; height: auto; position: relative; display: block; }
.coach-grid .coach-photo img { position: absolute; inset: 0; object-position: 50% 22%; }
.coach-grid .coach-body { text-align: left; justify-items: start; }
@media (max-width: 899px) { .coach-grid .coach-body { text-align: center; justify-items: center; } .coach-grid .coach-actions { justify-content: center; } }
.legal { max-width: 760px; }
.legal h1, .legal h3.lg { margin: 0 0 24px; font-family: var(--font-display); font-weight: 800; font-size: clamp(34px, 6vw, 52px); line-height: 1.05; text-transform: uppercase; color: var(--fg); }
.legal h2, .legal h5 { margin: 36px 0 12px; font-family: var(--font-display); font-weight: 800; font-size: 20px; line-height: 1.3; color: var(--fg); text-transform: none; letter-spacing: 0; }
.legal p { margin: 0 0 16px; }
.legal ul { margin: 0 0 16px; padding-left: 22px; }
.legal li { margin: 0 0 8px; }
.legal li::marker { color: var(--accent); }
.legal li p { margin: 0; }
.legal strong { color: var(--fg); font-weight: 700; }
.legal a { color: var(--accent); }
.legal-wrap { padding-block: calc(env(safe-area-inset-top, 0px) + 120px) 72px; }

@media (min-width: 900px) { .legal-wrap { padding-top: calc(env(safe-area-inset-top, 0px) + 150px); } }
'''
w('assets/site.css', css)

# ---------------------------------------------------------------- shared JS
pages_js = r'''(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Google Sheet lead backup (tools/google-sheet-backup.gs). Runs alongside HighLevel. Leave the URL empty to switch off.
  var SHEET_BACKUP_URL = 'https://script.google.com/macros/s/AKfycbyZ0EI_Cq5wvFBlQ_vXDkqYB94jN8FJrmQJZ3XB3CKEXAgRZ8D8JnHimtU3FHQbKXPN/exec';
  var UTM_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'];
  function adTags() {
    var q = new URLSearchParams(location.search), o = {}, any = UTM_KEYS.some(function (k) { return q.get(k); });
    if (any) { UTM_KEYS.forEach(function (k) { o[k] = q.get(k) || ''; }); try { sessionStorage.setItem('cmjj-utm', JSON.stringify(o)); } catch (e) {} return o; }
    try { return JSON.parse(sessionStorage.getItem('cmjj-utm') || '{}'); } catch (e) { return {}; }
  }
  adTags();
  function backupLead(form, label) {
    if (!SHEET_BACKUP_URL || !window.fetch) return;
    var d = new URLSearchParams(new FormData(form)), t = adTags();
    d.set('form', label); d.set('page', location.pathname); d.set('referrer', document.referrer || '');
    Object.keys(t).forEach(function (k) { d.set(k, t[k]); });
    try { fetch(SHEET_BACKUP_URL, { method: 'POST', mode: 'no-cors', body: d, keepalive: true }); } catch (e) {}
  }

  // Mobile menu
  var menu = $('#menu'), openBtn = $('#menuOpen'), closeBtn = $('#menuClose');
  if (menu && openBtn && closeBtn) {
    var openMenu = function () { menu.hidden = false; openBtn.setAttribute('aria-expanded', 'true'); document.body.style.overflow = 'hidden'; closeBtn.focus(); };
    var closeMenu = function () { menu.hidden = true; openBtn.setAttribute('aria-expanded', 'false'); document.body.style.overflow = ''; };
    openBtn.addEventListener('click', openMenu);
    closeBtn.addEventListener('click', function () { closeMenu(); openBtn.focus(); });
    $$('#menu a').forEach(function (a) { a.addEventListener('click', closeMenu); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !menu.hidden) closeMenu(); });
  }

  // Header: big logo at the top, shrinks once you scroll
  var header = $('.header');
  function onScroll() { if (header) header.classList.toggle('scrolled', window.scrollY > 24); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // Light / dark toggle (dark is the default)
  var root = document.documentElement, meta = $('meta[name="theme-color"]');
  function applyMode(mode) {
    if (mode === 'light') root.setAttribute('data-mode', 'light'); else root.removeAttribute('data-mode');
    if (meta) meta.setAttribute('content', mode === 'light' ? '#f2f6f7' : '#070c0e');
    $$('[data-theme-toggle]').forEach(function (b) { b.setAttribute('aria-label', mode === 'light' ? 'Switch to dark mode' : 'Switch to light mode'); });
    try { localStorage.setItem('cmjj-mode', mode); } catch (e) {}
  }
  $$('[data-theme-toggle]').forEach(function (b) { b.addEventListener('click', function () { applyMode(root.getAttribute('data-mode') === 'light' ? 'dark' : 'light'); }); });
  applyMode(root.getAttribute('data-mode') === 'light' ? 'light' : 'dark');

  // FAQ: one open at a time, smooth height animation
  var faqs = $$('.faq details');
  function animateDetails(d, open) {
    var sum = $('summary', d), start = d.offsetHeight;
    if (reduce || !d.animate) { d.open = open; return; }
    d.open = true;
    var end = open ? d.scrollHeight : sum.offsetHeight;
    d.style.height = start + 'px';
    var anim = d.animate([{ height: start + 'px' }, { height: end + 'px' }], { duration: 320, easing: 'cubic-bezier(0.16, 1, 0.3, 1)' });
    anim.onfinish = function () { d.style.height = ''; d.open = open; };
    d.style.height = end + 'px';
  }
  faqs.forEach(function (d) {
    $('summary', d).addEventListener('click', function (e) {
      e.preventDefault();
      var willOpen = !d.open;
      faqs.forEach(function (o) { if (o !== d && o.open) animateDetails(o, false); });
      animateDetails(d, willOpen);
    });
  });

  // Free class form: filter class options by age group
  var age = $('#age'), cls = $('#cls');
  if (age && cls) age.addEventListener('change', function () {
    var opt = age.options[age.selectedIndex], g = opt ? opt.getAttribute('data-g') : '';
    $$('optgroup', cls).forEach(function (og) { og.hidden = g && og.getAttribute('data-group') !== g; og.disabled = og.hidden; });
    cls.value = '';
  });

  // Lead forms: validate, then confirm on screen.
  // HighLevel's tracking script captures each submission; backupLead also saves a row in the Google Sheet.
  $$('form[data-lead]').forEach(function (form) {
    var ok = $('#' + form.getAttribute('data-ok'));
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = $$('[required]', form).filter(function (el) { return (el.type === 'checkbox' ? !el.checked : !el.value) || (el.type === 'email' && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(el.value)); });
      bad.forEach(function (el) { el.style.borderColor = '#ff2a24'; });
      if (bad.length) { bad[0].focus(); return; }
      var name = $('[name="name"]', form), phone = $('[name="phone"]', form);
      $$('[data-ok-name]', ok).forEach(function (s) { s.textContent = (name && name.value.trim().split(' ')[0]) || 'friend'; });
      $$('[data-ok-phone]', ok).forEach(function (s) { s.textContent = phone ? phone.value.trim() : ''; });
      $$('[data-ok-class]', ok).forEach(function (s) { s.textContent = cls ? cls.value : ''; });
      var lbl = form.getAttribute('data-lead') || 'form';
      if (location.pathname.indexOf('/kids-jiu-jitsu') === 0) lbl = 'kids free class';
      if (!e.__gated) backupLead(form, lbl.charAt(0).toUpperCase() + lbl.slice(1));   // the spam check (assets/lead-gate.js) already saved it
      form.hidden = true; ok.hidden = false; ok.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
    $$('[required]', form).forEach(function (el) { el.addEventListener('input', function () { el.style.borderColor = ''; }); el.addEventListener('change', function () { el.style.borderColor = ''; }); });
  });

  // Gentle reveal on scroll
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.remove('pre'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    $$('.reveal').forEach(function (el) { if (el.getBoundingClientRect().top > window.innerHeight) { el.classList.add('pre'); io.observe(el); } });
  }

  var y = $('#year'); if (y) y.textContent = new Date().getFullYear();

  // HighLevel (LeadConnector) chat widget, loaded after the page so it never slows the first screen
  function addChat() {
    var s = document.createElement('script');
    s.src = 'https://widgets.leadconnectorhq.com/loader.js';
    s.setAttribute('data-resources-url', 'https://widgets.leadconnectorhq.com/chat-widget/loader.js');
    s.setAttribute('data-widget-id', '6a555e3882c5a91e7f43987e');
    s.setAttribute('data-source', 'WEB_USER');
    document.body.appendChild(s);
    var tries = 0, timer = setInterval(function () {
      var wdg = document.querySelector('chat-widget');
      if (wdg && wdg.shadowRoot && wdg.shadowRoot.querySelector('.lc_text-widget')) {
        var st = document.createElement('style');
        st.textContent = '@media (max-width: 899px) { .lc_text-widget, .lc_text-widget--bubble { bottom: calc(88px + env(safe-area-inset-bottom, 0px)) !important; } }';
        wdg.shadowRoot.appendChild(st); clearInterval(timer);
      } else if (++tries > 80) { clearInterval(timer); }
    }, 250);
  }
  if (document.readyState === 'complete') setTimeout(addChat, 1200);
  else window.addEventListener('load', function () { setTimeout(addChat, 1200); });
})();
'''
w('assets/pages.js', pages_js)

# ---------------------------------------------------------------- shared HTML parts
def grab(start, end):
    a = index.index(start); b = index.index(end, a) + len(end); return index[a:b]

ICONS = {
    'ig': grab('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/>', '</svg>'),
}
header_socials = grab('<div class="header-socials">', '</div>')
theme_btn = grab('<button class="icon-btn theme-btn" type="button" data-theme-toggle', '</button>')
menu_socials = grab('<div class="menu-socials">', '</div>')
account_btn = grab('<a class="icon-btn account-btn"', '</a>')
header_app = grab('<a class="app-badge header-app"', '</a>')
cta_svgs = re.findall(r'<a class="tab[^"]*" href="[^"]+">(<svg.*?</svg>)', grab('<nav class="cta-bar"', '</nav>'), re.S)

NAV = [('Programs', '/#programs'), ('Beginners', '/beginners-course/'), ('Schedule', '/#schedule'),
       ('Pricing', '/pricing/'), ('Kids', '/kids-jiu-jitsu/'), ('FAQ', '/#faq'), ('Contact', '/#contact')]

QUICK_TABS = [('tab tab-primary', '/free-trial/', '3 days free'), ('tab', '/#schedule', 'Schedule'),
              ('tab', '/pricing/', 'Pricing'), ('tab', '/#programs', 'Programs')]

def quick_tabs(active_tab):
    return '\n'.join(f'    <a class="{c}{" active" if h == active_tab else ""}" href="{h}"{" aria-current=\"page\"" if h == active_tab else ""}>{cta_svgs[i]}{t}</a>' for i, (c, h, t) in enumerate(QUICK_TABS))

def header(active):
    links = '\n'.join(f'      <a href="{h}"{" class=\"active\" aria-current=\"page\"" if h == active else ""}>{t}</a>' for t, h in NAV)
    return f'''<header class="header on-page">
  <div class="wrap">
    <a class="brand" href="/">
      <img src="/photos/brand/cmjj-logo-240.webp" srcset="/photos/brand/cmjj-logo-240.webp 240w, /photos/brand/cmjj-logo-360.webp 360w, /photos/brand/cmjj-logo-520.webp 520w" sizes="180px" width="240" height="164" alt="">
      <span class="brand-name sr-only"><b>Costa Mesa</b><span>Jiu Jitsu</span></span>
    </a>
    <nav class="nav" aria-label="Main">
{links}
    </nav>
    <div class="header-tools">
      {header_socials}
      {theme_btn}
      {header_app}
      {account_btn}
      <a class="btn btn-primary header-cta" href="/free-trial/">Try 3 days free</a>
      <button class="menu-btn" type="button" id="menuOpen" aria-expanded="false" aria-controls="menu">
      Menu
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
      </button>
    </div>
  </div>
</header>

<div class="menu" id="menu" hidden>
  <div class="menu-top">
    <span class="brand-name"><b>Costa Mesa</b><span>Jiu Jitsu</span></span>
    <div class="header-tools">
      {theme_btn}
      <button class="menu-close" type="button" id="menuClose">Close</button>
    </div>
  </div>
  <ul class="menu-list">
    <li><a href="https://eldojo.ossdojo.com/member" target="_blank" rel="noopener">Member account <span>→</span></a></li>
    <li><a href="https://apps.apple.com/app/id6845961185" target="_blank" rel="noopener">Get the iPhone app <span>→</span></a></li>
    <li><a href="/">Home <span>→</span></a></li>
    <li><a href="/#programs">Programs <span>→</span></a></li>
    <li><a href="/beginners-course/">Beginners course <span>→</span></a></li>
    <li><a href="/#schedule">Schedule <span>→</span></a></li>
    <li><a href="/pricing/">Pricing <span>→</span></a></li>
    <li><a href="/kids-jiu-jitsu/">Kids jiu jitsu <span>→</span></a></li>
    <li><a href="/private-lessons/">Private lessons <span>→</span></a></li>
    <li><a href="/upcoming-tournaments/">Tournaments <span>→</span></a></li>
    <li><a href="/#shop">Shop <span>→</span></a></li>
    <li><a href="/#faq">FAQ <span>→</span></a></li>
    <li><a href="/#contact">Contact <span>→</span></a></li>
  </ul>
  <div class="menu-actions">
    <a class="btn btn-primary btn-block" href="/free-trial/">Try 3 days free</a>
    <a class="btn btn-outline btn-block" href="/pricing/">See memberships</a>
    <p class="menu-phone">Questions? Call or text <a href="tel:{PHONE_TEL}">{PHONE}</a></p>
    {menu_socials}
  </div>
</div>
'''

FOOTER_LINKS = [('Member account', 'https://eldojo.ossdojo.com/member'), ('Home', '/'), ('Free trial', '/free-trial/'), ('Beginners course', '/beginners-course/'), ('Waiver', '/waiver/'), ('Pricing', '/pricing/'),
                ('Kids jiu jitsu', '/kids-jiu-jitsu/'), ('Private lessons', '/private-lessons/'), ('Tournaments', '/upcoming-tournaments/'), ('Round timer', '/timer/'), ('Schedule', '/#schedule'),
                ('FAQ', '/#faq'), ('SMS terms', '/terms-of-service/'), ('Privacy', '/privacy-policy/')]

def footer_links_html():
    out = []
    for t, h in FOOTER_LINKS:
        ext = ' target="_blank" rel="noopener"' if h.startswith('http') else ''
        out.append(f'<a href="{h}"{ext}>{t}</a>')
    return ''.join(out)

def footer(active_tab=None):
    tabs = quick_tabs(active_tab).replace('\n    <a', '\n  <a').replace('    <a', '  <a', 1)
    return f'''<footer class="footer">
  <div class="wrap">
    <div class="footer-brand">
      <img src="/photos/brand/cmjj-logo-360.webp" width="360" height="246" alt="Costa Mesa Jiu Jitsu" loading="lazy">
    </div>
    <div class="footer-app">
      <a class="app-badge" href="https://apps.apple.com/app/id6845961185" target="_blank" rel="noopener" aria-label="Download the OSS Dojo member app on the App Store"><svg viewBox="0 0 384 512" aria-hidden="true"><path fill="currentColor" d="M318.7 268.7c-.2-36.7 16.4-64.4 50-84.8-18.8-26.9-47.2-41.7-84.7-44.6-35.5-2.8-74.3 20.7-88.5 20.7-15 0-49.4-19.7-76.4-19.7C63.3 141.2 4 184.8 4 273.5q0 39.3 14.4 81.2c12.8 36.7 59 126.7 107.2 125.2 25.2-.6 43-17.9 75.8-17.9 31.8 0 48.3 17.9 76.4 17.9 48.6-.7 90.4-82.5 102.6-119.3-65.2-30.7-61.7-90-61.7-91.9zm-56.6-164.2c27.3-32.4 24.8-61.9 24-72.5-24.1 1.4-52 16.4-67.9 34.9-17.5 19.8-27.8 44.3-25.6 71.9 26.1 2 49.9-11.4 69.5-34.3z"/></svg><span><small>Download on the</small><b>App Store</b></span></a>
      <p>Get our member app, OSS Dojo. iPhone now, Android coming soon.</p>
    </div>
    <div class="footer-links">
      {footer_links_html()}
    </div>
    <p>© <span id="year">2026</span> Costa Mesa Jiu Jitsu. 2428 Newport Blvd, Unit 7, Costa Mesa, CA 92627.</p>
  </div>
</footer>

<nav class="cta-bar" aria-label="Quick links">
{tabs}
</nav>
'''

ORG = {"@type": "SportsActivityLocation", "@id": SITE + "/#gym", "name": "Costa Mesa Jiu Jitsu",
       "url": SITE + "/", "telephone": "+1-949-556-1178", "email": EMAIL,
       "image": SHARE + "/photos/brand/og-share-2026b.jpg", "logo": SITE + "/photos/brand/cmjj-logo-1600.png",
       "address": {"@type": "PostalAddress", "streetAddress": "2428 Newport Blvd, Unit 7", "addressLocality": "Costa Mesa",
                   "addressRegion": "CA", "postalCode": "92627", "addressCountry": "US"},
       "areaServed": [{"@type": "City", "name": c + ", CA"} for c in ("Costa Mesa", "Newport Beach", "Santa Ana", "Irvine")]}

def crumbs_ld(name, path):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": SITE + path}]}

def faq_ld(qas):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in qas]}

def head(title, desc, path, og_title=None, og_desc=None, image='/photos/brand/og-share-2026b.jpg', ld=None, og_type='website', noindex=False):
    og_title = og_title or title; og_desc = og_desc or desc
    e = html.escape
    graph = {"@context": "https://schema.org", "@graph": ld or []}
    ld_html = f'<script type="application/ld+json">\n{json.dumps(graph, indent=1, ensure_ascii=False)}\n</script>' if ld else ''
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
{'<meta name="robots" content="noindex, follow">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'}
<meta name="theme-color" content="#070c0e">
<meta name="color-scheme" content="dark">
<link rel="icon" href="/photos/brand/favicon.ico" sizes="any">
<link rel="icon" href="/photos/brand/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/photos/brand/apple-touch-icon.png">

<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Costa Mesa Jiu Jitsu">
<meta property="og:title" content="{e(og_title)}">
<meta property="og:description" content="{e(og_desc)}">
<meta property="og:url" content="{SHARE}{path}">
<meta property="og:image" content="{SHARE}{image}">
<meta property="og:image:secure_url" content="{SHARE}{image}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(og_title)}">
<meta name="twitter:description" content="{e(og_desc)}">
<meta name="twitter:image" content="{SHARE}{image}">

<!-- Google tag (same tag as the old site) -->
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GTAG}');
window.addEventListener('load',function(){{var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id={GTAG}';document.head.appendChild(s);}});</script>
{ld_html}
<script>(function(){{try{{var m=localStorage.getItem("cmjj-mode");if(m==="light")document.documentElement.setAttribute("data-mode","light");}}catch(e){{}}}})();</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Manrope:wght@500;600;700;800&family=Montserrat:wght@800&display=swap">
<link rel="stylesheet" href="/assets/site.css">
<script src="/assets/lead-gate.js" defer></script>
</head>
<body>
<a class="sr-only" href="#main">Skip to content</a>
'''

HL_TRACKING = '''<!-- HighLevel external tracking: captures site form submissions as HighLevel contacts -->
<script>window.addEventListener('load',function(){{var s=document.createElement('script');s.src='https://link.msgsndr.com/js/external-tracking.js';s.setAttribute('data-tracking-id','tk_87a0beae75e04bf7aa983cbee612d188');document.body.appendChild(s);}});</script>
'''

def page(title, desc, path, body, active_nav=None, active_tab=None, hl=True, **kw):
    return head(title, desc, path, **kw) + header(active_nav) + f'\n<main id="main">\n{body}\n</main>\n\n' + footer(active_tab) + '\n<script src="/assets/pages.js" defer></script>\n' + (HL_TRACKING if hl else '') + '</body>\n</html>\n'

def faq_html(qas, first_open=True):
    items = ''.join(f'      <details{" open" if (i == 0 and first_open) else ""}><summary>{q}</summary><div class="answer">{a}</div></details>\n' for i, (q, a) in enumerate(qas))
    return f'    <div class="faq">\n{items}    </div>'

def crumbs(name):
    return f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">{name}</span></nav>'

def checks(items):
    return '<ul class="checks">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'

# ---------------------------------------------------------------- reusable forms
trial_form = grab('<form class="form" id="trialForm" novalidate data-lead="free class" data-ok="formOk">', '</form>')
trial_form = trial_form.replace('<form class="form" id="trialForm" novalidate data-lead="free class" data-ok="formOk">', '<form class="form" id="trialForm" novalidate data-lead="free trial" data-ok="formOk">')
trial_ok = '''<div class="form-ok" id="formOk" hidden>
        <p class="kicker">You're in</p>
        <p class="display">See you on the mat</p>
        <p>Thanks, <span data-ok-name>friend</span>. We'll text <span data-ok-phone></span> shortly to confirm <span data-ok-class></span>. Show up 10 minutes early and wear something comfortable with no zippers.</p>
        <p><a href="/waiver/">Sign your waiver online</a> before you come.</p>
        <p class="form-fine">Questions before then? Call or text 949-556-1178.</p>
      </div>'''

# Coach Brady is back in January 2027: set this to True to add him back to private lessons.
BRADY_PRIVATES = False

def private_form(coach=None):
    f = grab('<form class="form" id="privateForm" novalidate data-lead="private lesson" data-ok="privateOk">', '</form>')
    f = f.replace('<form class="form" id="privateForm" novalidate data-lead="private lesson" data-ok="privateOk">', '<form class="form" id="privateForm" novalidate data-lead="private lesson" data-ok="privateOk">')
    sel = lambda c: ' selected' if coach == c else ''
    coach_field = f'''<div class="field">
          <label for="pCoach">Preferred coach</label>
          <select id="pCoach" name="coach">
            <option value="No preference"{sel(None)}>No preference</option>
            <option{sel("Coach Tony Misitano")}>Coach Tony Misitano</option>
            <option{sel("Coach Brady Fink")}>Coach Brady Fink</option>
          </select>
        </div>
        <button class="btn btn-primary btn-block" type="submit">'''
    if BRADY_PRIVATES:
        f = f.replace('<button class="btn btn-primary btn-block" type="submit">', coach_field, 1)
        f = f.replace('No payment now. Coach Tony will text you to set it up.', 'No payment now. A coach will text you to set it up. Pricing varies by coach.')
    return f
private_ok = f'''<div class="form-ok" id="privateOk" hidden>
        <p class="kicker">Request sent</p>
        <p class="display">Talk soon</p>
        <p>Thanks, <span data-ok-name>friend</span>. {'A coach' if BRADY_PRIVATES else 'Coach Tony'} will text <span data-ok-phone></span> to find a time that works.</p>
        <p class="form-fine">Questions before then? Call or text 949-556-1178.</p>
      </div>'''

mat_bg = '<div class="mat-bg" aria-hidden="true"><picture><source media="(max-width: 767px)" srcset="/photos/mats-tall.webp"><img src="/photos/mats-wide.webp" width="1920" height="1440" alt="" loading="lazy" decoding="async"></picture></div>'

# ================================================================ /free-trial/
ft_faq = [
    ("Is the 3-day pass really free?", "Yes. Three days of classes, kids or adults, with no pressure to join. Your 3 days start the day you sign up. Use the form and you do not need a card."),
    ("Do I need any experience?", "No. Most of our students started with zero experience, and the coaches walk you through everything."),
    ("What should I wear?", "Athletic clothes with no zippers, buttons or pockets. A rash guard and shorts work great. Bring a water bottle."),
    ("How old do kids need to be?", "Little Ninjas starts at age 4. Youth Jiu Jitsu is ages 7 to 12. Teens 13 and up train in the adult classes."),
    ("Do I need to sign a waiver?", "Yes. Every student needs a signed waiver before training, and parents or guardians sign for anyone under 18. It takes about 3 minutes <a href=\"/waiver/\">online</a>."),
    ("Where are you?", "2428 Newport Blvd, Unit 7, Costa Mesa, CA 92627."),
]
ft_body = f'''<section class="page-hero">
  <div class="wrap">
    <div class="page-hero-copy">
      {crumbs('Free trial')}
      <p class="kicker">Free trial<span class="tiny-star" aria-hidden="true"></span>Costa Mesa, CA</p>
      <h1 class="display h1">Your first 3 days are <em>free</em></h1>
      <p class="lead">Try any class, kids or adults, Gi or NoGi. Beginners welcome.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="#book">Get my free 3-day pass</a>
        <a class="btn btn-outline" href="/#schedule">See the schedule</a>
      </div>
      <p class="kicker">No card<span class="tiny-star" aria-hidden="true"></span>No contract<span class="tiny-star" aria-hidden="true"></span>Kids and adults</p>
    </div>
    <div class="page-hero-media"><img src="/photos/hero-tall.webp" width="900" height="1125" alt="Adults training NoGi jiu jitsu at Costa Mesa Jiu Jitsu" fetchpriority="high" decoding="async"></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="cards3">
      <div class="info-card reveal"><span class="num">01</span><h3>Small classes</h3><p>Coaches know your name and watch your technique.</p></div>
      <div class="info-card reveal"><span class="num">02</span><h3>Beginner friendly</h3><p>Most of our students started with zero experience. Coaches walk you through everything.</p></div>
      <div class="info-card reveal"><span class="num">03</span><h3>Family friendly</h3><p>Parents, kids and adults of every level train in the same ego-free gym.</p></div>
    </div>
  </div>
</section>

<section class="section form-band mat-band" id="book">
  {mat_bg}
  <div class="wrap">
    <div class="form-grid">
      <div class="form-side">
        <h2 class="display h2">Pick your first class</h2>
        <p class="lead">Your 3 days start the day you sign up.</p>
        <p class="form-fine">Prefer to talk to a person? Call or text <a href="tel:{PHONE_TEL}" style="color:var(--fg)">{PHONE}</a>.</p>
      </div>
      {trial_form}
      {trial_ok}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head center"><h2 class="display h2">Good to know</h2></div>
{faq_html(ft_faq)}
  </div>
</section>'''
w('free-trial/index.html', page(
    'Free 3-Day Jiu Jitsu Pass in Costa Mesa | Costa Mesa Jiu Jitsu',
    'Try jiu jitsu free for 3 days at Costa Mesa Jiu Jitsu on Newport Blvd. Kids from age 4 and adults, Gi and NoGi. No experience, no card, no contract.',
    '/free-trial/', ft_body, active_tab='/free-trial/',
    og_title='Your First 3 Days of Jiu Jitsu Are Free | Costa Mesa Jiu Jitsu',
    ld=[ORG, crumbs_ld('Free trial', '/free-trial/'), faq_ld(ft_faq)]))

# ================================================================ /pricing/
pricing_sec = grab('<div class="plans has-grip">', '<p class="plans-all">')[:-len('<p class="plans-all">')]
pricing_sec = pricing_sec.replace('href="#free-class"', 'href="/free-trial/"').replace('src="photos/', 'src="/photos/')
pr_faq = [
    ("Are there contracts?", "You choose. Save with a 6-month commitment, or go month-to-month at a slightly higher rate. Month-to-month has no minimum. You can also pay the year up front and save 10% (Adult $2,040, Kids $1,930)."),
    ("Is there a class pack?", "Yes. The 10-class pack is $250, paid up front, for adults or kids. It is valid 90 days, nontransferable, and it does not auto-renew."),
    ("Is there a sign-up fee?", "No. You pay for the membership or pack you choose, and that's it."),
    ("Can I try a class before I buy?", "Yes. Your first 3 days are free, kids or adults, starting the day you sign up. <a href=\"/free-trial/\">Get a free 3-day pass</a>."),
    ("How does the Family Add-On work?", "Add a second family member to any unlimited membership for $120 a month. Call or text 949-556-1178 or email info@costamesajiujitsu.com to set it up."),
    ("How much are private lessons?", "<a href=\"/private-lessons/\">Send a quick request</a> and Coach Tony will walk you through pricing before anything is booked. Lessons are for 1 to 4 people, and groups split the cost."),
]
pr_body = f'''<section class="page-hero">
  <div class="wrap" style="grid-template-columns:minmax(0,1fr)">
    <div class="page-hero-copy">
      {crumbs('Pricing')}
      <p class="kicker">Memberships<span class="tiny-star" aria-hidden="true"></span>6-month, month-to-month, prepay, or a class pack</p>
      <h1 class="display h1">Simple <em>pricing</em></h1>
      <p class="lead">Train unlimited, add a family member, or buy a 10-class pack. Your first 3 days are free.</p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    {pricing_sec}
    <div class="split2" style="margin-top:20px">
      <div class="panel reveal">
        <span class="plan-for">Not sure yet?</span>
        <div class="plan-name">3-Day Pass</div>
        <div class="plan-price"><b>Free</b><span>no card required</span></div>
        <p>Try adult or kids classes for 3 days before you join.</p>
        <div class="hero-actions"><a class="btn btn-primary" href="/free-trial/">Get a free 3-day pass</a></div>
      </div>
      <div class="panel reveal">
        <span class="plan-for">Solo or small group</span>
        <div class="plan-name">Private Lessons</div>
        <div class="plan-price"><b>1 to 4</b><span>people, split the cost</span></div>
        <p>Bring a training partner, your kid or the whole family. Kids and adults, any level, with Coach Tony.</p>
        <div class="hero-actions"><a class="btn btn-primary" href="/private-lessons/">Request a private lesson</a></div>
      </div>
    </div>
    <p class="plans-all"><a class="link" href="{BOOK}" target="_blank" rel="noopener">See all memberships and book classes →</a></p>
  </div>
</section>

<section class="section section-dark">
  <div class="wrap">
    <div class="section-head center"><h2 class="display h2">Good to know</h2></div>
{faq_html(pr_faq)}
  </div>
</section>'''
offers = [("Unlimited Adult Jiu Jitsu, 6-month commitment", "189", "month"),
          ("Unlimited Adult Jiu Jitsu, month-to-month", "229", "month"),
          ("Unlimited Adult Jiu Jitsu, 12 months paid in full", "2040", "12 months"),
          ("Unlimited Kids Jiu Jitsu, 6-month commitment", "179", "month"),
          ("Unlimited Kids Jiu Jitsu, month-to-month", "219", "month"),
          ("Unlimited Kids Jiu Jitsu, 12 months paid in full", "1930", "12 months"),
          ("Family Add-On", "120", "month"),
          ("10-Class Pack", "250", None)]
w('pricing/index.html', page(
    'Jiu Jitsu Membership Pricing | Costa Mesa Jiu Jitsu',
    'Unlimited adult jiu jitsu $189/month with a 6-month commitment or $229/month month-to-month. Pay the year up front for $2,040. Unlimited kids $179/month with a 6-month commitment or $219/month month-to-month. Pay the year up front for $1,930. 10-class pack $250, valid 90 days. Family add-on $120. Month-to-month has no minimum. Costa Mesa, CA.',
    '/pricing/', pr_body, active_nav='/pricing/', active_tab='/pricing/',
    ld=[ORG, crumbs_ld('Pricing', '/pricing/'), faq_ld(pr_faq),
        {"@type": "OfferCatalog", "name": "Costa Mesa Jiu Jitsu memberships", "itemListElement": [
            dict({"@type": "Offer", "name": n, "price": p, "priceCurrency": "USD", "seller": {"@id": SITE + "/#gym"}},
                 **({"priceSpecification": {"@type": "UnitPriceSpecification", "price": p, "priceCurrency": "USD", "unitText": u}} if u else {}))
            for n, p, u in offers]}]))

# ================================================================ /private-lessons/
BRADY_CARD = r'''      <div class="coach reveal">
        <div class="coach-photo"><img src="/photos/brady-coaching.webp" width="900" height="1125" alt="Coach Brady Fink teaching a clinch position" loading="lazy" decoding="async"></div>
        <div class="coach-body">
          <p class="kicker">Black belt</p>
          <h3>Brady Fink</h3>
          <p>BJJ black belt with more than two decades in jiu jitsu and MMA, and a coach to top fighters including former UFC Middleweight Champion Michael Bisping.</p>
          <div class="coach-actions"><a class="btn btn-primary btn-sm" href="#request" data-coach="Coach Brady Fink">Request Brady</a><a class="link" href="/brady-fink/">Full bio →</a></div>
        </div>
'''
BRADY_FORM = r'''<section class="section form-band" id="request">
  <div class="wrap">
    <div class="form-grid">
      <div class="form-side">
        <h2 class="display h2">Train with Brady</h2>
        <p class="lead">Tell us what you want to work on and Brady will reach out to find a time. Pricing varies by coach.</p>
        <p class="form-fine">Rather talk now? Call or text <a href="tel:+19495561178">949-556-1178</a>.</p>
      </div>
      '''+private_form("Coach Brady Fink")+r'''
      '''+private_ok+r'''
    </div>
  </div>
</section>'''
BRADY_CTA = r'''<section class="section form-band">
  <div class="wrap cta-band">
    <h2 class="display h2">Your first 3 days are free</h2>
    <p class="lead" style="margin-inline:auto">Kids and adults, Gi and NoGi, with black belt coaching in Costa Mesa.</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="/free-trial/">Get my free 3-day pass</a>
      <a class="btn btn-outline" href="/#schedule">See the schedule</a>
    </div>
  </div>
</section>'''
pl_faq = [
    ("How much are private lessons?", "Send a request and Coach Tony will walk you through pricing before anything is booked. Bring up to 3 more people and you split the cost."),
    ("Who are private lessons for?", "Kids and adults at any level, from nervous first-timers who want a head start to competitors fixing a specific position."),
    ("Can I bring a friend or family member?", "Yes. Private lessons are for 1 to 4 people, and groups split the cost. Parent and kid lessons are popular, and so are family lessons where the parents train along with the kids."),
    ("Where are lessons held?", "On our mats at 2428 Newport Blvd, Unit 7, Costa Mesa."),
]
pl_body = f'''<section class="page-hero">
  <div class="wrap">
    <div class="page-hero-copy">
      {crumbs('Private lessons')}
      <p class="kicker">Private lessons<span class="tiny-star" aria-hidden="true"></span>Kids, adults and families</p>
      <h1 class="display h1">Train private, <em>split the cost</em></h1>
      <p class="lead">The fastest way to get better, with Coach Tony's full attention. Come solo, or bring up to 3 more people and split the cost.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="#request">Request a private lesson</a>
        <a class="btn btn-outline" href="#team">Meet Coach Tony</a>
      </div>
    </div>
    <div class="page-hero-media"><img src="/photos/g-coaching.webp" width="800" height="800" alt="Coach teaching a kids jiu jitsu technique in a private lesson" fetchpriority="high" decoding="async"></div>
  </div>
</section>

<section class="section section-dark" id="team">
  <div class="wrap">
    <div class="section-head center"><h2 class="display h2">{"Choose your coach" if BRADY_PRIVATES else "Coach Tony Misitano"}</h2></div>
    <div class="coach-grid{"" if BRADY_PRIVATES else " one"}">
      <div class="coach reveal">
        <div class="coach-photo"><img src="/photos/coach-tony.webp" width="640" height="640" alt="Coach Tony Misitano smiling in a black gi" loading="lazy" decoding="async"></div>
        <div class="coach-body">
          <p class="kicker">Head coach</p>
          <h3>Tony Misitano</h3>
          <p>BJJ black belt and IBJJF medalist. Tony started at Carlson Gracie Team Chicago and has competed at the highest level since 2018. He has coached hundreds of first-timers, kids and adults alike.</p>
          <div class="coach-actions"><a class="btn btn-primary btn-sm" href="#request" data-coach="Coach Tony Misitano">Request a lesson with Tony</a></div>
        </div>
      </div>
{BRADY_CARD if BRADY_PRIVATES else ''}      </div>
    </div>
  </div>
</section>

<section class="section form-band" id="request">
  <div class="wrap">
    <div class="form-grid">
      <div class="form-side">
        <h2 class="display h2">Tell us what you want to work on</h2>
        {checks(["Parent and kid lessons: learn together, practice at home", "Kids and adults, any level, built around your goals"])}
        <p class="form-fine">Rather talk now? Call or text <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
      </div>
      {private_form()}
      {private_ok}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head center"><h2 class="display h2">Good to know</h2></div>
{faq_html(pl_faq)}
  </div>
</section>
<script>document.addEventListener('click',function(e){{var a=e.target.closest('[data-coach]');if(!a)return;var s=document.getElementById('pCoach');if(s)s.value=a.getAttribute('data-coach');}});</script>'''
w('private-lessons/index.html', page(
    'Private BJJ Lessons in Costa Mesa | Costa Mesa Jiu Jitsu',
    'Private jiu jitsu lessons for 1 to 4 people with black belt Coach Tony Misitano in Costa Mesa, CA. Split the cost with a partner, your kid or the whole family.',
    '/private-lessons/', pl_body,
    ld=[ORG, crumbs_ld('Private lessons', '/private-lessons/'), faq_ld(pl_faq)]))

# ================================================================ /brady-fink/
bf_body = f'''<section class="page-hero">
  <div class="wrap">
    <div class="page-hero-copy">
      {crumbs('Coach Brady Fink')}
      <p class="kicker">Brazilian Jiu Jitsu black belt<span class="tiny-star" aria-hidden="true"></span>MMA coach</p>
      <h1 class="display h1">Coach <em>Brady Fink</em></h1>
      <p class="lead">Brazilian Jiu Jitsu black belt with more than 20 years competing and coaching in jiu jitsu and MMA.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="{'#request' if BRADY_PRIVATES else '/free-trial/'}">{'Book a private with Brady' if BRADY_PRIVATES else 'Try 3 days free'}</a>
        <a class="btn btn-outline" href="{'/free-trial/' if BRADY_PRIVATES else '/#schedule'}">{'Try 3 days free' if BRADY_PRIVATES else 'See the schedule'}</a>
      </div>
    </div>
    <div class="page-hero-media"><img src="/photos/brady-coaching.webp" width="900" height="1125" alt="Coach Brady Fink teaching a clinch position at Costa Mesa Jiu Jitsu" fetchpriority="high" decoding="async"></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split2">
      <div class="bio reveal">
        <p class="kicker">About Brady</p>
        <p>Brady has coached some of the best fighters in the world on striking, grappling and strategy, including former UFC Middleweight Champion Michael Bisping.</p>
        <p>He teaches everyday students with the same care he gives champions.</p>
      </div>
      <div class="panel reveal">
        <p class="kicker">At a glance</p>
        {checks(["Brazilian Jiu Jitsu black belt", "20+ years competing in BJJ and MMA", "Coached former UFC Middleweight Champion Michael Bisping"] + (["Private lessons for kids and adults, any level"] if BRADY_PRIVATES else []))}
        <a class="btn btn-primary" href="{'#request' if BRADY_PRIVATES else '/free-trial/'}">{'Request a private lesson' if BRADY_PRIVATES else 'Try 3 days free'}</a>
      </div>
    </div>
    <div class="gallery" style="margin-top:28px">
      <img class="reveal" src="/photos/brady-seminar.webp" width="1000" height="667" alt="Coach Brady Fink with the coaching team in front of a kids class" loading="lazy" decoding="async">
      <img class="reveal" src="/photos/brady-mats.webp" width="1000" height="667" alt="Coach Brady Fink demonstrating a guard position on the mats" loading="lazy" decoding="async">
      <img class="reveal" src="/photos/brady-class.webp" width="1000" height="667" alt="Coach Brady Fink leading an adult NoGi class" loading="lazy" decoding="async">
    </div>
  </div>
</section>

{BRADY_FORM if BRADY_PRIVATES else BRADY_CTA}'''
w('brady-fink/index.html', page(
    'Coach Brady Fink | BJJ Black Belt | Costa Mesa Jiu Jitsu',
    'Brady Fink is a Brazilian Jiu Jitsu black belt with 20+ years in BJJ and MMA who has coached fighters including former UFC champion Michael Bisping.',
    '/brady-fink/', bf_body, og_type='profile', image='/photos/brady-coaching-wide.webp',
    ld=[ORG, crumbs_ld('Coach Brady Fink', '/brady-fink/'),
        {"@type": "Person", "name": "Brady Fink", "jobTitle": "Brazilian Jiu Jitsu Black Belt Coach", "worksFor": {"@id": SITE + "/#gym"},
         "image": SHARE + "/photos/brady-coaching.webp", "url": SITE + "/brady-fink/"}]))

# ================================================================ /kids-jiu-jitsu/
kid_cards = index[index.index('<a class="program reveal" href="#free-class">'):]
kid_cards = kid_cards[:kid_cards.index('<a class="program reveal" href="#free-class">', kid_cards.index('Youth Jiu Jitsu</h3>'))].strip()
kid_cards = kid_cards.replace('href="#free-class"', 'href="#book"').replace('src="photos/', 'src="/photos/')
reasons = grab('<div class="reasons"', '</div>\n    </div>\n  </div>\n</section>')
reasons = reasons[:reasons.rindex('</div>\n  </div>\n</section>')]
kid_form = trial_form.replace('<option value="Adult (13+)" data-g="adult">An adult (13+)</option>\n', '')
kid_form = kid_form[:kid_form.index('<optgroup label="Adults"')] + kid_form[kid_form.index('<optgroup label="Youth, ages 7 to 12"'):]
kid_form = kid_form.replace('<label for="age">Who is the class for?</label>', '<label for="age">How old is your child?</label>')
kids_faq = [
    ("How old do kids need to be?", "Little Ninjas starts at age 4 and runs through 6. Youth Jiu Jitsu is ages 7 to 12. Teens 13 and up train in the adult classes."),
    ("What should my child wear?", "Athletic clothes with no zippers, buttons or pockets, and a water bottle. Gi classes use a kimono, which we sell in kid sizes, but athletic clothes are fine for the free 3 days."),
    ("Can parents watch?", "Yes. Parents are welcome to watch from the edge of the mat."),
    ("Is jiu jitsu safe for kids?", "Jiu jitsu is a grappling art, so there is no striking in our kids classes. Kids learn to tap, keep good posture and protect their training partners from day one, with coaches watching every pairing."),
    ("How often should my child train?", "Two or three classes a week is a great pace for most kids. The Unlimited Kids membership covers classes five days a week."),
    ("Do kids have to compete?", "No. Competing is totally optional. Kids who want to can train for local tournaments, and we post upcoming events on our <a href=\"/upcoming-tournaments/\">tournaments page</a>."),
    ("Do you work with homeschool families?", "Yes. We partner with iLEAD, Sage Oak and Cabrillo Point Academy, so homeschool families can often use approved education funds for classes."),
    ("How much does it cost?", "The first 3 days are free. Unlimited Kids is $179 a month with a 6-month commitment, or $219 a month month-to-month. Month-to-month has no minimum. Pay the year up front and save 10%: $1,930. A 10-class pack is $250, paid up front, valid 90 days, nontransferable, and it does not auto-renew. You can add a second family member for $120 a month."),
]
kids_body = f'''<section class="page-hero">
  <div class="wrap">
    <div class="page-hero-copy">
      {crumbs('Kids jiu jitsu')}
      <p class="kicker">Ages 4 to 12<span class="tiny-star" aria-hidden="true"></span>Costa Mesa, CA</p>
      <h1 class="display h1">Kids <em>Jiu Jitsu</em></h1>
      <p class="lead">Confidence that lasts longer than a trophy. We teach kids to stay safe, stay calm and treat people well.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="#book">Try 3 days free</a>
        <a class="btn btn-outline" href="#programs">See class times</a>
      </div>
      <p class="kicker">3 days free<span class="tiny-star" aria-hidden="true"></span>6-month, month-to-month, or prepay<span class="tiny-star" aria-hidden="true"></span>Parents welcome to watch</p>
    </div>
    <div class="page-hero-media"><img src="/photos/g-highfive.webp" width="800" height="800" alt="Two kids in white gis high-fiving at Costa Mesa Jiu Jitsu" fetchpriority="high" decoding="async"></div>
  </div>
</section>

<section class="section" id="programs" style="padding-top:0">
  <div class="wrap">
    <div class="section-head"><h2 class="display h2">Find the right class</h2></div>
    <div class="programs programs-2">
      {kid_cards}
    </div>
  </div>
</section>

<section class="section section-dark">
  <div class="wrap">
    <div class="section-head"><h2 class="display h2">What your kid gets out of it</h2></div>
    {reasons}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><h2 class="display h2">Pricing</h2></div>
    <div class="split2">
      <div class="panel reveal">
        <span class="plan-for">Kids</span>
        <div class="plan-name">Unlimited Kids</div>
        <div class="plan-price" style="display:block"><b>$179</b><span>/ month</span><span style="display:block;margin-top:8px">6-month commitment</span></div>
        <p>Unlimited Little Ninjas or Youth classes, five days a week.</p>
        <div class="hero-actions"><a class="btn btn-primary" href="{STRIPE_KIDS}" target="_blank" rel="noopener">Sign up</a><a class="btn btn-ghost" href="{STRIPE_KIDS_M2M}" target="_blank" rel="noopener">Month-to-month $219</a></div>
        <p class="form-fine" style="margin:0">Both start with 3 days free.</p>
        <a class="link" href="{STRIPE_KIDS_12}" target="_blank" rel="noopener">Prepay &amp; Save 10% →</a>
      </div>
      <div class="panel reveal">
        <span class="plan-for">Families</span>
        <div class="plan-name">Family Add-On</div>
        <div class="plan-price"><b>$120</b><span>/ month</span></div>
        <p>Add a sibling or a parent to any unlimited membership.</p>
        <div class="hero-actions"><a class="btn btn-ghost" href="tel:{PHONE_TEL}">Call to add</a></div>
        <p class="form-fine" style="margin:0">{PHONE} or <a href="mailto:{EMAIL}">email us</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section form-band mat-band" id="book">
  {mat_bg}
  <div class="wrap">
    <div class="form-grid">
      <div class="form-side">
        <h2 class="display h2">Your child's first 3 days are on us</h2>
        <p class="lead">Come as often as you like for 3 days, starting the day you sign up. No card, no contract.</p>
        {checks(["Small classes, so coaches know your kid's name", "Parents can watch from the mat edge"])}
        <p class="form-fine">Prefer to talk to a person? Call or text <a href="tel:{PHONE_TEL}" style="color:var(--fg)">{PHONE}</a>.</p>
      </div>
      {kid_form}
      {trial_ok}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head center"><h2 class="display h2">Good to know</h2></div>
{faq_html(kids_faq)}
  </div>
</section>'''
w('kids-jiu-jitsu/index.html', page(
    'Kids Jiu Jitsu in Costa Mesa | Ages 4 to 12 | 3 Days Free',
    'Kids jiu jitsu in Costa Mesa for ages 4 to 12. Little Ninjas and Youth classes build confidence, focus and bully-proof skills. Try 3 days free.',
    '/kids-jiu-jitsu/', kids_body, active_nav='/kids-jiu-jitsu/',
    og_title='Kids Jiu Jitsu in Costa Mesa | 3 Days Free',
    ld=[ORG, crumbs_ld('Kids jiu jitsu', '/kids-jiu-jitsu/'), faq_ld(kids_faq),
        {"@type": "Service", "name": "Kids Jiu Jitsu Classes", "serviceType": "Kids Brazilian Jiu Jitsu classes", "provider": {"@id": SITE + "/#gym"},
         "areaServed": ORG["areaServed"], "audience": {"@type": "PeopleAudience", "suggestedMinAge": 4, "suggestedMaxAge": 12},
         "offers": [{"@type": "Offer", "name": "Free 3-day pass", "price": "0", "priceCurrency": "USD"},
                    {"@type": "Offer", "name": "Unlimited Kids Jiu Jitsu, 6-month commitment", "price": "179", "priceCurrency": "USD"},
                    {"@type": "Offer", "name": "Unlimited Kids Jiu Jitsu, month-to-month", "price": "219", "priceCurrency": "USD"},
                    {"@type": "Offer", "name": "Unlimited Kids Jiu Jitsu, 12 months paid in full", "price": "1930", "priceCurrency": "USD"},
                    {"@type": "Offer", "name": "10-Class Pack", "price": "250", "priceCurrency": "USD"}]}]))

# ================================================================ nearby city pages
# One page per nearby city. Each needs directions and answers that only make sense for people from that city.
# Do not add a city by copying a page and swapping the name: Google treats those as spam ("doorway pages").
# Miles are driving distance to the gym, checked December 22, 2026. Class times come from var SCHED in index.html.
CITY_DAYS = ['Sundays', 'Mondays', 'Tuesdays', 'Wednesdays', 'Thursdays', 'Fridays', 'Saturdays']

def class_time(name):
    """'Little Ninjas' -> ('Monday to Friday', '4:15 PM'), read from var SCHED so it always matches the schedule."""
    rows = [(int(d), int(h), int(m)) for d, h, m, n in re.findall(r"\[(\d),(\d+),(\d+),'([^']+)'", grab('var SCHED = [', '];')) if name in n]
    days, times = sorted({r[0] for r in rows}), {r[1:] for r in rows}
    if not days or len(times) != 1:
        sys.exit(f'City pages: "{name}" no longer has one start time all week. Update class_time() in tools/build.py.')
    h, m = times.pop()
    label = 'Monday to Friday' if days == [1, 2, 3, 4, 5] else ', '.join(CITY_DAYS[d] for d in days)
    return label, f"{h % 12 or 12}:{m:02d} {'PM' if h >= 12 else 'AM'}"

NINJA_T, YOUTH_T, ADULT_T, OPEN_T = (class_time(n)[1] for n in ('Little Ninjas', 'Youth Jiu Jitsu', 'Gi Jiu Jitsu', 'Open Mat'))

def route(start, miles, steps):
    q = 'https://www.google.com/maps/dir/?api=1&amp;origin=' + start.replace(' ', '+') + ',+CA&amp;destination=Costa+Mesa+Jiu+Jitsu,+2428+Newport+Blvd,+Costa+Mesa,+CA+92627'
    return (f'<div class="info-card reveal"><span class="num">{miles} miles</span><h3>From {start.split(",")[0]}</h3><p>{steps}</p>'
            f'<p><a class="link" href="{q}" target="_blank" rel="noopener">Directions with live traffic →</a></p></div>')

CITIES = [
    dict(city='Newport Beach', path='/jiu-jitsu-newport-beach/',
         lead='Our gym is in Costa Mesa, right on Newport Blvd, about 4 miles from the Newport Pier.',
         img='g-coaching', alt='Coach helping two kids in white gis with a technique at Costa Mesa Jiu Jitsu',
         desc='Kids and adult jiu jitsu on Newport Blvd in Costa Mesa, about 4 miles from the Newport Pier. Black belt coaching, Gi and NoGi. Try 3 days free.',
         routes=[('Newport Pier, Newport Beach', '4', 'Take Newport Blvd north. Where it becomes the 55, take the Victoria St / 22nd St exit and stay on Newport Blvd. We are on the right.'),
                 ('Fashion Island, Newport Beach', '6 1/2', 'Take Jamboree Rd to Bristol St, then turn left on Newport Blvd. Turn left at Vanguard Way and left again to come back up Newport Blvd.')],
         faq=[('Is the gym in Newport Beach?', 'No, we are next door in Costa Mesa, at 2428 Newport Blvd, Unit 7. From the Balboa Peninsula it is the same road most of the way.'),
              ('Can siblings of different ages come on the same trip?', f'Yes. Little Ninjas (ages 4 to 6) starts at {NINJA_T} and Youth (ages 7 to 12) at {YOUTH_T}, Monday to Friday. Parents are welcome to watch from the edge of the mat.'),
              ('Can we book a private lesson as a family?', 'Yes. <a href="/private-lessons/">Private lessons</a> with Coach Tony are for 1 to 4 people, and you split the cost.')]),
    dict(city='Santa Ana', path='/jiu-jitsu-santa-ana/',
         lead='Our gym is in Costa Mesa, about 3 miles past South Coast Plaza.',
         img='g-kids-row', alt='Kids in white gis watching a coach demonstrate at Costa Mesa Jiu Jitsu',
         desc='Kids and adult jiu jitsu in Costa Mesa, about 3 miles from South Coast Plaza and 7 1/2 miles from Downtown Santa Ana. Try 3 days free.',
         routes=[('Downtown Santa Ana', '7 1/2', 'Take Main St south to MacArthur Blvd, then the 55 south. Exit at Del Mar Ave / Fair Dr and stay on Newport Blvd. Turn left at Vanguard Way and left again.'),
                 ('South Coast Plaza, Costa Mesa', '3', 'No freeway needed. Take Bristol St to Newport Blvd and turn right. Turn left at Vanguard Way and left again.')],
         faq=[('Can I make the adult class after work?', f'Adult classes start at {ADULT_T}, Monday to Friday. Weeknight traffic on the 55 can be slow, so check the live directions above before you leave.'),
              ('What if weeknights do not work?', f'Come to Open Mat on Saturday at {OPEN_T}. It is free and open to all ages.'),
              ('What does it cost for a family?', 'Unlimited Kids is $179 a month and Unlimited Adult is $189 a month with a 6-month commitment. A second family member is $120 a month. <a href="/pricing/">See all pricing</a>.')]),
    dict(city='Irvine', path='/jiu-jitsu-irvine/',
         lead='Our gym is in Costa Mesa, about 6 miles from UC Irvine.',
         img='beginners-tall', alt='Two adults drilling NoGi jiu jitsu at Costa Mesa Jiu Jitsu',
         desc='Adult and kids jiu jitsu in Costa Mesa, about 6 miles from UC Irvine and 7 miles from Woodbridge. Beginners welcome. Try 3 days free.',
         routes=[('UC Irvine, Irvine', '6', 'Take Bison Ave to the 73 north, then the 55 south. Exit at Del Mar Ave / Fair Dr and stay on Newport Blvd. Turn left at Vanguard Way and left again.'),
                 ('Woodbridge, Irvine', '7', 'Take Culver Dr to the 405 north, then the 55 south. Exit at Del Mar Ave / Fair Dr and stay on Newport Blvd. Turn left at Vanguard Way and left again.')],
         faq=[('Can my kid and I both train in one trip?', f'Yes. Youth class (ages 7 to 12) starts at {YOUTH_T} and the adult class follows at {ADULT_T}, Monday to Friday.'),
              ('Is there an option if I cannot come every week?', 'Yes. The 10-class pack is $250, paid up front and valid 90 days. It does not auto-renew, so it can suit a busy work or school schedule. <a href="/pricing/">See all pricing</a>.'),
              ('Can teens train?', 'Yes. Teens 13 and up train in the adult classes.')]),
]
for c in CITIES:
    city = c['city']
    c_body = f"""<section class="page-hero">
  <div class="wrap">
    <div class="page-hero-copy">
      {crumbs(city)}
      <h1 class="display h1">Jiu Jitsu near <em>{city}</em></h1>
      <p class="lead">{c['lead']} Kids from age 4 and adults, Gi and NoGi, with black belt coaching.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="#book">Try 3 days free</a>
        <a class="btn btn-outline" href="#directions">Get directions</a>
      </div>
    </div>
    <div class="page-hero-media"><img src="/photos/{c['img']}.webp" width="{900 if c['img'] == 'beginners-tall' else 800}" height="{1200 if c['img'] == 'beginners-tall' else 800}" alt="{c['alt']}" fetchpriority="high" decoding="async"></div>
  </div>
</section>

<section class="section section-dark" id="directions">
  <div class="wrap">
    <div class="section-head"><h2 class="display h2">Getting here from {city}</h2></div>
    <div class="split2">
      {route(*c['routes'][0])}
      {route(*c['routes'][1])}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split2" style="row-gap:56px">
      <div>
        <div class="section-head"><h2 class="display h2">Class times</h2></div>
        <div class="panel">
          <div class="times" style="border-top:0;padding-top:0;margin-top:0">
            <div><b>Little Ninjas, ages 4 to 6</b><span>Mon to Fri, {NINJA_T}</span></div>
            <div><b>Youth, ages 7 to 12</b><span>Mon to Fri, {YOUTH_T}</span></div>
            <div><b>Adults and teens 13+</b><span>Mon to Fri, {ADULT_T}</span></div>
            <div><b>Open Mat, free</b><span>Saturday, {OPEN_T}</span></div>
          </div>
          <a class="link" href="/#schedule">Full schedule →</a>
        </div>
      </div>
      <div>
        <div class="section-head"><h2 class="display h2">Good to know</h2></div>
{faq_html(c['faq'])}
      </div>
    </div>
  </div>
</section>

<section class="section form-band mat-band" id="book">
  {mat_bg}
  <div class="wrap">
    <div class="form-grid">
      <div class="form-side">
        <h2 class="display h2">Your first 3 days are free</h2>
        <p class="lead">Your 3 days start the day you sign up.</p>
        <p class="form-fine">Prefer to talk to a person? Call or text <a href="tel:{PHONE_TEL}" style="color:var(--fg)">{PHONE}</a>.</p>
      </div>
      {trial_form}
      {trial_ok}
    </div>
  </div>
</section>"""
    w(c['path'].strip('/') + '/index.html', page(
        f'Jiu Jitsu near {city} | Kids & Adult BJJ | Costa Mesa Jiu Jitsu', c['desc'], c['path'], c_body,
        ld=[ORG, crumbs_ld(city, c['path']), faq_ld(c['faq'])]))

# ================================================================ /waiver/
# Online liability waiver. Agreement text: tools/waiver-terms.html. Page: tools/waiver-page.html. Script: assets/waiver.js.
# Signed waivers go to the Google Apps Script (tools/google-sheet-backup.gs), which builds the PDF from the
# frozen copy at /waiver/terms/<WAIVER_VERSION>.html and emails it. DRAFT pending attorney review.
# Changing the agreement text? Bump WAIVER_VERSION (old versions stay published so old signatures still match).
WAIVER_VERSION = '2026-12-02'
ENTITY_LEGAL = ''   # legal name of the company that owns the gym, e.g. 'Example Holdings LLC'. Shown in section 1.
WAIVER_SHEET_URL = 'https://script.google.com/macros/s/AKfycbyZ0EI_Cq5wvFBlQ_vXDkqYB94jN8FJrmQJZ3XB3CKEXAgRZ8D8JnHimtU3FHQbKXPN/exec'
_tools = os.path.dirname(os.path.abspath(__file__))
terms = open(os.path.join(_tools, 'waiver-terms.html'), encoding='utf-8').read()
terms = re.sub(r'^<!--.*?-->\s*', '', terms, flags=re.S)
terms = terms.replace('{{ENTITY}}', (', owned and operated by ' + ENTITY_LEGAL) if ENTITY_LEGAL else ', and the business entity that owns and operates it')
INIT_LABELS = {'risk': 'Assumption of risk', 'release': 'Release', 'indemnity': 'Indemnity', 'info': 'Info sheets', 'minors': 'Minors'}
def _init_box(m):
    k = m.group(1)
    hid = ' hidden' if k == 'minors' else ''
    req = '' if k == 'minors' else ' required'
    return (f'<div class="w-init" data-init="{k}"{hid}><label for="init_{k}">Initials <span class="sr-only">for {INIT_LABELS[k]}</span></label>'
            f'<input id="init_{k}" name="init_{k}" type="text" maxlength="4" autocomplete="off" autocapitalize="characters"{req}></div>')
terms_page = re.sub(r'<!--INIT:(\w+)-->', _init_box, terms)
terms_frozen = re.sub(r'\s*<!--INIT:\w+-->', '', terms)
wv_body = (open(os.path.join(_tools, 'waiver-page.html'), encoding='utf-8').read()
           .replace('{{CRUMBS}}', crumbs('Waiver')).replace('{{TERMS}}', terms_page)
           .replace('{{VERSION}}', WAIVER_VERSION).replace('{{SHEET_URL}}', WAIVER_SHEET_URL))
w('waiver/index.html', page(
    'Liability Waiver | Costa Mesa Jiu Jitsu',
    'Sign the Costa Mesa Jiu Jitsu liability waiver online before your first class. Parents or guardians sign for students under 18.',
    '/waiver/', wv_body, noindex=True, hl=False,
    ld=[ORG, crumbs_ld('Waiver', '/waiver/')]))
# Frozen copy for the signed PDFs. Never edit a published version; add a new one.
w('waiver/terms/' + WAIVER_VERSION + '.html',
  '<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow">\n'
  '<title>Costa Mesa Jiu Jitsu waiver, version ' + WAIVER_VERSION + '</title></head>\n<body>\n<!--TERMS-->\n'
  + terms_frozen.strip() + '\n<!--/TERMS-->\n</body></html>\n')

# ================================================================ /beginners-course/
bc_faq = [
    ("Who is this course for?", "Adults who have never trained before. If you have never stepped on a jiu jitsu mat, this course is built for you."),
    ("Do I need any experience?", "No. Everyone in the course is starting from zero. Professor Tony teaches the basics step by step."),
    ("What is included?", "Eight classes over 4 weeks, plus your uniform (gi). The course is $199, a $399 value."),
    ("When does it meet?", "Mondays and Wednesdays at 6:15 PM. The first session is Monday, January 11, 2027."),
    ("When should I register?", "Register by Wednesday, January 6 so we can order your gi."),
    ("Will there be another course after this one?", "Yes. A new course starts every 4 weeks."),
    ("What should I wear?", "Your gi is included with the course. Bring a water bottle."),
    ("Can I try a class for free instead?", "Yes. The free 3-day pass is still available for regular classes. <a href=\"/free-trial/\">Get a free 3-day pass</a>."),
    ("Where is the gym?", "2428 Newport Blvd, Unit 7, Costa Mesa, CA 92627."),
]
bc_body = f'''<section class="page-hero">
  <div class="wrap">
    <div class="page-hero-copy">
      {crumbs('Beginners course')}
      <p class="kicker">Starts January 11, 2027</p>
      <h1 class="display h1">4-Week Adult <em>Beginners</em> Course</h1>
      <div class="price-tag"><span class="display">$199</span><small>$399 value, gi included</small></div>
      <p class="lead">For adults who have never trained before. Eight classes over 4 weeks of American Jiu Jitsu, taught by Professor Tony.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="{STRIPE_BEGINNERS}" target="_blank" rel="noopener">Register</a>
        <a class="btn btn-outline" href="#faq">Read the FAQ</a>
      </div>
      <p class="kicker">Gi included<span class="tiny-star" aria-hidden="true"></span>Mon and Wed, 6:15 PM</p>
    </div>
    <div class="page-hero-media"><img src="/photos/beginners-tall.webp" width="900" height="1200" alt="Two adults drilling jiu jitsu at Costa Mesa Jiu Jitsu" fetchpriority="high" decoding="async"></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="cards3">
      <div class="info-card reveal"><span class="num">01</span><h3>Start from zero</h3><p>This course is for adults who have never trained before. You learn the basics with other first-timers.</p></div>
      <div class="info-card reveal"><span class="num">02</span><h3>Gi included</h3><p>$199 covers 8 classes and your uniform. That is a $399 value. Register by Wednesday, January 6 so we can order your gi.</p></div>
      <div class="info-card reveal"><span class="num">03</span><h3>Professor Tony</h3><p>Mondays and Wednesdays at 6:15 PM, 8 classes over 4 weeks. A new course starts every 4 weeks.</p></div>
    </div>
  </div>
</section>

<section class="section section-dark">
  <div class="wrap">
    <div class="split2">
      <div class="panel reveal">
        <p class="kicker">What to expect</p>
        <h2 class="display h3">A clear first month on the mats</h2>
        {checks(["Friendly coaching from day one", "Safety first: tapping, posture and control", "The basic positions, taught in order", "Partner drilling at a beginner pace", "A small group of adults who are also new"])}
      </div>
      <div class="panel reveal">
        <p class="kicker">Schedule and place</p>
        <h2 class="display h3">When, where and how to join</h2>
        <div class="times">
          <div><b>Monday</b><span>6:15 PM</span></div>
          <div><b>Wednesday</b><span>6:15 PM</span></div>
        </div>
        <p>8 classes over 4 weeks at 2428 Newport Blvd, Unit 7, Costa Mesa, CA 92627. First session starts Monday, January 11, 2027. Register by Wednesday, January 6 so we can order your gi.</p>
        <a class="btn btn-primary" href="{STRIPE_BEGINNERS}" target="_blank" rel="noopener">Register</a>
        <p class="form-fine">Questions? Call or text <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section-dark mat-band faq-band" id="faq">
  {mat_bg}
  <div class="wrap">
    <div class="section-head center"><h2 class="display h2">Good to know</h2></div>
{faq_html(bc_faq)}
  </div>
</section>

<section class="section">
  <div class="wrap cta-band">
    <p class="kicker">$199<span class="tiny-star" aria-hidden="true"></span>Gi included<span class="tiny-star" aria-hidden="true"></span>Starts January 11, 2027</p>
    <h2 class="display h2">Ready to start from zero?</h2>
    <p class="lead" style="margin-inline:auto">Register by Wednesday, January 6 so we can order your gi. A new course starts every 4 weeks.</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="{STRIPE_BEGINNERS}" target="_blank" rel="noopener">Register</a>
      <a class="btn btn-outline" href="/free-trial/">Try 3 days free instead</a>
    </div>
  </div>
</section>'''
w('beginners-course/index.html', page(
    '4-Week Adult Beginners Course in Costa Mesa | BJJ, Gi Included',
    '4-week adult beginners BJJ course in Costa Mesa for people who have never trained. $199 ($399 value) with a gi included. Mondays and Wednesdays at 6:15 PM. First session January 11, 2027.',
    '/beginners-course/', bc_body, active_nav='/beginners-course/',
    og_title='4-Week Adult Beginners Course | Costa Mesa Jiu Jitsu',
    og_desc='Start Brazilian Jiu Jitsu from zero. 8 classes over 4 weeks, $199 with a gi included. Mondays and Wednesdays at 6:15 PM in Costa Mesa.',
    ld=[ORG, crumbs_ld('Beginners course', '/beginners-course/'), faq_ld(bc_faq),
        {"@type": "Course", "name": "4-Week Adult Beginners Course",
         "description": "A 4-week American Jiu Jitsu course for adults who have never trained before. 8 classes, gi included.",
         "provider": {"@id": SITE + "/#gym"},
         "offers": {"@type": "Offer", "price": "199", "priceCurrency": "USD", "url": STRIPE_BEGINNERS,
                    "availability": "https://schema.org/InStock"},
         "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "onsite",
                               "startDate": "2027-01-11", "endDate": "2027-02-03",
                               "location": {"@id": SITE + "/#gym"},
                               "instructor": {"@type": "Person", "name": "Tony Misitano"}}}]))

# ================================================================ legal pages
# Wording lives in tools/legal-privacy.html and tools/legal-sms-terms.html. It matches the El Dojo member
# portal (eldojo.ossdojo.com/privacy and /sms-terms) and is what the phone carriers review for the texting
# registration. Do not reword the text messaging lines.
for fn, src, path, title, desc, name in [
    ('privacy-policy/index.html', 'legal-privacy.html', '/privacy-policy/', 'Privacy Policy | Costa Mesa Jiu Jitsu',
     'Privacy Policy for Costa Mesa Jiu Jitsu, including the text messaging program. 2428 Newport Blvd, Unit 7, Costa Mesa, CA 92627.', 'Privacy Policy'),
    ('terms-of-service/index.html', 'legal-sms-terms.html', '/terms-of-service/', 'SMS Terms | Costa Mesa Jiu Jitsu',
     'SMS Terms for the Costa Mesa Jiu Jitsu text messaging program: what we text, message frequency, rates, opting out with STOP and help with HELP.', 'SMS Terms')]:
    blk = open(os.path.join(REPO, 'tools', src), encoding='utf-8').read().strip()
    body = f'<div class="legal-wrap"><div class="wrap"><article class="legal">\n{blk}\n</article></div></div>'
    w(fn, page(title, desc, path, body, ld=[ORG, crumbs_ld(name, path)]))

# ================================================================ redirects, sitemap, robots
redirects = '''# Costa Mesa Jiu Jitsu redirects (Netlify)
# Real pages always win over these rules. First match wins.
# Old WordPress URLs go to their closest new page or the home page, so nothing on the old site ends in a 404.

# Builder scripts and data are in the repo but not meant to be browsed
/tools/*                 /                         301!
/README.md               /                         301!
/AGENTS.md               /                         301!
/CLAUDE.md               /                         301!
/.cursor/*               /                         301!
/.github/*               /                         301!

# Old pages that have a new home
/coach-brady-fink        /brady-fink/              301
/author/coach-brady      /brady-fink/              301
/beginners               /free-trial/              301
/beginner                /free-trial/              301
/beginners-classes       /beginners-course/        301
/beginners-classes/*     /beginners-course/        301
/free-class              /free-trial/              301
/privates                /private-lessons/         301
/memberships             /pricing/                 301
/sms-terms               /terms-of-service/        301

# Old pages folded into sections of the home page
/schedule                /#schedule                301
/coaches                 /#coaches                 301
/youth                   /kids-jiu-jitsu/          301
/kids                    /kids-jiu-jitsu/          301
/youth-jiu-jitsu         /kids-jiu-jitsu/          301
/kids-bjj                /kids-jiu-jitsu/          301
/youth-bjj               /kids-jiu-jitsu/          301
/contact                 /#contact                 301
/store                   /#shop                    301
/gear-suggestions        /#shop                    301
/portfolio/*             /#shop                    301
/project-type/*          /#shop                    301

# Old sitemaps point to the new one
/sitemap_index.xml       /sitemap.xml              301
/post-sitemap.xml        /sitemap.xml              301
/page-sitemap.xml        /sitemap.xml              301
/portfolio-sitemap.xml   /sitemap.xml              301
/category-sitemap.xml    /sitemap.xml              301
/project-type-sitemap.xml /sitemap.xml             301
/author-sitemap.xml      /sitemap.xml              301
/wp-sitemap.xml          /sitemap.xml              301

# Every other old WordPress page goes to the home page
/class-recaps            /                         301
/members                 /                         301
/activate                /                         301
/create-account          /                         301
/footer                  /                         301
/yoga                    /                         301
/nogi-fundamentals-september-16th-2025 /                       301
/category/*              /                         301
/author/*                /                         301
/tag/*                   /                         301
/feed                    /                         301
/comments/*              /                         301
/wp-admin/*              /                         301
/wp-admin                /                         301
/wp-login.php            /                         301
/wp-content/*            /                         301
/wp-json/*               /                         301
/xmlrpc.php              /                         301
/home                    /                         301
/index.php               /                         301
/blog                    /                         301
/blog/*                  /                         301

# Any other unknown address is caught by 404.html, which forwards visitors to the home page.
# (A catch-all "/*  /  301" rule does not work on Netlify: it is treated as a redirect loop.)
'''
w('_redirects', redirects)
w('404.html', '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Costa Mesa Jiu Jitsu</title>
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url=/">
<script>location.replace('/');</script>
<style>html,body{margin:0;height:100%;background:#070c0e;color:#fff;font-family:Manrope,'Helvetica Neue',Arial,sans-serif}body{display:grid;place-items:center;text-align:center}a{color:#f0544f}</style>
</head>
<body><p>Taking you to <a href="/">Costa Mesa Jiu Jitsu</a>...</p></body>
</html>
''')

urls = [('/', '1.0', 'weekly'), ('/free-trial/', '0.9', 'monthly'), ('/beginners-course/', '0.9', 'monthly'), ('/kids-jiu-jitsu/', '0.9', 'monthly'),
        ('/pricing/', '0.8', 'monthly'), ('/private-lessons/', '0.8', 'monthly'), ('/brady-fink/', '0.6', 'yearly'), ('/jiu-jitsu-newport-beach/', '0.7', 'monthly'), ('/jiu-jitsu-santa-ana/', '0.7', 'monthly'), ('/jiu-jitsu-irvine/', '0.7', 'monthly'), ('/upcoming-tournaments/', '0.7', 'weekly'), ('/timer/', '0.5', 'monthly'),
        ('/privacy-policy/', '0.2', 'yearly'), ('/terms-of-service/', '0.2', 'yearly')]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><changefreq>{c}</changefreq><priority>{p}</priority></url>\n' for u, p, c in urls) + '</urlset>\n'
w('sitemap.xml', sm)
BOTS = ['Googlebot', 'Bingbot', 'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User',
        'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot', 'Applebot-Extended', 'DuckDuckBot']
w('robots.txt', '# Search engines and AI assistants are welcome to read and cite this site.\n'
  + ''.join(f'User-agent: {b}\n' for b in BOTS) + 'Allow: /\nDisallow: /tools/\n\n'
  + 'User-agent: *\nAllow: /\nDisallow: /tools/\n\n' + f'Sitemap: {SITE}/sitemap.xml\n')
w('llms.txt', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'llms.txt'), encoding='utf-8').read().replace('{SITE}', SITE))
print('built', [u for u, _, _ in urls])
