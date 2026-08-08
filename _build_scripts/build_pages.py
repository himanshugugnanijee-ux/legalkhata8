# -*- coding: utf-8 -*-
from build_common import page

# ---------------- ABOUT ----------------
about_body = '''
<nav class="breadcrumb container"><a href="index.html">Home</a> / About</nav>
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">About Legal Khata</span>
    <h1>An accounting &amp; compliance consultancy built for founders in four countries</h1>
    <p>Legal Khata helps individuals, startups and businesses handle accounting, taxation, registration and compliance across India, Australia, Canada and the USA — with a country-specific approach rather than one-size-fits-all advice.</p>
  </div>
</section>

<section class="section">
  <div class="container grid grid-2" style="gap:48px;align-items:center;">
    <div>
      <span class="eyebrow">Our mission</span>
      <h2>Make cross-border compliance understandable</h2>
      <p>Accounting and tax rules are dense, and they change from country to country and year to year. Our mission is to translate those rules into clear next steps, so founders can focus on running their business instead of decoding government portals.</p>
      <span class="eyebrow">Our approach</span>
      <h2>Country-specific, not generic</h2>
      <p>Rather than applying Indian tax logic to an Australian business, or US terminology to a Canadian filing, we maintain separate country teams and resources. Every engagement starts with understanding which jurisdiction's rules actually apply to you.</p>
    </div>
    <img src="https://images.unsplash.com/photo-1551836022-d5d88e9218df?auto=format&fit=crop&w=1000&q=80" alt="Consultancy team reviewing documents together" style="border-radius:16px;box-shadow:var(--shadow-3);">
  </div>
</section>

<section class="section section-alt">
  <div class="container grid grid-3">
    <div class="card"><h3>Values</h3><p>Clarity, accuracy and responsiveness — we explain the "why" behind every filing, not just the "what."</p></div>
    <div class="card"><h3>Client-focused approach</h3><p>We scope work around your actual situation rather than pushing a fixed package.</p></div>
    <div class="card"><h3>Technology-driven workflow</h3><p>Digital document collection and status updates keep engagements organized and easy to track.</p></div>
  </div>
</section>

<section class="section">
  <div class="container" style="max-width:820px;">
    <span class="eyebrow">Why clients choose us</span>
    <h2>What working with Legal Khata looks like</h2>
    <p>We start every engagement with a conversation, not a form. A consultant reviews your situation, explains the relevant requirements in your country, and gives you a clear checklist of documents and next steps. From there, we handle the filing process and keep you updated, and stay available for the recurring compliance that follows — annual returns, tax filings, bookkeeping and more.</p>
    <p>Legal Khata operates as an accounting, tax and business consultancy. Where a specific filing legally requires a licensed professional (such as a Chartered Accountant, CPA or equivalent), we work within that requirement and are transparent about the scope of services we provide directly.</p>
    <div class="disclaimer-box">We don't publish unverified claims about team size, years in operation or client counts. If you'd like specifics for your own due diligence, ask us directly.</div>
  </div>
</section>

<section class="section-tight">
  <div class="container">
    <div class="cta-band">
      <div><h2>Have a question about how we work?</h2><p>Reach out and a consultant will walk you through it.</p></div>
      <div class="cta-band-actions">
        <a href="#" class="btn btn-brass" data-enquiry-open>Get a Consultation</a>
        <a href="contact.html" class="btn btn-outline-light">Contact Us</a>
      </div>
    </div>
  </div>
</section>
'''
with open("about.html","w",encoding="utf-8") as f:
    f.write(page(
        title="About Legal Khata | Accounting &amp; Business Consultancy",
        desc="Learn about Legal Khata's mission, values and country-specific approach to accounting, tax, registration and compliance services.",
        canonical="/about.html", active="about", body=about_body
    ))

