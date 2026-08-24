(function () {
  "use strict";

  var CONFIG = {
    phone: "+15036223330",
    phoneDisplay: "(503) 622-3330",
    storageKey: "pages-mt-hood-auto-leads"
  };

  var yearEls = document.querySelectorAll("[data-year]");
  var thisYear = String(new Date().getFullYear());
  yearEls.forEach(function (el) {
    el.textContent = thisYear;
  });

  var header = document.querySelector(".site-header");
  if (header) {
    var syncHeader = function () {
      header.classList.toggle("is-scrolled", window.scrollY > 8);
    };
    syncHeader();
    window.addEventListener("scroll", syncHeader, { passive: true });
  }

  var toggle = document.querySelector(".nav-toggle");
  var nav = document.querySelector("#site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.classList.toggle("nav-open", open);
    });
    nav.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        nav.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
        document.body.classList.remove("nav-open");
      });
    });
  }

  function setError(field, message) {
    var wrap = field.closest(".field");
    if (!wrap) return;
    var err = wrap.querySelector(".field-error");
    field.setAttribute("aria-invalid", message ? "true" : "false");
    if (err) err.textContent = message || "";
  }

  function validEmail(value) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
  }

  function validPhone(value) {
    var digits = value.replace(/\D/g, "");
    if (digits.length === 11 && digits.charAt(0) === "1") digits = digits.slice(1);
    return digits.length === 10;
  }

  function formPayload(form) {
    var data = {};
    new FormData(form).forEach(function (value, key) {
      data[key] = String(value).trim();
    });
    return data;
  }

  function summaryText(data) {
    return [
      "Page's Mt. Hood Auto and Tire — demo request (not sent to the shop)",
      "Name: " + (data.name || ""),
      "Phone: " + (data.phone || ""),
      "Email: " + (data.email || ""),
      "Service: " + (data.service || ""),
      "Vehicle: " + (data.vehicle || ""),
      "Message: " + (data.message || "")
    ].join("\n");
  }

  function showSuccess(form, data) {
    var box = form.parentElement.querySelector(".form-success");
    if (box) {
      box.hidden = false;
      var name = data.name || "there";
      var first = name.split(" ")[0];
      var thanks = box.querySelector("[data-thanks-name]");
      if (thanks) thanks.textContent = first;
      var recap = box.querySelector("[data-recap]");
      if (recap) recap.textContent = summaryText(data);
    }
    form.hidden = true;
    form.reset();
    if (box) {
      box.scrollIntoView({ behavior: "smooth", block: "center" });
    }
  }

  document.querySelectorAll("form.lead-form").forEach(function (form) {
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var fields = form.querySelectorAll("input[required], select[required], textarea[required]");
      var ok = true;
      fields.forEach(function (field) {
        var value = field.value.trim();
        if (!value) {
          setError(field, "This field is required.");
          ok = false;
          return;
        }
        if (field.type === "email" && !validEmail(value)) {
          setError(field, "Enter a valid email.");
          ok = false;
          return;
        }
        if (field.type === "tel" && !validPhone(value)) {
          setError(field, "Enter a 10-digit phone number.");
          ok = false;
          return;
        }
        setError(field, "");
      });
      if (!ok) {
        var firstBad = form.querySelector("[aria-invalid='true']");
        if (firstBad) firstBad.focus();
        return;
      }

      var data = formPayload(form);
      data.sourcePage = window.location.pathname;
      data.submittedAt = new Date().toISOString();

      try {
        var existing = JSON.parse(localStorage.getItem(CONFIG.storageKey) || "[]");
        existing.push(data);
        localStorage.setItem(CONFIG.storageKey, JSON.stringify(existing));
      } catch (err) {
        /* storage may be blocked */
      }

      showSuccess(form, data);
    });

    form.querySelectorAll("input, select, textarea").forEach(function (field) {
      field.addEventListener("input", function () {
        setError(field, "");
      });
    });
  });
})();
