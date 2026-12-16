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

  // Nivåvalg i innholdsdelen. Uten skript vises begge kapittellistene.
  const levelSwitch = document.querySelector(".level-switch");
  const levelLists = document.querySelectorAll("[data-level-list]");
  if (levelSwitch && levelLists.length) {
    const key = "pythonkurs-niva";
    let stored = null;
    try {
      stored = localStorage.getItem(key);
    } catch (e) {
      /* ingen lagring */
    }

    const show = (level) => {
      levelLists.forEach((list) => {
        list.hidden = list.dataset.levelList !== level;
      });
      document.querySelectorAll("[data-level-heading]").forEach((heading) => {
        heading.hidden = heading.dataset.levelHeading !== level;
      });
      levelSwitch.querySelectorAll("[data-level-select]").forEach((button) => {
        button.setAttribute("aria-pressed", String(button.dataset.levelSelect === level));
      });
      document.querySelectorAll("[data-level-card]").forEach((card) => {
        card.classList.toggle("is-selected", card.dataset.levelCard === level);
      });
    };

    if (stored) {
      const meta = document.querySelector(`[data-level-card="${stored}"] [data-level-meta]`);
      if (meta) meta.textContent = `Sist valgt. ${meta.textContent}`;
    }

    levelSwitch.hidden = false;
    show(stored === "viderekommende" ? "viderekommende" : "nybegynner");

    document.querySelectorAll("[data-level-select]").forEach((button) => {
      button.addEventListener("click", () => {
        const level = button.dataset.levelSelect;
        show(level);
        try {
          localStorage.setItem(key, level);
        } catch (e) {
          /* ingen lagring */
        }
        if (!levelSwitch.contains(button)) {
          levelSwitch.scrollIntoView({ behavior: "smooth", block: "start" });
        }
      });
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