# ---------------- CONTACT ----------------
contact_body = '''
<nav class="breadcrumb container"><a href="index.html">Home</a> / Contact</nav>
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Get in touch</span>
    <h1>Talk to a Legal Khata consultant</h1>
    <p>Submit your query below, message us on WhatsApp, or email us directly — whichever is easiest for you.</p>
  </div>
</section>

<section class="section">
  <div class="container grid grid-2" style="gap:48px;align-items:flex-start;">
    <div>
      <form data-enquiry-form>
        <div class="grid grid-2" style="gap:14px;">
          <div class="form-field"><label>Full Name</label><input type="text" name="fullName" placeholder="Your name" required></div>
          <div class="form-field"><label>Mobile Number</label><input type="tel" name="mobile" placeholder="+91 98765 43210" required></div>
        </div>
        <div class="form-field"><label>Email Address</label><input type="email" name="email" placeholder="you@example.com" required></div>
        <div class="grid grid-2" style="gap:14px;">
          <div class="form-field"><label>Country</label>
            <select name="country" id="enquiryCountry">
              <option value="india">India</option><option value="australia">Australia</option>
              <option value="canada">Canada</option><option value="usa">USA</option>
            </select>
          </div>
          <div class="form-field"><label>Service Required</label><select name="service" id="enquiryService"></select></div>
        </div>
        <div class="form-field"><label>Message / Query</label><textarea name="message" placeholder="Tell us briefly what you need help with"></textarea></div>
        <button type="submit" class="btn btn-primary btn-block">Submit Query</button>
        <div class="form-status" role="status"></div>
        <p class="form-note">By submitting, you agree to be contacted about your enquiry.</p>
      </form>
    </div>
    <div>
      <div class="card" style="margin-bottom:20px;">
        <h3>Direct contact</h3>
        <p>Email: <a href="mailto:infolegalkhata@gmail.com" style="color:var(--brass-600);">infolegalkhata@gmail.com</a></p>
        <p>WhatsApp: <a href="https://api.whatsapp.com/send/?phone=917048915155&text&app_absent=0" target="_blank" rel="noopener" style="color:var(--brass-600);">+91 70489 15155</a></p>
      </div>
      <div class="card" style="margin-bottom:20px;">
        <h3>Follow us</h3>
        <div class="social-row" style="margin-top:10px;">
          <a href="https://www.facebook.com/legalkhata" target="_blank" rel="noopener" aria-label="Facebook" style="background:var(--ink-900);color:#fff;"><svg viewBox="0 0 24 24" fill="currentColor" width="14" height="14"><path d="M13.5 22v-8.5H16l.4-3H13.5V8.5c0-.9.2-1.5 1.6-1.5H16.5V4.3c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4V10.5H8v3h2.3V22h3.2z"/></svg></a>
          <a href="https://x.com/KhataLegal?s=09" target="_blank" rel="noopener" aria-label="X" style="background:var(--ink-900);color:#fff;"><svg viewBox="0 0 24 24" fill="currentColor" width="14" height="14"><path d="M3 3h4.6l4 5.6L16.4 3H21l-6.9 8.6L21.5 21h-4.6l-4.4-6.1L6.9 21H2.3l7.2-9L3 3z"/></svg></a>
          <a href="https://www.instagram.com/legalkhata/" target="_blank" rel="noopener" aria-label="Instagram" style="background:var(--ink-900);color:#fff;"><svg viewBox="0 0 24 24" fill="currentColor" width="14" height="14"><path d="M12 2c2.7 0 3.1 0 4.1.1 1.1 0 1.8.2 2.5.5.7.3 1.2.6 1.7 1.1.5.5.9 1 1.1 1.7.3.7.4 1.4.5 2.5 0 1 .1 1.4.1 4.1s0 3.1-.1 4.1c0 1.1-.2 1.8-.5 2.5-.3.7-.6 1.2-1.1 1.7-.5.5-1 .9-1.7 1.1-.7.3-1.4.4-2.5.5-1 0-1.4.1-4.1.1s-3.1 0-4.1-.1c-1.1 0-1.8-.2-2.5-.5-.7-.3-1.2-.6-1.7-1.1-.5-.5-.9-1-1.1-1.7-.3-.7-.4-1.4-.5-2.5C2 15.1 2 14.7 2 12s0-3.1.1-4.1c0-1.1.2-1.8.5-2.5.3-.7.6-1.2 1.1-1.7.5-.5 1-.9 1.7-1.1.7-.3 1.4-.4 2.5-.5C8.9 2 9.3 2 12 2zm0 1.8c-2.6 0-3 0-4 .1-.9 0-1.4.2-1.7.3-.4.2-.7.3-1 .6-.3.3-.5.6-.6 1-.1.3-.3.8-.3 1.7-.1 1-.1 1.4-.1 4s0 3 .1 4c0 .9.2 1.4.3 1.7.2.4.3.7.6 1 .3.3.6.5 1 .6.3.1.8.3 1.7.3 1 .1 1.4.1 4 .1s3 0 4-.1c.9 0 1.4-.2 1.7-.3.4-.2.7-.3 1-.6.3-.3.5-.6.6-1 .1-.3.3-.8.3-1.7.1-1 .1-1.4.1-4s0-3-.1-4c0-.9-.2-1.4-.3-1.7-.2-.4-.3-.7-.6-1-.3-.3-.6-.5-1-.6-.3-.1-.8-.3-1.7-.3-1-.1-1.4-.1-4-.1zm0 3.5a4.7 4.7 0 1 1 0 9.4 4.7 4.7 0 0 1 0-9.4zm0 1.8a2.9 2.9 0 1 0 0 5.8 2.9 2.9 0 0 0 0-5.8zm5-2a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0z"/></svg></a>
          <a href="https://www.youtube.com/channel/UCQqO8y7aUGpNc-1quC77spA" target="_blank" rel="noopener" aria-label="YouTube" style="background:var(--ink-900);color:#fff;"><svg viewBox="0 0 24 24" fill="currentColor" width="14" height="14"><path d="M22 12s0-3.2-.4-4.7c-.2-.9-.9-1.6-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.5c-.9.2-1.6.9-1.8 1.8C2 8.8 2 12 2 12s0 3.2.4 4.7c.2.9.9 1.6 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.5c.9-.2 1.6-.9 1.8-1.8.4-1.5.4-4.7.4-4.7zM10 15.3V8.7L15.8 12 10 15.3z"/></svg></a>
        </div>
      </div>
      <div class="card">
        <h3>Prefer WhatsApp?</h3>
        <p>Message us directly and a consultant will respond during business hours.</p>
        <a href="https://api.whatsapp.com/send/?phone=917048915155&text&app_absent=0" target="_blank" rel="noopener" class="btn btn-whatsapp btn-block">Chat on WhatsApp</a>
      </div>
    </div>
  </div>
</section>
'''
with open("contact.html","w",encoding="utf-8") as f:
    f.write(page(
        title="Contact Legal Khata | Accounting, Tax &amp; Business Consultancy",
        desc="Contact Legal Khata for accounting, tax, registration and compliance support in India, Australia, Canada and the USA. Submit a query or message us on WhatsApp.",
        canonical="/contact.html", active="contact", body=contact_body
    ))

