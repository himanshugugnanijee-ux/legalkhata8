# -*- coding: utf-8 -*-
# All internal links/assets are RELATIVE (no leading "/") so the site works
# both when hosted at a domain root AND when opened directly via file://.
# `root` = "" for pages at the site root, "../" for pages one folder deep
# (e.g. services/*.html).

SOCIAL_ICONS = '''
<a href="https://api.whatsapp.com/send/?phone=917048915155&text&app_absent=0" target="_blank" rel="noopener" aria-label="WhatsApp" title="WhatsApp"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5.1-1.3A10 10 0 1 0 12 2zm5.7 14.2c-.2.7-1.4 1.3-2 1.4-.5.1-1.2.1-1.9-.1-.4-.1-1-.3-1.7-.6-3-1.3-4.9-4.3-5-4.5-.1-.2-1.2-1.6-1.2-3s.7-2.1 1-2.4c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5.2.5.7 1.8.8 1.9.1.2.1.4 0 .6-.1.2-.2.3-.4.5-.2.2-.4.4-.5.6-.2.2-.3.4-.1.7.2.3.9 1.5 2 2.4 1.3 1.2 2.4 1.5 2.8 1.7.3.1.5.1.7-.1.2-.2.8-.9 1-1.2.2-.3.4-.2.7-.1.3.1 1.7.8 2 .9.3.2.5.2.6.4.1.1.1.7-.1 1.4z"/></svg></a>
<a href="https://www.facebook.com/legalkhata" target="_blank" rel="noopener" aria-label="Facebook" title="Facebook"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M13.5 22v-8.5H16l.4-3H13.5V8.5c0-.9.2-1.5 1.6-1.5H16.5V4.3c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4V10.5H8v3h2.3V22h3.2z"/></svg></a>
<a href="https://x.com/KhataLegal?s=09" target="_blank" rel="noopener" aria-label="X (Twitter)" title="X / Twitter"><svg viewBox="0 0 24 24" fill="currentColor" width="14" height="14"><path d="M3 3h4.6l4 5.6L16.4 3H21l-6.9 8.6L21.5 21h-4.6l-4.4-6.1L6.9 21H2.3l7.2-9L3 3z"/></svg></a>
<a href="https://www.instagram.com/legalkhata/" target="_blank" rel="noopener" aria-label="Instagram" title="Instagram"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2c2.7 0 3.1 0 4.1.1 1.1 0 1.8.2 2.5.5.7.3 1.2.6 1.7 1.1.5.5.9 1 1.1 1.7.3.7.4 1.4.5 2.5 0 1 .1 1.4.1 4.1s0 3.1-.1 4.1c0 1.1-.2 1.8-.5 2.5-.3.7-.6 1.2-1.1 1.7-.5.5-1 .9-1.7 1.1-.7.3-1.4.4-2.5.5-1 0-1.4.1-4.1.1s-3.1 0-4.1-.1c-1.1 0-1.8-.2-2.5-.5-.7-.3-1.2-.6-1.7-1.1-.5-.5-.9-1-1.1-1.7-.3-.7-.4-1.4-.5-2.5C2 15.1 2 14.7 2 12s0-3.1.1-4.1c0-1.1.2-1.8.5-2.5.3-.7.6-1.2 1.1-1.7.5-.5 1-.9 1.7-1.1.7-.3 1.4-.4 2.5-.5C8.9 2 9.3 2 12 2zm0 1.8c-2.6 0-3 0-4 .1-.9 0-1.4.2-1.7.3-.4.2-.7.3-1 .6-.3.3-.5.6-.6 1-.1.3-.3.8-.3 1.7-.1 1-.1 1.4-.1 4s0 3 .1 4c0 .9.2 1.4.3 1.7.2.4.3.7.6 1 .3.3.6.5 1 .6.3.1.8.3 1.7.3 1 .1 1.4.1 4 .1s3 0 4-.1c.9 0 1.4-.2 1.7-.3.4-.2.7-.3 1-.6.3-.3.5-.6.6-1 .1-.3.3-.8.3-1.7.1-1 .1-1.4.1-4s0-3-.1-4c0-.9-.2-1.4-.3-1.7-.2-.4-.3-.7-.6-1-.3-.3-.6-.5-1-.6-.3-.1-.8-.3-1.7-.3-1-.1-1.4-.1-4-.1zm0 3.5a4.7 4.7 0 1 1 0 9.4 4.7 4.7 0 0 1 0-9.4zm0 1.8a2.9 2.9 0 1 0 0 5.8 2.9 2.9 0 0 0 0-5.8zm5-2a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0z"/></svg></a>
<a href="https://www.youtube.com/channel/UCQqO8y7aUGpNc-1quC77spA" target="_blank" rel="noopener" aria-label="YouTube" title="YouTube"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M22 12s0-3.2-.4-4.7c-.2-.9-.9-1.6-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.5c-.9.2-1.6.9-1.8 1.8C2 8.8 2 12 2 12s0 3.2.4 4.7c.2.9.9 1.6 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.5c.9-.2 1.6-.9 1.8-1.8.4-1.5.4-4.7.4-4.7zM10 15.3V8.7L15.8 12 10 15.3z"/></svg></a>
<a href="https://www.justdial.com/Delhi/LEGAL-KHATA-(-DIGITAL-SIGNATURE---TAX-CONSULTANT)-Rohini-Sector-6/011PXX11-XX11-150814171556-U2F7_BZDET?via=scode" target="_blank" rel="noopener" aria-label="Justdial" title="Justdial"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2 2 7v10l10 5 10-5V7L12 2zm0 2.2 7.3 3.6L12 11.4 4.7 7.8 12 4.2zM4 9.6l7 3.5v6.7l-7-3.5V9.6zm9 10.2v-6.7l7-3.5v6.7l-7 3.5z"/></svg></a>
<a href="https://share.google/VOcR9iYmymePl2j41" target="_blank" rel="noopener" aria-label="Google" title="Find us on Google"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M21.6 12.2c0-.7-.1-1.4-.2-2H12v3.9h5.4c-.2 1.3-.9 2.3-2 3v2.5h3.2c1.9-1.7 2.9-4.3 2.9-7.4z"/><path d="M12 22c2.6 0 4.9-.9 6.5-2.4l-3.2-2.5c-.9.6-2 .9-3.3.9-2.5 0-4.7-1.7-5.4-4H3.3v2.6C4.9 19.7 8.2 22 12 22z"/><path d="M6.6 13.9c-.2-.6-.3-1.2-.3-1.9s.1-1.3.3-1.9V7.5H3.3A9.9 9.9 0 0 0 2 12c0 1.6.4 3.1 1.3 4.5l3.3-2.6z"/><path d="M12 6.1c1.4 0 2.7.5 3.7 1.4l2.8-2.8C16.9 3 14.6 2 12 2 8.2 2 4.9 4.3 3.3 7.5l3.3 2.6c.7-2.3 2.9-4 5.4-4z"/></svg></a>
'''

