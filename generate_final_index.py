html_content = r"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
<title>Janine XVIII — A Debut Invitation</title>
<meta name="description" content="Eighteen years of grace, growth, and golden memories. Join us for the eighteenth birthday debut of Janine Gutierrez — Tuesday, 29 December 2026, 7 Corehouse, Baler, Aurora." />
<meta name="theme-color" content="#F8F6F1" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400;0,6..96,600;1,6..96,400&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400;1,600&family=Outfit:wght@300&family=Plus+Jakarta+Sans:wght@300;400;500;600&family=Pinyon+Script&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="assets/vendor/lenis.css" />
<link rel="stylesheet" href="assets/css/tailwind.css" />
<link rel="stylesheet" href="styles.css?v=61" />
<noscript>
<style>
  .preloader, #gate, .cursor, .grain { display: none !important; }
  .reveal, [data-reveal] { opacity: 1 !important; transform: none !important; filter: none !important; }
  body.is-locked { overflow: auto !important; height: auto !important; }
  body { overflow: auto !important; }
</style>
</noscript>
<script>
  document.documentElement.classList.remove('no-js');
  document.documentElement.classList.add('js', 'js-ready');

  // If script.js never boots (removed, blocked or errored), open the page
  // after 4s instead of leaving the gate/preloader and is-locked in place.
  window.setTimeout(function () {
    if (!window.__janineBooted) {
      var gate = document.getElementById('gate');
      var pre = document.getElementById('preloader');
      if (gate && gate.parentNode) gate.parentNode.removeChild(gate);
      if (pre && pre.parentNode) pre.parentNode.removeChild(pre);
      document.body.classList.remove('is-locked');
      document.documentElement.classList.add('page-ready');
    }
  }, 4000);
</script>
</head>
<body class="is-locked">

<a class="skip-link" href="#main">Skip to invitation</a>

<div class="grain" aria-hidden="true"></div>

<div class="progress" aria-hidden="true">
<span class="progress__track"><i id="progressBar"></i></span>
<em class="mono" id="progressLabel">00</em>
</div>

<div class="cursor" id="cursor" aria-hidden="true">
<div class="cursor__ring"><span class="cursor__label" id="cursorLabel"></span></div>
<div class="cursor__dot"></div>
</div>

<!-- 00 PRELOADER (Full-screen pastel pink with JG monogram and progress line) -->
<div class="preloader" id="preloader" aria-hidden="true">
<div class="preloader__inner">
<div class="preloader__row preloader__row--top">
<span class="mono">AN INVITATION <span class="preloader__dot">·</span> BALER <span class="preloader__dot">·</span> MMXXVI</span>
</div>
<div class="preloader__center">
<div class="preloader__mark">
<span class="preloader__jg">JG</span>
<span class="preorder__slash">//</span>
<span class="preloader__xviii">XVIII</span>
</div>
<p class="preloader__status mono" id="preStatus">SETTING THE TABLE</p>
</div>
<div class="preloader__row preloader__row--bottom">
<div class="preloader__bar"><span id="preBar"></span></div>
<div class="preloader__count"><span id="preCount">0</span><sup>%</sup></div>
</div>
</div>
</div>

<!-- MAGICAL GATE (FIXED & CENTERING MONOGRAM) -->
<div id="gate" aria-label="Welcome gate">
  <div class="gate-left"></div>
  <div class="gate-right"></div>
  <div class="gate-monogram-layer">
    <span class="gate-jg">JG</span>
  </div>
</div>

<!-- SIMPLE STICKY HEADER (DIRECT CHILD OF BODY) -->
<header class="site-header" id="siteHeader">
  <div class="mag-container site-header__inner">
    <a class="header-brand" href="#top" aria-label="Janine XVIII — top">
      <span class="header-brand__mono">JG</span>
      <span class="header-brand__text mono">JANINE · XVIII</span>
    </a>

    <div class="header-countdown" role="timer" aria-label="Countdown to Janine XVIII">
        <div class="header-countdown__unit"><b data-cd="days">00</b><span>DAYS</span></div>
        <span class="header-countdown__sep" aria-hidden="true">:</span>
        <div class="header-countdown__unit"><b data-cd="hrs">00</b><span>HRS</span></div>
        <span class="header-countdown__sep" aria-hidden="true">:</span>
        <div class="header-countdown__unit"><b data-cd="mins">00</b><span>MIN</span></div>
        <span class="header-countdown__sep header-countdown__sep--last" aria-hidden="true">:</span>
        <div class="header-countdown__unit header-countdown__unit--secs"><b data-cd="secs">00</b><span>SEC</span></div>
      </div>
    </div>
  </div>
