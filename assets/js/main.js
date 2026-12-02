/* Levion Resources: site behaviour (no dependencies) */

/* Form settings. Set formEndpoint to a form service URL (Formspree, a GoHighLevel
   webhook, etc.) to send submissions directly. Leave it empty to open the
   visitor's email app with the requirements filled in. */
window.LEVION_CONFIG = Object.assign({
  formEndpoint: "",
  email: "hello@levionresources.com"
}, window.LEVION_CONFIG || {});

(() => {
  const d = document;
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Header border once the page scrolls */
  const header = d.querySelector("[data-header]");
  if (header) {
    const onScroll = () => header.classList.toggle("is-scrolled", window.scrollY > 8);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* Services mega menu */
  const trigger = d.querySelector(".nav__trigger");
  const mega = d.querySelector("[data-mega]");
  if (trigger && mega) {
    const item = trigger.closest(".nav__mega");
    let closeTimer = 0;
    let openedByHover = false;
    const open = () => {
      clearTimeout(closeTimer);
      mega.classList.add("is-open");
      trigger.setAttribute("aria-expanded", "true");
    };
    const close = () => {
      mega.classList.remove("is-open");
      trigger.setAttribute("aria-expanded", "false");
      openedByHover = false;
    };
    trigger.addEventListener("click", () => {
      if (openedByHover) { openedByHover = false; return open(); }
      trigger.getAttribute("aria-expanded") === "true" ? close() : open();
    });
    if (window.matchMedia("(hover: hover)").matches) {
      item.addEventListener("mouseenter", () => {
        if (!mega.classList.contains("is-open")) openedByHover = true;
        open();
      });
      item.addEventListener("mouseleave", () => { closeTimer = setTimeout(close, 180); });
    }
    item.addEventListener("focusout", (e) => { if (!item.contains(e.relatedTarget)) close(); });
    d.addEventListener("click", (e) => { if (!item.contains(e.target)) close(); });
    d.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && mega.classList.contains("is-open")) { close(); trigger.focus(); }
    });
  }

  /* Mobile menu */
  const toggle = d.querySelector("[data-menu-toggle]");
  const menu = d.querySelector("[data-mobile-menu]");
  if (toggle && menu) {
    const label = toggle.querySelector(".sr-only");
    const set = (isOpen) => {
      toggle.setAttribute("aria-expanded", String(isOpen));
      menu.classList.toggle("is-open", isOpen);
      d.body.classList.toggle("menu-open", isOpen);
      if (label) label.textContent = isOpen ? "Close menu" : "Open menu";
    };
    toggle.addEventListener("click", () => set(toggle.getAttribute("aria-expanded") !== "true"));
    d.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && menu.classList.contains("is-open")) { set(false); toggle.focus(); }
    });
    window.matchMedia("(min-width: 1140px)").addEventListener("change", (e) => { if (e.matches) set(false); });
    menu.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => set(false)));
  }

  /* Reveal blocks as they enter the viewport */
  const revealEls = d.querySelectorAll("[data-reveal]");
  if (!reduceMotion && "IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) { entry.target.classList.add("is-in"); io.unobserve(entry.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.06 });
    revealEls.forEach((el) => io.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add("is-in"));
  }

  /* Division pages: highlight the current section in "On this page" */
  const toc = d.querySelector("[data-toc]");
  if (toc && "IntersectionObserver" in window) {
    const links = Array.from(toc.querySelectorAll("a"));
    const byId = new Map(links.map((a) => [a.getAttribute("href").slice(1), a]));
    const spy = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        links.forEach((l) => l.classList.remove("is-active"));
        const link = byId.get(entry.target.id);
        if (link) link.classList.add("is-active");
      });
    }, { rootMargin: "-25% 0px -65% 0px" });
    byId.forEach((_, id) => { const t = d.getElementById(id); if (t) spy.observe(t); });
  }

  /* Photo slots: drop any image that hasn't been added yet so the branded placeholder shows */
  d.querySelectorAll(".media img").forEach((img) => {
    const drop = () => img.remove();
    if (img.complete && img.naturalWidth === 0) drop();
    else img.addEventListener("error", drop, { once: true });
  });

  /* Current year */
  d.querySelectorAll("[data-year]").forEach((el) => { el.textContent = new Date().getFullYear(); });

  /* Contact form */
  const form = d.querySelector("[data-contact-form]");
  if (form) {
    const cfg = window.LEVION_CONFIG;
    const status = form.querySelector("[data-form-status]");
    d.querySelectorAll("[data-email]").forEach((a) => { a.textContent = cfg.email; a.href = "mailto:" + cfg.email; });

    // Prefill from links such as contact.html?division=finance-accounting or ?model=teams
    const params = new URLSearchParams(window.location.search);
    const division = params.get("division");
    if (division && form.elements.division) {
      const opt = Array.from(form.elements.division.options).find((o) => o.value === division);
      if (opt) form.elements.division.value = division;
    }
    const model = params.get("model");
    if (model) {
      const radio = Array.from(form.querySelectorAll('input[name="model"]')).find((r) => r.value === model);
      if (radio) radio.checked = true;
    }

    const emailOk = (v) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);
    const setStatus = (text, kind) => { status.textContent = text; status.className = "form__status" + (kind ? " is-" + kind : ""); };

    const validateField = (input) => {
      const field = input.closest(".field");
      const value = input.value.trim();
      let message = "";
      if (input.required && !value) message = "Enter your " + (field.querySelector("label").textContent.trim().toLowerCase()) + ".";
      else if (input.type === "email" && value && !emailOk(value)) message = "Enter an email address like name@company.com.";
      let err = field.querySelector(".field__error");
      if (message) {
        if (!err) { err = d.createElement("p"); err.className = "field__error"; err.id = input.id + "-error"; field.appendChild(err); }
        err.textContent = message;
        field.classList.add("is-invalid");
        input.setAttribute("aria-invalid", "true");
        input.setAttribute("aria-describedby", err.id);
        return false;
      }
      if (err) err.remove();
      field.classList.remove("is-invalid");
      input.removeAttribute("aria-invalid");
      input.removeAttribute("aria-describedby");
      return true;
    };

    form.querySelectorAll("[required]").forEach((input) => {
      input.addEventListener("blur", () => { if (input.value.trim()) validateField(input); });
      input.addEventListener("input", () => { if (input.getAttribute("aria-invalid")) validateField(input); });
    });

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const required = Array.from(form.querySelectorAll("[required]"));
      const results = required.map(validateField);
      if (results.includes(false)) {
        setStatus("Some details are missing. Check the highlighted fields.", "error");
        const first = form.querySelector('[aria-invalid="true"]');
        if (first) first.focus();
        return;
      }

      const data = new FormData(form);
      const button = form.querySelector('[type="submit"]');

      if (cfg.formEndpoint) {
        button.disabled = true;
        setStatus("Sending your requirements…");
        try {
          const res = await fetch(cfg.formEndpoint, { method: "POST", body: data, headers: { Accept: "application/json" } });
          if (!res.ok) throw new Error(String(res.status));
          form.reset();
          setStatus("Requirements sent. We'll reply by email.", "success");
        } catch (err) {
          setStatus("Your requirements weren't sent. Email us at " + cfg.email + " instead.", "error");
        } finally {
          button.disabled = false;
        }
        return;
      }

      // No endpoint configured: hand the message to the visitor's email app.
      const divSelect = form.elements.division;
      const divLabel = divSelect && divSelect.value ? divSelect.options[divSelect.selectedIndex].text : "Not specified";
      const modelInput = form.querySelector('input[name="model"]:checked');
      const modelLabel = modelInput ? modelInput.closest(".choice").querySelector(".choice__name").textContent : "Not specified";
      const body = [
        "Name: " + data.get("name"),
        "Email: " + data.get("email"),
        "Company: " + data.get("company"),
        "Phone: " + (data.get("phone") || "-"),
        "Country: " + (data.get("country") || "-"),
        "Service area: " + divLabel,
        "Engagement: " + modelLabel,
        "",
        "Requirements:",
        data.get("message")
      ].join("\n");
      const subject = "Requirements from " + data.get("company");
      window.location.href = "mailto:" + cfg.email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
      setStatus("Your email app should open with your requirements filled in. Send the email from there.", "success");
    });
  }
})();
