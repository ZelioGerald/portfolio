// Progressive-enhancement JS: mobile nav, scroll progress, scroll-reveal,
// nav scrollspy, typed-role headline, an animated stat counter, and a
// photo gallery lightbox. No external libraries — everything here is
// vanilla DOM/IntersectionObserver.

document.addEventListener("DOMContentLoaded", () => {
  initMobileNav();
  initScrollProgress();
  initScrollReveal();
  initScrollSpy();
  initTypedRoles();
  initStatCounters();
  initLightbox();
  initCardSpotlight();
  initCardTilt();
  initBackToTop();
  initCopyEmail();
  initProjectFilter();
});

const prefersReducedMotion = () =>
  window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const hasFinePointer = () =>
  window.matchMedia("(hover: hover) and (pointer: fine)").matches;

function initMobileNav() {
  const toggle = document.getElementById("navToggle");
  const mobileLinks = document.getElementById("navLinksMobile");
  if (!toggle || !mobileLinks) return;

  toggle.addEventListener("click", () => {
    const isOpen = mobileLinks.classList.toggle("is-open");
    toggle.setAttribute("aria-expanded", String(isOpen));
  });

  mobileLinks.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      mobileLinks.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
    });
  });
}

function initScrollProgress() {
  const bar = document.getElementById("scrollProgress");
  if (!bar) return;

  const update = () => {
    const scrollTop = window.scrollY;
    const docHeight = document.documentElement.scrollHeight - window.innerHeight;
    const pct = docHeight > 0 ? (scrollTop / docHeight) * 100 : 0;
    bar.style.width = pct + "%";
  };

  update();
  window.addEventListener("scroll", update, { passive: true });
  window.addEventListener("resize", update);
}

function initScrollReveal() {
  const targets = document.querySelectorAll("[data-reveal]");
  if (!targets.length) return;

  if (!("IntersectionObserver" in window)) {
    targets.forEach((el) => el.classList.add("is-visible"));
    return;
  }

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.15, rootMargin: "0px 0px -40px 0px" }
  );

  targets.forEach((el) => observer.observe(el));
}

function initScrollSpy() {
  const links = document.querySelectorAll("[data-nav-link]");
  if (!links.length) return;

  const sections = Array.from(links)
    .map((link) => document.querySelector(link.getAttribute("href")))
    .filter(Boolean);

  if (!("IntersectionObserver" in window) || !sections.length) return;

  const indicator = document.getElementById("navIndicator");
  const linksContainer = links[0].closest(".nav__links");

  const moveIndicator = (link) => {
    if (!indicator || !linksContainer || !link) return;
    const containerRect = linksContainer.getBoundingClientRect();
    const linkRect = link.getBoundingClientRect();
    indicator.style.setProperty("--nav-x", `${linkRect.left - containerRect.left}px`);
    indicator.style.setProperty("--nav-w", `${linkRect.width}px`);
    indicator.classList.add("is-visible");
  };

  const setActive = (id) => {
    links.forEach((link) => {
      const isActive = link.getAttribute("href") === `#${id}`;
      link.classList.toggle("is-active", isActive);
      if (isActive) moveIndicator(link);
    });
  };

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) setActive(entry.target.id);
      });
    },
    { threshold: 0.4, rootMargin: "-80px 0px -40% 0px" }
  );

  sections.forEach((section) => observer.observe(section));

  window.addEventListener("resize", () => {
    const active = document.querySelector("[data-nav-link].is-active");
    if (active) moveIndicator(active);
  });
}