# ---------------- BLOG ----------------
articles = [
  ("India","Tax","Complete guide to GST registration in India","Who needs to register, documents required and the step-by-step process explained simply.","https://images.unsplash.com/photo-1554224155-8d04cb21cd6c?auto=format&fit=crop&w=700&q=80"),
  ("India","Registration","Private Limited Company registration guide","What to prepare before you start, and what happens after incorporation.","https://images.unsplash.com/photo-1450101499163-c8848c66ca85?auto=format&fit=crop&w=700&q=80"),
  ("India","Tax","Income tax return filing guide for individuals","Choosing the right ITR form and avoiding common filing mistakes.","https://images.unsplash.com/photo-1554224154-22dec7ec8818?auto=format&fit=crop&w=700&q=80"),
  ("Australia","Business","Guide to starting a business in Australia","ABN, business names and choosing the right structure for your venture.","https://images.unsplash.com/photo-1521791136064-7986c2920216?auto=format&fit=crop&w=700&q=80"),
  ("Australia","Tax","Understanding GST in Australia","When to register, how BAS works and what small businesses should track.","https://images.unsplash.com/photo-1554224155-6726b3ff858f?auto=format&fit=crop&w=700&q=80"),
  ("Australia","Accounting","Small business accounting basics in Australia","Bookkeeping habits that make tax time far less stressful.","https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&w=700&q=80"),
  ("Canada","Registration","Guide to incorporating a business in Canada","Federal vs provincial incorporation, explained for first-time founders.","https://images.unsplash.com/photo-1517935706615-2717063c2225?auto=format&fit=crop&w=700&q=80"),
  ("Canada","Tax","Understanding GST/HST in Canada","Registration thresholds and how harmonized tax differs by province.","https://images.unsplash.com/photo-1554224155-1696413565d3?auto=format&fit=crop&w=700&q=80"),
  ("Canada","Tax","Canadian small business tax basics","What new business owners should know before their first T2 filing.","https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?auto=format&fit=crop&w=700&q=80"),
  ("USA","Registration","LLC formation guide for new founders","State selection, formation documents and what to expect during setup.","https://images.unsplash.com/photo-1477959858617-67f85cf4f1df?auto=format&fit=crop&w=700&q=80"),
  ("USA","Tax","EIN explained: what it is and when you need one","Why most LLCs and corporations apply for an EIN early on.","https://images.unsplash.com/photo-1554224155-3a58922a22c3?auto=format&fit=crop&w=700&q=80"),
  ("USA","Tax","Sales tax basics for small businesses","Understanding nexus and when you need to start collecting sales tax.","https://images.unsplash.com/photo-1563986768609-322da13575f3?auto=format&fit=crop&w=700&q=80"),
]
cards = ""
for country,cat,title,desc,img in articles:
    cards += f'''<a href="blog.html" class="blog-card"><img src="{img}" alt="{title}"><div class="blog-card-body"><div class="blog-meta">{country} · {cat}</div><h3>{title}</h3><p>{desc}</p></div></a>'''