</header>

<main id="main">

<div class="hero-stack">

<!-- 01 MAGAZINE COVER HERO -->
<section class="magazine-hero" id="top" data-theme="light" aria-label="Janine XVIII debut invitation">
  <div class="mag-container">

    <div class="hero-watermark" aria-hidden="true">JANINE</div>

    <!-- LEFT COLUMN: EYEBROW, HEADLINE, SUBTITLE, INFO, ACTIONS -->
    <div class="mag-left-column">
      <p class="mag-eyebrow">A DEBUT INVITATION</p>

      <h1 class="mag-masthead display" id="magMasthead">
        <span class="mag-headline-line">You’re invited to</span>
        <span class="mag-headline-line"><em>Janine’s</em> eighteenth.</span>
      </h1>

      <p class="mag-script">One night, eighteen years of love, and a celebration by the sea.</p>

      <p class="mag-info-line mono">TUESDAY, 29 DECEMBER 2026 · 7 COREHOUSE, BALER</p>

      <div class="mag-ctas">
        <a class="btn-pill btn-pill--hero-primary" href="#rsvp" data-magnetic data-cursor="RSVP">
          <span class="btn-pill__label">Reserve your seat</span>
          <span class="btn-pill__arrow" aria-hidden="true">→</span>
        </a>
        <a class="mag-secondary-link mono" href="#details">See the details <span aria-hidden="true">↓</span></a>
      </div>
    </div><!-- /.mag-left-column -->

    <!-- RIGHT COLUMN: ARCH PHOTO, OUTER RING, PHOTO DOTS, FLOWERS, RSVP -->
    <div class="mag-right-column">
      <div class="hero__arch-wrap">
        <div class="hero__arch-stack" id="heroArchStack">
          <div class="arch-stage" id="archStage">
            <div class="arch-ring" aria-hidden="true"></div>
            <div class="arch-glow" aria-hidden="true"></div>
            <div class="arch-frame">
              <img class="hero-bg" src="Photos/section1.jpeg?v=11" alt="">
              <div class="arch-vignette" aria-hidden="true"></div>
            </div>
            <div class="hero-subject-clip">
              <img class="hero-subject hero-subject--subject" src="Photos/Subject-trim.png?v=7" alt="Janine leaning on the arch frame" loading="eager" decoding="async">
            </div>
            <div class="hero-subject-clip">
              <img class="hero-subject hero-subject--janine" src="Photos/Janine-2-trim.png?v=7" alt="" loading="eager" decoding="async">
            </div>
            <div class="arch-hand-shadow" aria-hidden="true"></div>
            <div class="hero-garland" aria-hidden="true">
              <img class="garland-item garland-item--1" src="Photos/flower-png-24.png" alt="" loading="eager" decoding="async" />
              <img class="garland-item garland-item--2" src="Photos/flower-png-24.png" alt="" loading="eager" decoding="async" />
              <img class="garland-item garland-item--3" src="Photos/flower-png-24.png" alt="" loading="eager" decoding="async" />
              <img class="garland-item garland-item--4" src="Photos/flower-png-24.png" alt="" loading="eager" decoding="async" />
              <img class="garland-item garland-item--5" src="Photos/flower-png-24.png" alt="" loading="eager" decoding="async" />
            </div>
            <div class="arch-dots" role="group" aria-label="Choose hero photo">
              <span class="arch-dot-line" aria-hidden="true"></span>
              <button type="button" class="arch-dot is-active" data-hero-photo="0" aria-label="Photo 1: Janine by the sea" aria-pressed="true">1</button>
              <button type="button" class="arch-dot" data-hero-photo="1" aria-label="Photo 2" aria-pressed="false">2</button>
              <button type="button" class="arch-dot" data-hero-photo="2" aria-label="Photo 3" aria-pressed="false">3</button>
            </div>
          </div><!-- /.arch-stage -->
        </div><!-- /.hero__arch-stack -->
        <div class="hero-flower-cluster hero-flower-cluster--tl" aria-hidden="true">
          <img src="Photos/flower-vintage.png?v=2" alt="">
        </div>
        <div class="hero-flower-cluster hero-flower-cluster--tr" aria-hidden="true">
          <img src="Photos/flower-vintage.png?v=2" alt="">
        </div>
        <a class="hero-rsvp" href="#rsvp">
          <span>RSVP NOW</span>
          <span class="hero-rsvp__arrow" aria-hidden="true">→</span>
        </a>
      </div>
    </div><!-- /.mag-right-column -->

    </div><!-- /.mag-container -->

  <!-- 6 TINY FLOATS ONLY -->
  <div class="hero-floats" aria-hidden="true">
    <svg class="hero-float hero-petal" viewBox="0 0 24 24" style="--x:12%; --y:18%; --size:8px; --opacity:.22; --duration:18s; --delay:-2s; --sway:12px; color:#d98cbd;"><path d="M12 2C16 8 20 12 12 22 4 12 8 8 12 2Z" fill="currentColor"/></svg>
    <svg class="hero-float hero-sparkle" viewBox="0 0 24 24" style="--x:88%; --y:22%; --size:6px; --opacity:.2; --duration:16s; --delay:-7s; --sway:-8px; color:#c9679f;"><path d="M12 0l2.2 9.8L24 12l-9.8 2.2L12 24l-2.2-9.8L0 12l9.8-2.2L12 0Z" fill="currentColor"/></svg>
    <svg class="hero-float hero-petal" viewBox="0 0 24 24" style="--x:84%; --y:78%; --size:7px; --opacity:.18; --duration:21s; --delay:-11s; --sway:-10px; color:#d98cbd;"><path d="M12 2C16 8 20 12 12 22 4 12 8 8 12 2Z" fill="currentColor"/></svg>
    <svg class="hero-float hero-sparkle" viewBox="0 0 24 24" style="--x:18%; --y:82%; --size:5px; --opacity:.16; --duration:15s; --delay:-4s; --sway:8px; color:#c9679f;"><path d="M12 0l2.2 9.8L24 12l-9.8 2.2L12 24l-2.2-9.8L0 12l9.8-2.2L12 0Z" fill="currentColor"/></svg>
    <svg class="hero-float hero-petal" viewBox="0 0 24 24" style="--x:46%; --y:10%; --size:6px; --opacity:.2; --duration:19s; --delay:-13s; --sway:10px; color:#d98cbd;"><path d="M12 2C16 8 20 12 12 22 4 12 8 8 12 2Z" fill="currentColor"/></svg>
    <svg class="hero-float hero-sparkle" viewBox="0 0 24 24" style="--x:72%; --y:88%; --size:5px; --opacity:.18; --duration:17s; --delay:-9s; --sway:-8px; color:#c9679f;"><path d="M12 0l2.2 9.8L24 12l-9.8 2.2L12 24l-2.2-9.8L0 12l9.8-2.2L12 0Z" fill="currentColor"/></svg>
  </div>
