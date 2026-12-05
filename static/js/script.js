// Minimal progressive-enhancement JS: mobile nav toggle only.
document.addEventListener("DOMContentLoaded", () => {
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
});
