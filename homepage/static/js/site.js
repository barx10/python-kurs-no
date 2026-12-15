(function () {
  "use strict";

  // Mobilmeny
  const menuToggle = document.querySelector("[data-menu-toggle]");
  const mobileNav = document.getElementById("mobil-meny");

  if (menuToggle && mobileNav) {
    const closeMenu = () => {
      menuToggle.setAttribute("aria-expanded", "false");
      mobileNav.hidden = true;
    };

    menuToggle.addEventListener("click", () => {
      const expanded = menuToggle.getAttribute("aria-expanded") === "true";
      menuToggle.setAttribute("aria-expanded", String(!expanded));
      mobileNav.hidden = expanded;
    });

    mobileNav.addEventListener("click", (event) => {
      if (event.target.closest("a, button")) {
        closeMenu();
      }
    });

    window.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && !mobileNav.hidden) {
        closeMenu();
        menuToggle.focus();
      }
    });
  }

  // Tilgjengelig «Om»-modal på forsiden (fokusfelle, Esc, ARIA)
  const modalBackdrop = document.getElementById("om-modal");
  const pageShell = document.getElementById("sideinnhold");

  if (modalBackdrop) {
    const dialog = modalBackdrop.querySelector('[role="dialog"]');
    const closeButtons = modalBackdrop.querySelectorAll("[data-modal-close]");
    const triggers = document.querySelectorAll("[data-about-trigger]");
    let lastFocused = null;

    const getFocusable = () => {
      return Array.from(
        dialog.querySelectorAll(
          'a[href], button:not([disabled]), textarea, input, select, [tabindex]:not([tabindex="-1"])'
        )
      ).filter((el) => el.offsetParent !== null);
    };

    const openModal = (trigger) => {
      lastFocused = trigger || document.activeElement;
      modalBackdrop.hidden = false;
      requestAnimationFrame(() => {
        modalBackdrop.classList.add("is-open");
      });
      document.body.style.overflow = "hidden";
      if (pageShell) {
        pageShell.setAttribute("aria-hidden", "true");
        if ("inert" in pageShell) {
          pageShell.inert = true;
        }
      }
      const focusable = getFocusable();
      if (focusable.length > 0) {
        focusable[0].focus();
      } else {
        dialog.focus();
      }
    };

    const closeModal = () => {
      modalBackdrop.classList.remove("is-open");
      modalBackdrop.hidden = true;
      document.body.style.overflow = "";
      if (pageShell) {
        pageShell.removeAttribute("aria-hidden");
        if ("inert" in pageShell) {
          pageShell.inert = false;
        }
      }
      if (lastFocused && typeof lastFocused.focus === "function") {
        lastFocused.focus();
      }
    };

    triggers.forEach((trigger) => {
      trigger.addEventListener("click", (event) => {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) {
          return;
        }
        event.preventDefault();
        openModal(trigger);
      });
    });

    closeButtons.forEach((btn) => {
      btn.addEventListener("click", closeModal);
    });

    modalBackdrop.addEventListener("click", (event) => {
      if (event.target === modalBackdrop) {
        closeModal();
      }
    });

    modalBackdrop.addEventListener("keydown", (event) => {
      if (event.key === "Escape") {
        event.preventDefault();
        closeModal();
        return;
      }

      if (event.key !== "Tab") {
        return;
      }

      const focusable = getFocusable();
      if (focusable.length === 0) {
        event.preventDefault();
        return;
      }

      const first = focusable[0];
      const last = focusable[focusable.length - 1];

      if (event.shiftKey) {
        if (document.activeElement === first || !dialog.contains(document.activeElement)) {
          event.preventDefault();
          last.focus();
        }
      } else if (document.activeElement === last || !dialog.contains(document.activeElement)) {
        event.preventDefault();
        first.focus();
      }
    });
  }

  // Enkel lokal kodeforhåndsvisning i hero
  const previewBtn = document.querySelector("[data-preview-run]");
  const previewOutput = document.getElementById("preview-output-lines");
  const previewStatus = document.getElementById("preview-status");

  if (previewBtn && previewOutput && previewStatus) {
    let hasRun = false;
    previewBtn.addEventListener("click", () => {
      if (!hasRun) {
        previewOutput.textContent = "Hei, Nora!\nHei, Emil!\nHei, Sara!";
        previewStatus.hidden = false;
        previewBtn.textContent = "Nullstill";
        hasRun = true;
      } else {
        previewOutput.textContent = "Klikk «Kjør eksempel» for å se utskriften.";
        previewStatus.hidden = true;
        previewBtn.textContent = "Kjør eksempel";
        hasRun = false;
      }
    });
  }

  // Bunnlinjen med «© 2026 Lærerliv» er alltid synlig, men skjules når den vanlige bunnteksten vises
  const legalBar = document.querySelector(".legal-bar");
  const siteFooter = document.querySelector(".site-footer");
  if (legalBar && siteFooter && "IntersectionObserver" in window) {
    new IntersectionObserver((entries) => {
      legalBar.classList.toggle("is-hidden", entries[0].isIntersecting);
    }).observe(siteFooter);
  }
})();