</section>

<!-- MARQUEE -->
<div class="marquee" data-theme="light">
<div class="marquee__track" data-marquee data-marquee-speed="26">
<div class="marquee__group">
<span>JANINE AT EIGHTEEN</span><i aria-hidden="true">✦</i>
<span>CHAPTER XVIII</span><i aria-hidden="true">✦</i>
<span>AN EVENING OF GRACE &amp; ELEGANCE</span><i aria-hidden="true">✦</i>
<span>DECEMBER 29, 2026</span><i aria-hidden="true">✦</i>
<span>7 COREHOUSE, BALER</span><i aria-hidden="true">✦</i>
</div>
<div class="marquee__group" aria-hidden="true">
<span>JANINE AT EIGHTEEN</span>✦
<span>CHAPTER XVIII</span>✦
<span>AN EVENING OF GRACE &amp; ELEGANCE</span>✦
<span>DECEMBER 29, 2026</span>✦
<span>7 COREHOUSE, BALER</span>✦
</div>
</div>
</div>

<!-- 02 OUR STORY -->
<section class="section statement reveal" id="story" data-theme="light">
<span class="statement__side mono" aria-hidden="true">EIGHTEEN · EIGHTEEN · EIGHTEEN</span>
<div class="wrap">
<div class="rule">
<span class="mono rule__label">Our story</span>
<span class="mono rule__meta">Baler · MMXXVI</span>
</div>

<div class="statement__grid">
<aside class="statement__aside">
<div class="statement__num display" aria-hidden="true">XVIII</div>
<div class="statement__aside-body">
<span class="mono statement__aside-label">Eighteen years</span>
</div>
</aside>

<div class="statement__copy">
<p class="statement__lead">
Eighteen years of <em>grace</em>, growth, and <em>golden memories</em>.
</p>
<p>
Join us as we celebrate the beginning of a new chapter — an intimate evening of
timeless elegance, candlelight, and celebration in coastal Baler.
</p>
<p class="statement__signature script">With love, the Gutierrez family</p>
</div>

<div class="badges" aria-label="Event hashtags">
<a class="badge" href="#details" data-cursor="EXPLORE">#ChapterEighteen</a>
<a class="badge" href="#memories" data-cursor="EXPLORE">#JanineAt18</a>
<a class="badge" href="#rsvp" data-cursor="EXPLORE">#EveningInBloom</a>
</div>
</div>
</div>
</section>