blog_body = f'''
<nav class="breadcrumb container"><a href="index.html">Home</a> / Blog</nav>
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Knowledge center</span>
    <h1>Accounting, tax &amp; compliance articles by country</h1>
    <p>Practical guides organized by country and topic. Full long-form articles are published progressively — check back for updates, or ask a consultant directly.</p>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="grid grid-3">{cards}</div>
  </div>
</section>
<section class="section section-alt">
  <div class="container" style="max-width:800px;">
    <div class="disclaimer-box">Articles on this site are for general informational purposes only. Tax rates, thresholds and regulatory requirements change and vary by jurisdiction — always confirm current rules with a qualified professional for your specific situation.</div>
  </div>
</section>
'''
with open("blog.html","w",encoding="utf-8") as f:
    f.write(page(
        title="Blog | Legal Khata Knowledge Center",
        desc="Accounting, tax, GST, registration and compliance guides for India, Australia, Canada and the USA.",
        canonical="/blog.html", active="blog", body=blog_body
    ))

# ---------------- PRIVACY / TERMS / DISCLAIMER ----------------
def legal_page(title, h1, body_html, canonical):
    body = f'''
<nav class="breadcrumb container"><a href="index.html">Home</a> / {h1}</nav>
<section class="page-hero"><div class="container"><h1>{h1}</h1></div></section>
<section class="section"><div class="container article-body" style="max-width:820px;">{body_html}</div></section>
'''
    return page(title=title, desc=f"{h1} for the Legal Khata website.", canonical=canonical, active="", body=body)