def head(title, desc, canonical, root=""):
    return f'''<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://www.legalkhata.com{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://www.legalkhata.com/assets/images/logo.png">
<link rel="icon" href="{root}assets/images/favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="{root}assets/images/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="{root}assets/images/favicon-180.png">
<link rel="manifest" href="{root}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@500;600;700&family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/css/style.css">
'''

def topbar(root=""):
    return f'''<div class="topbar">
  <div class="container">
    <div class="topbar-left">
      <a href="mailto:infolegalkhata@gmail.com">✉ infolegalkhata@gmail.com</a>
      <a href="https://api.whatsapp.com/send/?phone=917048915155&text&app_absent=0" target="_blank" rel="noopener">📱 WhatsApp: +91 70489 15155</a>
      <span data-country-flag>🇮🇳</span> Serving <span data-country-name>India</span> clients today
    </div>
    <div class="social-row" aria-label="Legal Khata on social media">{SOCIAL_ICONS}</div>
  </div>
</div>'''

def header(active, root=""):
    def a(label, href, key):
        cls = ' class="active"' if key == active else ''
        return f'<a href="{root}{href}"{cls}>{label}</a>'
    nav = a("Home","index.html","home") + a("About","about.html","about") + a("Services","index.html#services","services") + \
          a("Countries","index.html#countries","countries") + a("Pricing / Consultation","contact.html","pricing") + \
          a("Blog","blog.html","blog") + a("Contact","contact.html","contact")
    return f'''<header class="site-header">
  <div class="header-inner container">
    <a href="{root}index.html" class="brand"><img src="{root}assets/images/logo.png" alt="Legal Khata logo"></a>
    <nav class="main-nav" aria-label="Primary">{nav}</nav>
    <div class="header-cta">
      <div class="country-select">
        <button class="country-select-btn" aria-haspopup="true" aria-expanded="false">
          <span class="flag" data-country-flag>🇮🇳</span><span data-country-name>India</span><span class="chev"></span>
        </button>
        <div class="country-menu">
          <div class="country-menu-label">Choose your country</div>
          <div class="country-option" data-country="india" data-href="{root}india.html"><span class="flag">🇮🇳</span><div><div class="name">India</div><div class="desc">GST · Income Tax · Registration</div></div><span class="stamp-mark">ACTIVE</span></div>
          <div class="country-option" data-country="australia" data-href="{root}australia.html"><span class="flag">🇦🇺</span><div><div class="name">Australia</div><div class="desc">ABN · GST · Pty Ltd</div></div><span class="stamp-mark">ACTIVE</span></div>
          <div class="country-option" data-country="canada" data-href="{root}canada.html"><span class="flag">🇨🇦</span><div><div class="name">Canada</div><div class="desc">Incorporation · GST/HST</div></div><span class="stamp-mark">ACTIVE</span></div>
          <div class="country-option" data-country="usa" data-href="{root}usa.html"><span class="flag">🇺🇸</span><div><div class="name">USA</div><div class="desc">LLC · EIN · Sales Tax</div></div><span class="stamp-mark">ACTIVE</span></div>
        </div>
      </div>
      <a href="#" class="btn btn-primary btn-sm" data-enquiry-open>Get Consultation</a>
      <button class="hamburger" aria-label="Open menu"><span></span><span></span><span></span></button>
    </div>
  </div>
  <div class="mobile-panel">
    <div class="mobile-panel-head">
      <img src="{root}assets/images/logo.png" alt="Legal Khata" style="height:36px;">
      <button class="mobile-panel-close" aria-label="Close menu" style="background:none;border:none;font-size:26px;">&times;</button>
    </div>
    {nav}
    <a href="https://api.whatsapp.com/send/?phone=917048915155&text&app_absent=0" target="_blank" rel="noopener">WhatsApp Us</a>
  </div>
</header>'''