</div><!-- /.hero-stack -->

<!-- 03 MEMORIES INTERLUDE (TWO CLOTHESLINES, 18 POLAROIDS) -->
<section class="section memories" id="memories" data-theme="dark">
<div class="gold-particles" aria-hidden="true">
<span class="gold-particle" style="top:10%; left:12%;"></span>
<span class="gold-particle" style="top:30%; left:88%;"></span>
<span class="gold-particle" style="top:55%; left:22%;"></span>
<span class="gold-particle" style="top:75%; left:78%;"></span>
</div>

<header class="memories__head">
<div class="memories__top">
<span class="mono">INTERLUDE — MEMORIES</span>
<span class="mono">2008 — 2026</span>
</div>

<h2 class="memories__title display">Memories <em>through time.</em></h2>
<p class="memories__note">A constellation of eighteen years. Tap any photo to view in fullscreen.</p>
</header>

<div class="memories-rows">
<div class="row memories-row memories-row--one">
<div class="track" id="memTrack1">
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="0" data-src="assets/Photos/web/IMG_3485.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/web/IMG_3485.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="1" data-src="assets/Photos/web/IMG_3503.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/web/IMG_3503.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="2" data-src="assets/Photos/web/IMG_3550.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/web/IMG_3550.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="3" data-src="assets/Photos/web/IMG_3572.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/web/IMG_3572.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="4" data-src="assets/Photos/web/IMG_3611.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/web/IMG_3611.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="5" data-src="assets/Photos/web/IMG_3645.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/web/IMG_3645.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="6" data-src="assets/Photos/web/IMG_3784.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/web/IMG_3784.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="7" data-src="assets/Photos/web/IMG_3806.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/web/IMG_3806.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="8" data-src="assets/Photos/web/IMG_3838.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/web/IMG_3838.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
</div>
</div>
<div class="row memories-row memories-row--two">
<div class="track" id="memTrack2">
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="9" data-src="assets/Photos/web/IMG_3879.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/web/IMG_3879.JPG" alt=""  class="rot"/>
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="10" data-src="assets/Photos/web/IMG_3904.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/web/IMG_3904.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="11" data-src="assets/Photos/web/IMG_4019.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/web/IMG_4019.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="12" data-src="assets/Photos/web/IMG_3490.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/web/IMG_3490.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="13" data-src="assets/Photos/web/IMG_3510.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/web/IMG_3510.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="14" data-src="assets/Photos/IMG_3509.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/IMG_3509.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="15" data-src="assets/Photos/IMG_3535.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/IMG_3535.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="16" data-src="assets/Photos/IMG_3938.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/IMG_3938.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
<figure class="polaroid" tabindex="0" role="button" aria-label="Open photo, Janine · 2026" data-index="17" data-src="assets/Photos/IMG_3905.JPG" data-caption="Janine · 2026">
<span class="pin" aria-hidden="true"></span>
<div class="photo">
<img src="assets/Photos/IMG_3905.JPG" alt="" />
</div>
<figcaption>Janine · 2026</figcaption>
</figure>
</div>
</div>
</div>

<div class="memories-album-cta">
  <a class="albums-cta" href="albums.html" data-albums-link>
    <svg class="albums-cta__icon" viewBox="0 0 24 24" fill="none" aria-hidden="true">
      <path d="M4 8h3.2L8.6 5.8A1 1 0 0 1 9.3 5h5.4a1 1 0 0 1 .7.3L16.8 8H20a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V10a2 2 0 0 1 2-2Z" stroke="currentColor" stroke-width="1.6" />
      <circle cx="12" cy="13" r="3.2" stroke="currentColor" stroke-width="1.6" />
    </svg>
    <span>View Full Albums</span>
    <span class="albums-cta__arrow" aria-hidden="true">→</span>
  </a>
</div>
</section>

<!-- FULLSCREEN PHOTO LIGHTBOX MODAL -->
<div class="lightbox-modal" id="lightboxModal" role="dialog" aria-modal="true" aria-label="Photo Lightbox" hidden>
<div class="lightbox-overlay" id="lightboxOverlay"></div>
<div class="lightbox-container" id="lightboxContainer">
<button class="lightbox-close-btn" id="lightboxCloseBtn" type="button" aria-label="Close photo viewer">✕</button>
<button class="lightbox-nav-btn lightbox-prev-btn" id="lightboxPrevBtn" type="button" aria-label="Previous photo">‹</button>
<button class="lightbox-nav-btn lightbox-next-btn" id="lightboxNextBtn" type="button" aria-label="Next photo">›</button>

