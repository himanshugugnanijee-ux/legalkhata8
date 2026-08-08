/* ============================================================
   LEGAL KHATA — Shared front-end behaviour
   Country persistence, enquiry popup, nav, FAQ, form UX.

   EMAIL DELIVERY (enquiry → infolegalkhata@gmail.com):
   This site is static (GitHub Pages has no backend), so form
   submissions are sent via Web3Forms — a free service made for
   exactly this. Setup (2 minutes, no coding):
     1. Go to https://web3forms.com and enter infolegalkhata@gmail.com
     2. It emails you a free "Access Key" — copy it
     3. Paste that key below, replacing "PASTE_YOUR_ACCESS_KEY_HERE"
     4. Re-upload/redeploy the site
   Every enquiry submitted anywhere on the site (popup, homepage
   form, contact page) will then arrive by email automatically.
   The key is safe to expose in client-side code — Web3Forms is
   designed for that; it is not a password or secret.
   ============================================================ */

var WEB3FORMS_ACCESS_KEY = "108d9e91-83f0-4242-9b0d-020376f9a806";

(function(){
  "use strict";

  var COUNTRIES = {
    india: {
      label: "India", flag: "🇮🇳", code: "IN",
      desc: "GST, Income Tax, Company Registration",
      services: [
        "GST Registration","GST Return Filing","GST Compliance & Notices","GST Cancellation","GST Amendment",
        "Income Tax Return Filing","Income Tax Registration","Tax Planning & Consultancy","Income Tax Notice Assistance",
        "TDS Return Filing","TDS Registration","PAN / TAN Services","Digital Signature Certificate",
        "Private Limited Company Registration","Public Limited Company Registration","LLP Registration",
        "One Person Company Registration","Partnership Firm Registration","Proprietorship Registration",
        "Startup Registration","MSME / Udyam Registration","FSSAI Registration","Import Export Code (IE Code)",
        "Trademark Registration","Copyright Assistance","ROC Annual Compliance","Company Annual Filing","LLP Compliance",
        "Accounting & Bookkeeping","Payroll Services","Financial Statements","Audit Assistance","Business Licensing",
        "Virtual CFO Services","Business Consultancy","Startup Consultancy","GST Notice Assistance","Business Advisory","Financial Planning"
      ]
    },
    australia: {
      label: "Australia", flag: "🇦🇺", code: "AU",
      desc: "ABN, GST, Pty Ltd & BAS compliance",
      services: [
        "Pty Ltd Company Registration","ASIC Business Registration Assistance","Business Name Registration",
        "ABN Registration Assistance","TFN Registration Assistance","GST Registration","BAS Preparation Support",
        "Bookkeeping & Accounting","Payroll Services","Tax Return Preparation Support","Business Tax Services",
        "Financial Statements","Company Annual Compliance","Tax Planning","Small Business Accounting",
        "Startup Accounting","Business Structuring Advice","Business Advisory","Virtual CFO Services",
        "Contractor / Individual Tax Assistance","Australian Business Setup for Overseas Entrepreneurs","Cross-Border Business Setup"
      ]
    },
    canada: {
      label: "Canada", flag: "🇨🇦", code: "CA",
      desc: "Incorporation, GST/HST, corporate tax",
      services: [
        "Federal Incorporation","Provincial Incorporation","Business Name Registration","Business Number Assistance",
        "GST/HST Registration","GST/HST Return Support","Corporate Tax Return Support","Personal Tax Return Support",
        "Bookkeeping & Accounting","Payroll Services","Financial Statements","Tax Planning","Small Business Accounting",
        "Startup Accounting","Corporate Compliance","Annual Filing Assistance","Business Advisory",
        "Virtual CFO Services","Business Structuring Advice","Non-Resident Business Setup","Cross-Border Business Setup"
      ]
    },
    usa: {
      label: "USA", flag: "🇺🇸", code: "US",
      desc: "LLC/Corp formation, EIN, sales tax",
      services: [
        "LLC Formation","Corporation Formation","C-Corporation Formation","S-Corporation Assistance",
        "Business Name / DBA Assistance","EIN Assistance","Registered Agent Assistance","State Business Registration",
        "Federal Tax Assistance","State Tax Assistance","Sales Tax Registration","Sales Tax Compliance Support",
        "Bookkeeping & Accounting","Payroll Services","Financial Statements","Business Tax Preparation Support",
        "Individual Tax Preparation Support","Tax Planning","Small Business Accounting","Startup Accounting",
        "Corporate Compliance","Annual Report Filing Assistance","Business Advisory","Virtual CFO Services",
        "Non-Resident Business Setup","Cross-Border Business Setup"
      ]
    }
  };

  var STORAGE_KEY = "lk_country";

  function getCountry(){
    return localStorage.getItem(STORAGE_KEY) || "india";
  }
  function setCountry(code){
    localStorage.setItem(STORAGE_KEY, code);
    reflectCountry(code);
  }

  function reflectCountry(code){
    var c = COUNTRIES[code] || COUNTRIES.india;
    document.querySelectorAll("[data-country-flag]").forEach(function(el){el.textContent = c.flag;});
    document.querySelectorAll("[data-country-name]").forEach(function(el){el.textContent = c.label;});
    document.querySelectorAll("[data-country-code]").forEach(function(el){el.textContent = c.code;});

    // highlight matching option in dropdown
    document.querySelectorAll(".country-option").forEach(function(opt){
      opt.classList.toggle("active", opt.getAttribute("data-country") === code);
    });

    // toggle country tab panels on homepage
    document.querySelectorAll(".country-tab").forEach(function(tab){
      tab.classList.toggle("active", tab.getAttribute("data-country") === code);
    });
    document.querySelectorAll(".country-panel").forEach(function(panel){
      panel.classList.toggle("active", panel.getAttribute("data-country") === code);
    });

    // populate every "Service Required" dropdown on the page (id="enquiryService"
    // and/or any select[name="service"] — the enquiry popup uses the latter)
    var serviceSelects = document.querySelectorAll('#enquiryService, select[name="service"]');
    serviceSelects.forEach(function(serviceSelect){
      serviceSelect.innerHTML = '<option value="">Select a service</option>';
      c.services.forEach(function(s){
        var opt = document.createElement("option");
        opt.value = s; opt.textContent = s;
        serviceSelect.appendChild(opt);
      });
      var generalOpt = document.createElement("option");
      generalOpt.value = "General Enquiry"; generalOpt.textContent = "General Enquiry / Not Sure";
      serviceSelect.appendChild(generalOpt);
    });

    // keep every "Country" dropdown in sync (id="enquiryCountry" and/or
    // any select[name="country"], which includes the enquiry popup's own)
    var countrySelects = document.querySelectorAll('#enquiryCountry, select[name="country"]');
    countrySelects.forEach(function(sel){ sel.value = code; });
  }

  function initCountrySwitcher(){
    var btn = document.querySelector(".country-select-btn");
    var menu = document.querySelector(".country-menu");
    if(btn && menu){
      btn.addEventListener("click", function(e){
        e.stopPropagation();
        menu.classList.toggle("open");
      });
      document.addEventListener("click", function(e){
        if(!menu.contains(e.target) && e.target !== btn){ menu.classList.remove("open"); }
      });
    }
    document.querySelectorAll(".country-option").forEach(function(opt){
      opt.addEventListener("click", function(){
        var code = opt.getAttribute("data-country");
        setCountry(code);
        if(menu) menu.classList.remove("open");
        var goTo = opt.getAttribute("data-href");
        if(goTo){ window.location.href = goTo; }
      });
    });
    document.querySelectorAll(".country-tab").forEach(function(tab){
      tab.addEventListener("click", function(){ setCountry(tab.getAttribute("data-country")); });
    });
    reflectCountry(getCountry());
  }

  function initMobileNav(){
    var openBtn = document.querySelector(".hamburger");
    var panel = document.querySelector(".mobile-panel");
    var closeBtn = document.querySelector(".mobile-panel-close");
    if(openBtn && panel){
      openBtn.addEventListener("click", function(){ panel.classList.add("open"); document.body.style.overflow="hidden"; });
    }
    if(closeBtn && panel){
      closeBtn.addEventListener("click", function(){ panel.classList.remove("open"); document.body.style.overflow=""; });
    }
  }

  function initEnquiryPanel(){
    var panel = document.querySelector(".enquiry-panel");
    var overlay = document.querySelector(".overlay");
    var toggleBtns = document.querySelectorAll("[data-enquiry-open]");
    var closeBtn = document.querySelector(".enquiry-close");
    function open(){
      if(panel){ panel.classList.add("open"); }
      if(overlay){ overlay.classList.add("open"); }
      document.body.style.overflow="hidden";
    }
    function close(){
      if(panel){ panel.classList.remove("open"); }
      if(overlay){ overlay.classList.remove("open"); }
      document.body.style.overflow="";
    }
    toggleBtns.forEach(function(b){ b.addEventListener("click", function(e){ e.preventDefault(); open(); }); });
    if(closeBtn){ closeBtn.addEventListener("click", close); }
    if(overlay){ overlay.addEventListener("click", close); }

    // auto-open once per session on homepage
    if(document.body.hasAttribute("data-auto-enquiry")){
      if(!sessionStorage.getItem("lk_enquiry_shown")){
        setTimeout(function(){
          open();
          sessionStorage.setItem("lk_enquiry_shown","1");
        }, 2200);
      }
    }
  }

  function validEmail(v){ return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v); }
  function validPhone(v){ return /^[0-9+\-\s()]{7,16}$/.test(v); }

  function initForms(){
    document.querySelectorAll("form[data-enquiry-form]").forEach(function(form){
      var submitted = false;
      form.addEventListener("submit", function(e){
        e.preventDefault();
        var status = form.querySelector(".form-status");
        var name = form.querySelector('[name="fullName"]');
        var phone = form.querySelector('[name="mobile"]');
        var email = form.querySelector('[name="email"]');
        var service = form.querySelector('[name="service"]');
        var errors = [];

        if(!name.value.trim()) errors.push("Full name is required.");
        if(!phone.value.trim() || !validPhone(phone.value.trim())) errors.push("Enter a valid mobile number.");
        if(!email.value.trim() || !validEmail(email.value.trim())) errors.push("Enter a valid email address.");
        if(service && !service.value) errors.push("Please select a service.");

        if(errors.length){
          status.className = "form-status error";
          status.textContent = errors.join(" ");
          return;
        }
        if(submitted){
          status.className = "form-status error";
          status.textContent = "Your enquiry has already been submitted. Our team will reach out shortly.";
          return;
        }

        var btn = form.querySelector('button[type="submit"]');
        var originalLabel = btn ? btn.textContent : "";
        if(btn){ btn.disabled = true; btn.textContent = "Submitting…"; }

        if(!WEB3FORMS_ACCESS_KEY || WEB3FORMS_ACCESS_KEY === "PASTE_YOUR_ACCESS_KEY_HERE"){
          // Not configured yet — tell the site owner instead of silently failing.
          status.className = "form-status error";
          status.textContent = "Email delivery isn't set up yet. Add a Web3Forms access key in assets/js/main.js (see the comment at the top of the file), or contact us directly via WhatsApp/email below.";
          if(btn){ btn.disabled = false; btn.textContent = originalLabel; }
          return;
        }

        var payload = new FormData(form);
        payload.append("access_key", WEB3FORMS_ACCESS_KEY);
        payload.append("subject", "New enquiry from legalkhata.com — " + (service ? service.value : "General"));
        payload.append("from_name", name.value.trim() + " (Legal Khata website)");
        payload.append("botcheck", ""); // honeypot — left blank by real visitors

        fetch("https://api.web3forms.com/submit", {
          method: "POST",
          headers: { "Accept": "application/json" },
          body: payload
        })
        .then(function(res){ return res.json(); })
        .then(function(data){
          if(data.success){
            submitted = true;
            status.className = "form-status success";
            status.textContent = "Thank you. Your query has been submitted successfully. Our team will contact you shortly.";
            form.reset();
            reflectCountry(getCountry());
          } else {
            status.className = "form-status error";
            status.textContent = "Something went wrong sending your enquiry. Please try again, or message us on WhatsApp / email directly.";
          }
        })
        .catch(function(){
          status.className = "form-status error";
          status.textContent = "Couldn't reach the email service — check your connection, or message us on WhatsApp / email directly.";
        })
        .finally(function(){
          if(btn){ btn.disabled = false; btn.textContent = originalLabel; }
        });
      });
    });
  }

  function initFaq(){
    document.querySelectorAll(".faq-item").forEach(function(item){
      var q = item.querySelector(".faq-q");
      if(!q) return;
      q.addEventListener("click", function(){
        var wasOpen = item.classList.contains("open");
        item.parentElement.querySelectorAll(".faq-item").forEach(function(i){ i.classList.remove("open"); });
        if(!wasOpen){ item.classList.add("open"); }
      });
    });
  }

  function initStickyHeaderShadow(){
    var header = document.querySelector(".site-header");
    if(!header) return;
    window.addEventListener("scroll", function(){
      header.style.boxShadow = window.scrollY > 8 ? "0 4px 16px rgba(15,36,56,.08)" : "none";
    });
  }

  document.addEventListener("DOMContentLoaded", function(){
    initCountrySwitcher();
    initMobileNav();
    initEnquiryPanel();
    initForms();
    initFaq();
    initStickyHeaderShadow();
  });
})();