privacy_html = '''
<p>Legal Khata ("we", "us", "our") respects your privacy. This Privacy Policy explains what information we collect through this website, how we use it, and the choices you have.</p>
<h2>Information we collect</h2>
<ul>
<li>Contact details you submit through enquiry or contact forms (name, email, phone number, country, service interest, message).</li>
<li>Basic usage data collected through analytics tools, where enabled (such as pages visited and general location).</li>
</ul>
<h2>How we use your information</h2>
<ul>
<li>To respond to your enquiry and provide the services you request.</li>
<li>To improve our website and service offerings.</li>
<li>To send relevant updates, where you have not opted out.</li>
</ul>
<h2>Sharing of information</h2>
<p>We do not sell your personal information. We may share information with service providers who help us operate the website or deliver services (such as email delivery), under appropriate confidentiality obligations.</p>
<h2>Data security</h2>
<p>We take reasonable technical and organizational measures to protect submitted information. No method of transmission or storage is completely secure, and we cannot guarantee absolute security.</p>
<h2>Your choices</h2>
<p>You may contact us at infolegalkhata@gmail.com to ask what information we hold about you, request corrections, or request deletion, subject to any legal retention requirements.</p>
<h2>Changes to this policy</h2>
<p>We may update this Privacy Policy from time to time. Continued use of the website after changes indicates acceptance of the updated policy.</p>
<h2>Contact</h2>
<p>Questions about this policy can be sent to infolegalkhata@gmail.com.</p>
'''
with open("privacy.html","w",encoding="utf-8") as f:
    f.write(legal_page("Privacy Policy | Legal Khata", "Privacy Policy", privacy_html, "/privacy.html"))

terms_html = '''
<p>These Terms &amp; Conditions govern your use of the Legal Khata website. By using this website, you agree to these terms.</p>
<h2>Use of this website</h2>
<p>Content on this website is provided for general informational purposes. It does not constitute legal, tax, financial or professional advice, and should not be relied upon as such.</p>
<h2>No client relationship by browsing</h2>
<p>Browsing this website or submitting an enquiry form does not, by itself, create a client or professional engagement relationship. Engagements begin only once terms are separately agreed for a specific service.</p>
<h2>Accuracy of information</h2>
<p>We aim to keep information accurate and current, but laws and regulations change, and we make no warranty that content is complete, error-free or up to date at all times.</p>
<h2>Intellectual property</h2>
<p>The Legal Khata name, logo and website content are the property of Legal Khata unless otherwise indicated, and may not be reproduced without permission.</p>
<h2>Limitation of liability</h2>
<p>To the extent permitted by law, Legal Khata is not liable for losses arising from reliance on general information published on this website. Specific advice for your situation should be obtained directly from a consultant.</p>
<h2>Governing law</h2>
<p>These terms are governed by applicable local law relevant to the service engagement, which will be confirmed as part of any formal service agreement.</p>
<h2>Contact</h2>
<p>Questions about these terms can be sent to infolegalkhata@gmail.com.</p>
'''
with open("terms.html","w",encoding="utf-8") as f:
    f.write(legal_page("Terms &amp; Conditions | Legal Khata", "Terms &amp; Conditions", terms_html, "/terms.html"))

disclaimer_html = '''
<p>The information provided on the Legal Khata website is for general informational purposes only and does not constitute legal, tax, financial or professional advice.</p>
<h2>Jurisdictional variation</h2>
<p>Legal Khata serves clients across India, Australia, Canada and the USA. Requirements, forms, deadlines and fees vary by country, and by state or province within a country. Information presented for one jurisdiction should not be assumed to apply to another.</p>
<h2>Regulations change</h2>
<p>Tax rates, thresholds, registration requirements and government fees change over time. While we aim to keep content current, you should confirm any specific figure or requirement with a qualified professional or the relevant government authority before relying on it.</p>
<h2>No professional credentials implied</h2>
<p>Legal Khata operates as an accounting, tax and business consultancy. We do not represent ourselves as a Chartered Accountant, CPA or other licensed professional firm unless explicitly stated, and we work with appropriately licensed professionals where a specific filing legally requires one.</p>
<h2>No government affiliation</h2>
<p>Legal Khata is an independent private consultancy and is not affiliated with, endorsed by, or acting on behalf of any government department or regulatory authority.</p>
<h2>Seek professional advice</h2>
<p>Your specific circumstances may affect which rules apply to you. We recommend obtaining tailored advice from a qualified professional before making decisions based on information from this website.</p>
'''
with open("disclaimer.html","w",encoding="utf-8") as f:
    f.write(legal_page("Disclaimer | Legal Khata", "Disclaimer", disclaimer_html, "/disclaimer.html"))

print("done")