function initTypedRoles() {
  const el = document.getElementById("typedRole");
  if (!el) return;

  let roles;
  try {
    roles = JSON.parse(el.getAttribute("data-roles") || "[]");
  } catch (e) {
    roles = [];
  }
  if (roles.length < 2) return;

  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

  let roleIndex = 0;
  let charIndex = roles[0].length;
  let deleting = false;

  const tick = () => {
    const current = roles[roleIndex];

    if (!deleting) {
      charIndex++;
      if (charIndex > current.length) {
        deleting = true;
        setTimeout(tick, 1400);
        return;
      }
    } else {
      charIndex--;
      if (charIndex < 0) {
        deleting = false;
        roleIndex = (roleIndex + 1) % roles.length;
        charIndex = 0;
      }
    }

    el.textContent = roles[roleIndex].slice(0, charIndex);
    setTimeout(tick, deleting ? 40 : 70);
  };

  setTimeout(tick, 1400);
}

function initStatCounters() {
  const counters = document.querySelectorAll("[data-count-to]");
  if (!counters.length) return;

  const animate = (el) => {
    const target = parseFloat(el.getAttribute("data-count-to"));
    const suffix = el.getAttribute("data-suffix") || "";
    const duration = 1400;
    const start = performance.now();

    const step = (now) => {
      const progress = Math.min((now - start) / duration, 1);
      const eased = 1 - Math.pow(1 - progress, 3);
      const value = (target * eased).toFixed(2);
      el.textContent = value + suffix;
      if (progress < 1) requestAnimationFrame(step);
      else el.textContent = target + suffix;
    };

    requestAnimationFrame(step);
  };

  if (!("IntersectionObserver" in window)) {
    counters.forEach(animate);
    return;
  }

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          animate(entry.target);
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.6 }
  );

  counters.forEach((el) => observer.observe(el));
}

function initLightbox() {
  const items = Array.from(document.querySelectorAll("[data-lightbox]"));
  if (!items.length) return;

  const lightbox = document.getElementById("lightbox");
  const imgEl = document.getElementById("lightboxImg");
  const captionEl = document.getElementById("lightboxCaption");
  const closeBtn = document.getElementById("lightboxClose");
  const prevBtn = document.getElementById("lightboxPrev");
  const nextBtn = document.getElementById("lightboxNext");
  if (!lightbox || !imgEl) return;

  let currentIndex = 0;

  const show = (index) => {
    currentIndex = (index + items.length) % items.length;
    const item = items[currentIndex];
    const img = item.querySelector("img");
    // Quick crossfade: fade out, swap src, fade back in.
    imgEl.style.opacity = "0";
    setTimeout(() => {
      imgEl.src = img.src;
      imgEl.alt = img.alt;
      captionEl.textContent = item.getAttribute("data-caption") || "";
      imgEl.style.opacity = "1";
    }, 120);
  };

  const open = (index) => {
    show(index);
    lightbox.classList.add("is-open");
    lightbox.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
  };

  const close = () => {
    lightbox.classList.remove("is-open");
    lightbox.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
  };

  items.forEach((item, index) => {
    item.addEventListener("click", () => open(index));
  });

  closeBtn.addEventListener("click", close);
  prevBtn.addEventListener("click", () => show(currentIndex - 1));
  nextBtn.addEventListener("click", () => show(currentIndex + 1));

  lightbox.addEventListener("click", (e) => {
    if (e.target === lightbox) close();
  });

  document.addEventListener("keydown", (e) => {
    if (!lightbox.classList.contains("is-open")) return;
    if (e.key === "Escape") close();
    if (e.key === "ArrowLeft") show(currentIndex - 1);
    if (e.key === "ArrowRight") show(currentIndex + 1);
  });
}

/* Cursor-tracked radial spotlight on skill/project/flagship/stat cards.
   Desktop-with-mouse only — skipped on touch devices where there's no
   persistent cursor to track. */
function initCardSpotlight() {
  if (!hasFinePointer()) return;

  const cards = document.querySelectorAll(".skill-card, .project-card, .flagship__card, .stat");
  cards.forEach((card) => {
    card.addEventListener("mousemove", (e) => {
      const rect = card.getBoundingClientRect();
      card.style.setProperty("--mx", `${e.clientX - rect.left}px`);
      card.style.setProperty("--my", `${e.clientY - rect.top}px`);
    });
    card.addEventListener("mouseenter", () => card.classList.add("has-spotlight-active"));
    card.addEventListener("mouseleave", () => card.classList.remove("has-spotlight-active"));
  });
}