<div class="lightbox-stage" id="lightboxStage">
<div class="lightbox-shimmer" id="lightboxShimmer"></div>
<img class="lightbox-img" id="lightboxImg" src="" alt="Fullscreen photo" />
</div>

<div class="lightbox-footer">
<div class="lightbox-caption mono" id="lightboxCaption">MEMORY I · 2008</div>
<div class="lightbox-counter mono" id="lightboxCounter">01 / 18</div>
</div>
</div>
</div>

<!-- 04 THE DETAILS & CELEBRATION RITES -->
<section class="section details reveal" id="details" data-theme="light">
<div class="wrap">
<div class="rule">
<span class="mono rule__label">II. The Details</span>
<span class="mono rule__meta">Program &amp; Schedule</span>
</div>

<header class="section-head">
<h2 class="display details__title">An Evening <em>of Celebration.</em></h2>
<p class="details__intro">We gather by the ocean in Baler for a night of candlelight, music, and golden memories.</p>
</header>

<p class="details__motif mono">18 ROSES · 18 CANDLES · 18 TREASURES</p>

<div class="details__grid">
<div class="detail-card">
<div class="detail-card__header">
<span class="detail-card__num mono">I.</span>
<span class="detail-card__tag mono">THE DATE</span>
</div>
<h3 class="detail-card__title display">Tuesday, 29 Dec 2026</h3>
<p class="detail-card__body">Mark your calendar for an unforgettable evening in Baler, Aurora.</p>
</div>

<div class="detail-card">
<div class="detail-card__header">
<span class="detail-card__num mono">II.</span>
<span class="detail-card__tag mono">COCKTAILS</span>
</div>
<h3 class="detail-card__title display">5:30 PM · Sunset Hour</h3>
<p class="detail-card__body">Welcome drinks, ocean breeze, and acoustic melodies as twilight arrives.</p>
</div>

<div class="detail-card">
<div class="detail-card__header">
<span class="detail-card__num mono">III.</span>
<span class="detail-card__tag mono">MAIN PROGRAM</span>
</div>
<h3 class="detail-card__title display">7:00 PM · Dinner &amp; Dances</h3>
<p class="detail-card__body">The 18 Roses, 18 Candles, 18 Treasures, and formal debutante program.</p>
</div>
</div>
</div>
</section>

<!-- 05 COURT OF HONOR -->
<section class="section court-honor-sec reveal" id="courtHonor" data-theme="dark">
<div class="gold-particles" aria-hidden="true">
<span class="gold-particle" style="top:15%; left:8%;"></span>
<span class="gold-particle" style="top:45%; left:88%;"></span>
<span class="gold-particle" style="top:75%; left:12%;"></span>
</div>

<div class="court-bg-watermark mono" aria-hidden="true">HONOR</div>

<div class="court-wrap">
<div class="court-honor__head">
<h2 class="display court-honor__title">The Court <em>of Honor.</em></h2>
<p class="court-honor__subtitle mono">HONORED GUESTS &amp; PARTICIPANTS</p>
</div>

<div class="court-honor__tabs" role="tablist">
<button class="court-tab-btn is-active" type="button" data-court-tab="roses" role="tab" aria-selected="true">18 ROSES</button>
<button class="court-tab-btn" type="button" data-court-tab="candles" role="tab" aria-selected="false">18 CANDLES</button>
<button class="court-tab-btn" type="button" data-court-tab="treasures" role="tab" aria-selected="false">18 GIFTS/TREASURES</button>
<button class="court-tab-btn" type="button" data-court-tab="shoes" role="tab" aria-selected="false">18 SHOES/SANDALS (size 37)</button>
<button class="court-tab-btn" type="button" data-court-tab="bluebills" role="tab" aria-selected="false">18 BLUE BILLS</button>
<button class="court-tab-btn" type="button" data-court-tab="shots" role="tab" aria-selected="false">18 SHOTS</button>
<button class="court-tab-btn" type="button" data-court-tab="family" role="tab" aria-selected="false">THE COURT &amp; FAMILY</button>
</div>

<div class="court-honor__panel" id="courtPanelContainer"></div>
</div>
</section>

<!-- 06 DRESS CODE -->
<section class="section palette-sec reveal" id="dress-code" data-theme="light">
<div class="wrap">
<div class="rule">
<span class="mono rule__label">III. Dress code &amp; palette</span>
<span class="mono rule__meta">Formal attire</span>
</div>

<div class="palette__grid">
<div class="palette__intro">
<h2 class="display palette__title">Formal <em>Black Tie.</em></h2>
<p class="palette__copy">
We invite our cherished guests to dress in formal evening attire inspired by our coastal gold and warm champagne palette.
</p>