def footer(root=""):
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div>
        <div class="footer-brand-word">Legal Khata</div>
        <p style="font-size:13.5px;">Accounting, taxation, registration and compliance consultancy serving India, Australia, Canada and the USA.</p>
        <div class="social-row" style="margin-top:16px;">{SOCIAL_ICONS}</div>
      </div>
      <div class="footer-col"><h4>India</h4><ul>
        <li><a href="{root}india.html">GST</a></li><li><a href="{root}india.html">Income Tax</a></li>
        <li><a href="{root}india.html">Company Formation</a></li><li><a href="{root}india.html">Accounting</a></li>
        <li><a href="{root}india.html">Compliance</a></li></ul></div>
      <div class="footer-col"><h4>Australia</h4><ul>
        <li><a href="{root}australia.html">Business Registration</a></li><li><a href="{root}australia.html">Tax</a></li>
        <li><a href="{root}australia.html">Accounting</a></li><li><a href="{root}australia.html">Compliance</a></li></ul></div>
      <div class="footer-col"><h4>Canada</h4><ul>
        <li><a href="{root}canada.html">Incorporation</a></li><li><a href="{root}canada.html">GST/HST</a></li>
        <li><a href="{root}canada.html">Tax</a></li><li><a href="{root}canada.html">Accounting</a></li></ul></div>
      <div class="footer-col"><h4>USA</h4><ul>
        <li><a href="{root}usa.html">LLC Formation</a></li><li><a href="{root}usa.html">Corporation Formation</a></li>
        <li><a href="{root}usa.html">Tax</a></li><li><a href="{root}usa.html">Accounting</a></li></ul></div>
      <div class="footer-col"><h4>Company</h4><ul>
        <li><a href="{root}about.html">About</a></li><li><a href="{root}contact.html">Contact</a></li>
        <li><a href="{root}blog.html">Blog</a></li><li><a href="{root}index.html#faq">FAQs</a></li></ul></div>
    </div>
    <div class="footer-disclaimer">
      Legal Khata provides general information for accounting, taxation, registration and compliance purposes. Laws and regulations vary by country, state and province and may change over time. Nothing on this website constitutes legal, tax or financial advice, and users should obtain appropriate professional advice for their specific circumstances.
    </div>
    <div class="footer-bottom">
      <div>© <span class="js-year">2026</span> Legal Khata. All rights reserved.</div>
      <div class="footer-legal-links">
        <a href="{root}privacy.html">Privacy Policy</a>
        <a href="{root}terms.html">Terms &amp; Conditions</a>
        <a href="{root}disclaimer.html">Disclaimer</a>
      </div>
    </div>
  </div>