/* Subtle 3D tilt on project cards, following the cursor. Gated behind a
   fine pointer + no reduced-motion preference since it's a pure motion
   embellishment. */
function initCardTilt() {
  if (!hasFinePointer() || prefersReducedMotion()) return;

  const MAX_TILT = 5; // degrees
  const cards = document.querySelectorAll(".project-card");

  cards.forEach((card) => {
    card.addEventListener("mousemove", (e) => {
      const rect = card.getBoundingClientRect();
      const px = (e.clientX - rect.left) / rect.width; // 0..1
      const py = (e.clientY - rect.top) / rect.height; // 0..1
      const rotateY = (px - 0.5) * (MAX_TILT * 2);
      const rotateX = (0.5 - py) * (MAX_TILT * 2);
      card.style.setProperty("--tilt-x", `${rotateX}deg`);
      card.style.setProperty("--tilt-y", `${rotateY}deg`);
      card.classList.add("is-tilting");
    });
    card.addEventListener("mouseleave", () => {
      card.style.setProperty("--tilt-x", "0deg");
      card.style.setProperty("--tilt-y", "0deg");
      card.classList.remove("is-tilting");
    });
  });
}

/* Floating "back to top" button, shown once the user has scrolled past
   the hero. */
function initBackToTop() {
  const btn = document.getElementById("backToTop");
  if (!btn) return;

  const update = () => {
    btn.classList.toggle("is-visible", window.scrollY > 600);
  };

  update();
  window.addEventListener("scroll", update, { passive: true });

  btn.addEventListener("click", () => {
    window.scrollTo({ top: 0, behavior: prefersReducedMotion() ? "auto" : "smooth" });
  });
}

/* Small toast notification, reused by copy-to-clipboard (and anything
   else that wants a transient confirmation message). */
function showToast(message) {
  const toast = document.getElementById("toast");
  if (!toast) return;

  toast.textContent = message;
  toast.classList.add("is-visible");
  clearTimeout(showToast._timer);
  showToast._timer = setTimeout(() => toast.classList.remove("is-visible"), 2200);
}

function initCopyEmail() {
  const btn = document.getElementById("copyEmailBtn");
  if (!btn) return;

  btn.addEventListener("click", async () => {
    const email = btn.getAttribute("data-email");
    if (!email) return;

    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(email);
      } else {
        // Fallback for non-secure contexts / older browsers.
        const textarea = document.createElement("textarea");
        textarea.value = email;
        textarea.style.position = "fixed";
        textarea.style.opacity = "0";
        document.body.appendChild(textarea);
        textarea.select();
        document.execCommand("copy");
        textarea.remove();
      }
      showToast("Email address copied to clipboard");
    } catch (err) {
      showToast("Couldn't copy — email is " + email);
    }
  });
}

/* Secondary-projects filter bar: toggles cards by data-filter-group and
   re-plays a short entrance animation for the cards that become visible. */
function initProjectFilter() {
  const chips = document.querySelectorAll(".filter-chip");
  const grid = document.getElementById("projectGrid");
  if (!chips.length || !grid) return;

  const cards = Array.from(grid.querySelectorAll(".project-card"));

  chips.forEach((chip) => {
    chip.addEventListener("click", () => {
      const filter = chip.getAttribute("data-filter");

      chips.forEach((c) => {
        c.classList.toggle("is-active", c === chip);
        c.setAttribute("aria-selected", String(c === chip));
      });

      cards.forEach((card) => {
        const matches = filter === "all" || card.getAttribute("data-filter-group") === filter;
        card.classList.toggle("is-filtered-out", !matches);
        if (matches) {
          card.classList.remove("is-entering");
          // Force reflow so the animation re-triggers on repeated filtering.
          void card.offsetWidth;
          card.classList.add("is-entering");
        }
      });
    });
  });
}