<div class="attire-cards-row">
<div class="attire-card">
<svg class="attire-card__icon" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" hidden>
<path d="M7.5 7h9l1.8 3.4L15.8 14l-1.9-2v5h-4v-5l-1.9 2-3.5-3.6L7.5 7Z"/>
<path d="M12 9.5v5"/>
</svg>
<h4 class="attire-card__title mono">GENTLEMEN</h4>
<p class="attire-card__body">Black tie, dark formal suits, or traditional formal Barong Tagalog.</p>
</div>
<div class="attire-card">
<svg class="attire-card__icon" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" hidden>
<path d="M12 3.2c2 2.1 3 3.1 3 5.1 0 2.1-1.1 3.2-1.1 5.1v8.1h-3.8v-8.1c0-1.9-1.1-3-1.1-5.1 0-2 1-3 3-5.1Z"/>
<path d="M9 21h6"/>
</svg>
<h4 class="attire-card__title mono">LADIES</h4>
<p class="attire-card__body">Floor-length gowns, formal cocktail dresses in champagne, gold, blush, or warm neutrals.</p>
</div>
</div>
</div>

<div class="palette__swatches">
<span class="palette__label mono">THE EVENT PALETTE</span>
<div class="swatches-row">
<div class="arch-swatch" style="--swatch-bg: #F4EFE6; --swatch-border: #D4C5B9;">
<div class="arch-swatch__color"></div>
<span class="arch-swatch__name mono">CREAM</span>
<span class="arch-swatch__hex mono">#F4EFE6</span>
</div>
<div class="arch-swatch" style="--swatch-bg: #E8D9D6; --swatch-border: #C8B9B6;">
<div class="arch-swatch__color"></div>
<span class="arch-swatch__name mono">BLUSH</span>
<span class="arch-swatch__hex mono">#E8D9D6</span>
</div>
<div class="arch-swatch" style="--swatch-bg: #E9D8B4; --swatch-border: #C9B894;">
<div class="arch-swatch__color"></div>
<span class="arch-swatch__name mono">CHAMPAGNE</span>
<span class="arch-swatch__hex mono">#E9D8B4</span>
</div>
<div class="arch-swatch" style="--swatch-bg: #B08D3C; --swatch-border: #906D1C;">
<div class="arch-swatch__color"></div>
<span class="arch-swatch__name mono">GOLD</span>
<span class="arch-swatch__hex mono">#B08D3C</span>
</div>
<div class="arch-swatch" style="--swatch-bg: #1A1814; --swatch-border: #3A3834;">
<div class="arch-swatch__color"></div>
<span class="arch-swatch__name mono">INK</span>
<span class="arch-swatch__hex mono">#1A1814</span>
</div>
</div>
</div>
</div>
</div>
</section>

<!-- 07 LOCATION -->
<section class="section location-sec reveal" id="location" data-theme="dark">
<div class="gold-particles" aria-hidden="true">
<span class="gold-particle" style="top:15%; left:15%;"></span>
<span class="gold-particle" style="top:70%; left:85%;"></span>
</div>

<div class="wrap">
<div class="rule">
<span class="mono rule__label" style="color: #D9B87A;">V. The Destination</span>
<span class="mono rule__meta" style="color: rgba(255,250,243,0.6);">Baler, Aurora</span>
</div>

<div class="location__grid">
<div class="location__info">
<h2 class="display location__title">7 Corehouse, <em>Baler, Aurora.</em></h2>
<p class="location__address mono">7 Corehouse, Baler, Aurora, Philippines</p>
<p class="location__body">
Join us for Janine&rsquo;s 18th birthday debut celebration at 7 Corehouse in Baler, Aurora.
</p>

<div class="location__actions">
<a class="btn-pill btn-pill--gold-solid" href="https://www.google.com/maps/search/?api=1&amp;query=7+Corehouse+Baler+Aurora+Philippines" target="_blank" rel="noopener" data-cursor="MAPS">
<span class="btn-pill__label">GET DIRECTIONS</span>
<span class="btn-pill__arrow" aria-hidden="true">↗</span>
</a>
<button class="btn-pill btn-pill--gold-outline" id="copyAddressBtn" type="button" data-magnetic>
<span class="btn-pill__label" id="copyAddressText">COPY ADDRESS</span>
</button>
</div>
</div>

