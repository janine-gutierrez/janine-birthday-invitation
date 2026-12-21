(function () {
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  const heroBg = document.getElementById('heroBg');
  const heroContent = document.getElementById('heroContent');
  const heroHeadline = document.getElementById('heroHeadline');

  // Reveal words on load
  const revealEls = document.querySelectorAll('.reveal-word');
  if (reduced) {
    revealEls.forEach((el) => el.classList.add('is-visible'));
  } else {
    requestAnimationFrame(() => {
      revealEls.forEach((el) => el.classList.add('is-visible'));
    });
  }

  if (reduced) return;

  let ticking = false;
  let lastY = 0;

  function update() {
    const y = window.scrollY || window.pageYOffset;
    const vh = window.innerHeight;
    // parallax ratios
    const bgY = y * 0.35;
    const bgScale = 1 + Math.min(y / vh, 1) * 0.08;
    const contentY = y * 0.7;
    const contentOpacity = Math.max(0, 1 - y / (vh * 0.9));

    if (heroBg) {
      heroBg.style.transform = `translate3d(0, ${bgY}px, 0) scale(${bgScale})`;
    }
    if (heroContent) {
      heroContent.style.transform = `translate3d(0, ${-contentY * 0.4}px, 0)`;
      heroContent.style.opacity = contentOpacity;
    }
    ticking = false;
  }

  function onScroll() {
    if (!ticking) {
      requestAnimationFrame(update);
      ticking = true;
    }
  }

  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  update();
})();
