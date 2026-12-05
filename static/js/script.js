// Progressive-enhancement JS: mobile nav, scroll progress, scroll-reveal,
// nav scrollspy, typed-role headline, and an animated stat counter.
// No external libraries — everything here is vanilla DOM/IntersectionObserver.

document.addEventListener("DOMContentLoaded", () => {
  initMobileNav();
  initScrollProgress();
  initScrollReveal();
  initScrollSpy();
  initTypedRoles();
  initStatCounters();
});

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

  const setActive = (id) => {
    links.forEach((link) => {
      link.classList.toggle("is-active", link.getAttribute("href") === `#${id}`);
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