<div class="location__photo-card">
<div class="location__arch-frame">
<!-- TODO MAP: The Google Maps search for "7 Corehouse, Baler, Aurora, Philippines" returned Baler only, with no pinned 7 Corehouse. The embed below uses the requested z=16 URL; verify the pin actually appears at 7 Corehouse. If it does not, replace this iframe src and/or the GET DIRECTIONS href with the exact Google Maps place URL or full street address once confirmed; do not guess an address. -->
<iframe src="https://www.google.com/maps?q=7+Corehouse+Baler+Aurora+Philippines&amp;z=16&amp;output=embed" title="Map of 7 Corehouse, Baler, Aurora, Philippines" loading="lazy" allowfullscreen></iframe>
<div class="location__map-label mono" hidden>
<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
<path d="M12 21s7-6.1 7-11a7 7 0 1 0-14 0c0 4.9 7 11 7 11Z"/>
<circle cx="12" cy="10" r="2.6"/>
</svg>
<span>7 Corehouse · Baler, Aurora</span>
</div>
</div>
</div>
</div>
</div>
</section>

<!-- 08 RSVP FORM -->
<section class="section rsvp reveal" id="rsvp" data-theme="dark">
<div class="gold-particles" aria-hidden="true">
<span class="gold-particle" style="top:20%; left:80%;"></span>
<span class="gold-particle" style="top:60%; left:10%;"></span>
</div>

<div class="rsvp-container">
<div class="rule" style="margin-bottom: 2rem;">
<span class="mono rule__label" style="color: #D9B87A;">VI. Your Reply</span>
<span class="mono rule__meta" style="color: rgba(255,250,243,0.6);">Kindly reply by 10 October 2026</span>
</div>

<div class="rsvp-two-col">
<div class="rsvp-left-col">
<span class="badge badge--clean mono">KINDLY REPLY BY 10 OCTOBER 2026</span>
<h2 class="rsvp__title display">Will you <em>join us?</em></h2>
<p class="rsvp__copy">
The evening is intimate by design. Kindly let us know if you can be there — your reply reserves your place at the table.
</p>

<div class="rsvp-info-list">
<div class="rsvp-info-row">
<span class="rsvp-info-label mono">DATE</span>
<span class="rsvp-info-val display">Tuesday, 29 December 2026</span>
</div>
<div class="rsvp-info-row">
<span class="rsvp-info-label mono">TIME</span>
<span class="rsvp-info-val display">Cocktails 5:30 PM · Program 7:00 PM</span>
</div>
<div class="rsvp-info-row">
<span class="rsvp-info-label mono">VENUE</span>
<span class="rsvp-info-val display">7 Corehouse, Baler, Aurora</span>
</div>
<div class="rsvp-info-row">
<span class="rsvp-info-label mono">DRESS</span>
<span class="rsvp-info-val display">Formal · Black Tie</span>
</div>
</div>
</div>

<div class="rsvp-right-col">
<form class="rsvp__form rsvp__form--card" id="rsvpForm" novalidate>
<div class="form-row-2col">
<div class="field">
<label class="field__label mono" for="rsvpName">FULL NAME</label>
<input class="field__input field__input--underline" id="rsvpName" name="name" type="text" autocomplete="name" placeholder="Your full name" maxlength="80" required />
</div>
<div class="field">
<label class="field__label mono" for="rsvpContact">CONTACT NUMBER</label>
<input class="field__input field__input--underline" id="rsvpContact" name="contact" type="tel" autocomplete="tel" placeholder="+63 900 000 0000" maxlength="24" required />
</div>
</div>

<fieldset class="field field--choices">
<legend class="field__label mono">ATTENDANCE</legend>
<div class="choices choices--pills">
<label class="choice choice--pill">
<input type="radio" name="attendance" value="accepts" required />
<span class="choice__body">
<span class="choice__text">Joyfully accepts</span>
</span>
</label>
<label class="choice choice--pill">
<input type="radio" name="attendance" value="declines" required />
<span class="choice__body">
<span class="choice__text">Regretfully declines</span>
</span>
</label>
</div>
</fieldset>

<div class="field">
<label class="field__label mono" for="rsvpDietary">DIETARY PREFERENCES</label>
<input class="field__input field__input--underline" id="rsvpDietary" name="dietary" type="text" placeholder="Allergies, plant-based, none" maxlength="120" />
</div>

<div class="field field--message">
<label class="field__label mono" for="rsvpMessage">A NOTE FOR JANINE</label>
<textarea class="field__input field__textarea field__textarea--underline" id="rsvpMessage" name="message" rows="3" maxlength="240" placeholder="A few words for Janine..."></textarea>
<span class="field__count mono" id="messageCount">0 / 240</span>
</div>

<button class="btn-submit btn-submit--full-gold" type="submit" data-magnetic data-cursor="SEND">
<span class="btn-submit__text">RSVP NOW →</span>
</button>
</form>