</footer>'''

def enquiry_popup(default_country="india"):
    opts = {"india":"🇮🇳 India","australia":"🇦🇺 Australia","canada":"🇨🇦 Canada","usa":"🇺🇸 USA"}
    options_html = ""
    for k,v in opts.items():
        sel = " selected" if k==default_country else ""
        options_html += f'<option value="{k}"{sel}>{v}</option>'
    return f'''<div class="overlay"></div>
<button class="enquiry-toggle" data-enquiry-open>Enquire Now</button>
<aside class="enquiry-panel">
  <div class="enquiry-head">
    <div><h3>How Can We Help You?</h3><p>Tell us what you need — we'll respond shortly.</p></div>
    <button class="enquiry-close" aria-label="Close">&times;</button>
  </div>
  <div class="enquiry-body">
    <form data-enquiry-form>
      <div class="form-field"><label>Full Name</label><input type="text" name="fullName" placeholder="Your name" required></div>
      <div class="form-field"><label>Mobile Number</label><input type="tel" name="mobile" placeholder="+91 98765 43210" required></div>
      <div class="form-field"><label>Email Address</label><input type="email" name="email" placeholder="you@example.com" required></div>
      <div class="form-field"><label>Country</label><select name="country">{options_html}</select></div>
      <div class="form-field"><label>Service Required</label><select name="service"><option value="">Select a service</option></select></div>
      <div class="form-field"><label>Message / Query</label><textarea name="message" placeholder="Briefly describe what you need"></textarea></div>
      <button type="submit" class="btn btn-primary btn-block">Submit Query</button>
      <div class="form-status" role="status"></div>
      <a href="https://api.whatsapp.com/send/?phone=917048915155&text&app_absent=0" target="_blank" rel="noopener" class="btn btn-whatsapp btn-block" style="margin-top:10px;">Chat on WhatsApp instead</a>
    </form>
  </div>
</aside>'''

def scripts(root=""):
    return f'<script src="{root}assets/js/main.js"></script>\n<script>document.querySelectorAll(".js-year").forEach(function(e){{e.textContent=new Date().getFullYear();}});</script>'

def page(title, desc, canonical, active, body, default_country="india", extra_head="", auto_enquiry=False, root=""):
    ae = ' data-auto-enquiry' if auto_enquiry else ''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
{head(title, desc, canonical, root)}{extra_head}
</head>
<body{ae}>
{topbar(root)}
{header(active, root)}
{body}
{footer(root)}
{enquiry_popup(default_country)}
{scripts(root)}
</body>
</html>
'''