<div class="pass-shell" id="passShell" hidden>
<div class="pass-stage" id="passStage"></div>
<div class="pass-actions">
<button type="button" class="btn-line" id="printPass">SAVE / PRINT PASS</button>
<button type="button" class="btn-line" id="editReply">EDIT REPLY</button>
</div>
</div>
</div>
</div>
</div>
</section>

</main>

<!-- 09 FOOTER SECTION -->
<footer class="site-footer reveal" id="footer" data-theme="dark">
<div class="gold-particles" aria-hidden="true">
<span class="gold-particle" style="top:25%; left:10%;"></span>
<span class="gold-particle" style="top:60%; left:85%;"></span>
</div>

<div class="wrap">
<div class="footer__wordmark-ltr display" id="footerWordmarkLtr" aria-label="JANINE XVIII">
  <span class="ltr">J</span><span class="ltr">A</span><span class="ltr">N</span><span class="ltr">I</span><span class="ltr">N</span><span class="ltr">E</span>
  <span class="ltr-space">&nbsp;</span>
  <span class="ltr">X</span><span class="ltr">V</span><span class="ltr">I</span><span class="ltr">I</span><span class="ltr">I</span>
</div>

<div class="footer__monogram" aria-hidden="true"><span>JG</span></div>

<div class="footer__gold-line" aria-hidden="true"></div>

<p class="footer__thankyou display">
With love, Janine &amp; the Gutierrez family.
</p>

<div class="footer__rsvp-cta">
  <a class="btn-pill btn-pill--gold-solid" href="#rsvp" data-magnetic data-cursor="RSVP">
    <span class="btn-pill__label">RSVP</span>
    <span class="btn-pill__arrow" aria-hidden="true">↗</span>
  </a>
</div>

<nav class="footer__nav-large" aria-label="Footer Navigation">
<a class="footer-nav-link" href="#story">
<span class="footer-nav-link__num mono">01</span>
<span class="footer-nav-link__text display">Our Story</span>
<span class="footer-nav-link__arrow" aria-hidden="true">↗</span>
</a>
<a class="footer-nav-link" href="#memories">
<span class="footer-nav-link__num mono">02</span>
<span class="footer-nav-link__text display">Memories</span>
<span class="footer-nav-link__arrow" aria-hidden="true">↗</span>
</a>
<a class="footer-nav-link" href="#details">
<span class="footer-nav-link__num mono">03</span>
<span class="footer-nav-link__text display">Details</span>
<span class="footer-nav-link__arrow" aria-hidden="true">↗</span>
</a>
<a class="footer-nav-link" href="#courtHonor">
<span class="footer-nav-link__num mono">04</span>
<span class="footer-nav-link__text display">Court of Honor</span>
<span class="footer-nav-link__arrow" aria-hidden="true">↗</span>
</a>
<a class="footer-nav-link" href="#location">
<span class="footer-nav-link__num mono">05</span>
<span class="footer-nav-link__text display">Location</span>
<span class="footer-nav-link__arrow" aria-hidden="true">↗</span>
</a>
<a class="footer-nav-link" href="#rsvp">
<span class="footer-nav-link__num mono">06</span>
<span class="footer-nav-link__text display">RSVP</span>
<span class="footer-nav-link__arrow" aria-hidden="true">↗</span>
</a>
</nav>

<div class="footer__event-info">
<h4 class="display footer__date-line">Tuesday, 29 December 2026</h4>
<p class="mono footer__venue-line">7 COREHOUSE · BALER, AURORA</p>
</div>

<div class="footer__top-row">
<a class="btn-pill btn-pill--gold-outline btn-pill--back-to-top" href="#top" data-magnetic data-cursor="TOP">
<span class="btn-pill__label">BACK TO TOP</span>
<span class="btn-pill__arrow" aria-hidden="true">↑</span>
</a>
</div>

<div class="footer__bottom mono">
<span>© 2026 JANINE GUTIERREZ DEBUT</span>
<span class="footer__credit">Made with love</span>
</div>
</div>
</footer>

<script src="assets/vendor/gsap.min.js"></script>
<script src="assets/vendor/ScrollTrigger.min.js"></script>
<script src="assets/vendor/lenis.min.js"></script>
<script src="script.js?v=38"></script>
<script>
  document.querySelectorAll("[data-albums-link]").forEach(function (link) {
    link.addEventListener("click", function (event) {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      link.classList.add("is-leaving");
      window.setTimeout(function () {
        window.location.href = link.getAttribute("href");
      }, 250);
    });
  });
</script>
</body>
</html>"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("index.html successfully regenerated from the current template, including the albums button.")
