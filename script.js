/* ==========================================================================
   JANINE XVIII — ROBUST PRELOADER, GATE & REVEAL SCRIPT
   ========================================================================== */

/* Flower sources: local files only (no hotlinking). */
const FLOWER_CONFIG = {
  "1": {
    src: "Photos/flowers/flower-1.png",
    fallback: "Photos/flowers/flower-1.png"
  },
  "2": {
    src: "Photos/flowers/flower-2.png",
    fallback: "Photos/flowers/flower-2.png"
  },
  "3": {
    src: "Photos/flowers/flower-3.png",
    fallback: "Photos/flowers/flower-3.png"
  }
};

var COURT_DATA = {
  roses: [
    "Jameson Gutierrez", "Jc Gabriel Gutierrez", "Jayden Carl Gutierrez", "Mc Grady Gutierrez",
    "John Lloyd Gutierrez", "Sir Kiel Santos", "Patric Paul Gutierrez", "Marc Johnvic Bugawan",
    "Prince Carl Tena", "Leenmar Gutierrez", "Asley Kerby Montejo", "French Arvee Montejo",
    "R-g Jerome Gutierrez", "Juzzrey Cais", "Romar Gutierrez", "Arnold Montejo", "Roberto Gutierrez", "Humphry Gutierrez"
  ],
  candles: [
    "Mhara Gutierrez", "Maica Gutierrez", "Arabelle Montejo", "Roanne Gutierrez", "Rhean Joyce Siblang",
    "Cindy Lorraine Delos Santos", "Cristine Bautista", "Therese Pimentel", "Ladea Amatorio", "John Dave Gomez",
    "Rey Ven Bitong", "Rhon Jay Raz", "Yzabelle Oreña", "Gelene Tena", "Tim Valdez", "Shakira Balery Cuento", "Berna Bautista", "Marilou Gutierrez"
  ],
  treasures: [
    "Cyren Gutierrez", "Janice Sindac", "Ikang Villaflor", "Alexis Ann Barcelona",
    "Krisha Nazarel Cuento", "Marjorie Gutierrez", "Kayrie Flora", "Jackie Sindac",
    "Yra Angela Cabuñalda", "Fathima Abdul-Muthalef",
    "Jomar Valdez", "Johannes Espinosa", "Mhacrain Angara", "Rain Arron Pimentel", "Andrei Ade", "Kristian Ignacio", "Dean Lester Tandet", "John Arzhel De Castro"
  ],
  shoes: [
    "Stefany Herminigildo", "Nica Vitug", "Mhara Gutierrez", "Jamaica Raile Gutierrez", "Gale Padayao", "Shane Irish Cuento", "Allaisa Vicente", "Gellie Mae Villaganas", "Rhean Joyce Siblang", "Imran Chris Gutierrez", "Dann Aizel Ruzol", "John Lloyd Sindac", "Heazer Catipon", "Mc Lene Clarito", "Zander Mercado", "Rolljohn Villaruel", "Ceejay Jocson"
  ],
  bluebills: [
    "Macoy Bautista", "R-g Jerome Gutierrez", "Joanne Gutierrez", "Yvette Montejo", "Manilyn Perea",
    "Mira Flor Mercado", "French Arvee Montejo", "Cryrille Batallones", "Anna Amparo", "Neogelio Bautista",
    "Dhan Roque", "Lizeth Delos Santos", "Vanessa De Asis", "Rhonnel Martinez", "Roberto Gutierrez", "Asher Bihasa",
    "Liezel Amatorio", "Olive Pimentel"
  ],
  shots: [
    "French Arvee Montejo", "Asley Kerby Montejo", "R-g Jerome Gutierrez", "Leenmar Gutierrez", "John Cyrille Batallones",
    "Patric Paul Gutierrez", "Marc Johnvic Bugawan", "Rolljohn Villaruel", "Sir Kiel Santos", "John Arzhel De Castro",
    "Dean Lester Tandet", "Rhon Jay Raz", "Imran Chris Gutierrez", "Kristian Ignacio", "Andrei Ade", "Ceejay Jocson",
    "Jadelord Mislang", "Zander Mercado"
  ],
  family: [
    { num: "MOTHER", name: "Mrs. Name Surname" }, { num: "FATHER", name: "Mr. Name Surname" },
    { num: "NINONG", name: "Ninong 1, Ninong 2, Ninong 3" }, { num: "NINANG", name: "Ninang 1, Ninang 2, Ninang 3" },
    { num: "MAIDS OF HONOR", name: "Bestfriend 1, Bestfriend 2, Bestfriend 3, Bestfriend 4" },
    { num: "ESCORTS", name: "Gentleman 1, Gentleman 2, Gentleman 3, Gentleman 4" },
    { num: "EMCEE & HOST", name: "Emcee Name & Host Name" },
    { num: "PHOTOGRAPHER & CREW", name: "Photographer & Videographer" }
  ]
};

(function () {
  "use strict";

  var html = document.documentElement;
  var body = document.body;

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  var hasGSAP = typeof window.gsap !== "undefined";
  var hasScrollTrigger = hasGSAP && typeof window.ScrollTrigger !== "undefined";
  var hasLenis = typeof window.Lenis !== "undefined";
  var lenis = null;

  if (hasScrollTrigger && !reduceMotion) gsap.registerPlugin(ScrollTrigger);

  var EVENT = {
    date: "2026-12-29T18:00:00+08:00",
    storageKey: "janine-xviii-rsvp-v1"
  };

  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) {
    return Array.prototype.slice.call((ctx || document).querySelectorAll(sel));
  }
  function clamp(v, min, max) { return Math.min(Math.max(v, min), max); }
  function pad(n, len) {
    var s = String(n);
    while (s.length < (len || 2)) s = "0" + s;
    return s;
  }
  function escapeHTML(value) {
    return String(value == null ? "" : value).replace(/[&<>"']/g, function (ch) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch];
    });
  }

  /* 01 COUNTDOWN */
  function initCountdown() {
    try {
      var target = new Date(EVENT.date).getTime();
      var daysEls = $$('[data-cd="days"]');
      var hrsEls = $$('[data-cd="hrs"]');
      var minsEls = $$('[data-cd="mins"]');
      var secsEls = $$('[data-cd="secs"]');
      var footerInfoEl = document.getElementById("magFooterInfo");

      function update() {
        var now = Date.now();
        var diff = target - now;
        if (diff < 0) diff = 0;

        var days = Math.floor(diff / (1000 * 60 * 60 * 24));
        var hours = Math.floor((diff % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
        var mins = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));
        var secs = Math.floor((diff % (1000 * 60)) / 1000);

        var pDays = pad(days, days >= 100 ? 3 : 2);
        var pHrs = pad(hours, 2);
        var pMins = pad(mins, 2);
        var pSecs = pad(secs, 2);

        daysEls.forEach(function (el) { el.textContent = pDays; });
        hrsEls.forEach(function (el) { el.textContent = pHrs; });
        minsEls.forEach(function (el) { el.textContent = pMins; });
        secsEls.forEach(function (el) { el.textContent = pSecs; });

        if (diff <= 0 && footerInfoEl) {
          footerInfoEl.innerHTML = '<p class="mono" style="color: #D9B87A; font-weight: 700;">Tonight we celebrate</p>';
        }
      }

      update();
      window.setInterval(update, 1000);
    } catch (e) {
      console.error("Countdown error:", e);
    }
  }

  /* 02B HERO PARALLAX — outer arch ring only, max 8px, photo untouched */
  function initHeroParallax() {
    try {
      if (reduceMotion || !finePointer) return;
      var hero = document.querySelector(".magazine-hero");
      if (!hero) return;
      var layers = hero.querySelectorAll(".hero__arch-ring");
      if (!layers.length) return;

        var targetX = 0;
        var targetY = 0;
        var currentX = 0;
        var currentY = 0;
        var raf = null;

        function render() {
          currentX += (targetX - currentX) * 0.08;
          currentY += (targetY - currentY) * 0.08;
          layers.forEach(function (layer) {
            layer.style.setProperty("--parallax-x", currentX.toFixed(2) + "px");
            layer.style.setProperty("--parallax-y", currentY.toFixed(2) + "px");
          });
          if (Math.abs(targetX - currentX) > 0.05 || Math.abs(targetY - currentY) > 0.05) {
            raf = window.requestAnimationFrame(render);
          } else {
            raf = null;
          }
        }

        function onMove(event) {
          var rect = hero.getBoundingClientRect();
          if (!rect.width || !rect.height) return;
          var px = (event.clientX - rect.left) / rect.width - 0.5;
          var py = (event.clientY - rect.top) / rect.height - 0.5;
          targetX = Math.max(-8, Math.min(8, px * 8));
          targetY = Math.max(-8, Math.min(8, py * 8));
          if (!raf) raf = window.requestAnimationFrame(render);
        }

        function reset() {
          targetX = 0;
          targetY = 0;
          if (!raf) raf = window.requestAnimationFrame(render);
        }

        hero.addEventListener("pointermove", onMove, { passive: true });
        hero.addEventListener("pointerleave", reset, { passive: true });
      } catch (e) {
        console.error("Hero parallax error:", e);
      }
    }

    /* 03 BULLETPROOF PRELOADER & GATE CONTROLLER
     Sequence: rAF counter (about 2s) -> fade preloader -> gate opens 1.2s
     -> remove both -> unlock scroll. Failsafes: 4s loader, 5.5s gate,
     click-to-skip, and try/catch. */
  function initPreloaderAndGate() {
    try {
      var pre = document.getElementById("preloader");
      var gate = document.getElementById("gate");
      var bar = document.getElementById("preBar");
      var count = document.getElementById("preCount");
      var status = document.getElementById("preStatus");

      var started = (window.performance && performance.now) ? performance.now() : Date.now();
      var duration = 2000;
      var finished = false;
      var gateOpened = false;
      var rafId = null;

      function setProgress(p) {
        p = Math.max(0, Math.min(1, p));
        if (bar) bar.style.width = (p * 100).toFixed(2) + "%";
        if (count) count.textContent = String(Math.round(p * 100));
        if (status && p >= 1) status.textContent = "WELCOME ABOARD";
      }

      function openGate() {
        if (gateOpened) return;
        gateOpened = true;
        body.classList.remove("is-locked");
        html.classList.add("page-ready");
        if (gate) gate.classList.add("open");
        window.setTimeout(function () {
          if (gate && gate.parentNode) gate.parentNode.removeChild(gate);
        }, 1800);
      }

      function finishPreloader() {
        if (finished) return;
        finished = true;
        setProgress(1);
        if (pre) pre.classList.add("is-done");
        // Fade/slide the preloader, then open the gate once it is clearing.
        window.setTimeout(function () {
          if (pre && pre.parentNode) pre.parentNode.removeChild(pre);
        }, 1000);
        window.setTimeout(openGate, 1000);
      }

      function skip() {
        if (finished && gateOpened) return;
        if (!finished) finishPreloader();
        else openGate();
      }

      function tick(now) {
        var elapsed = now - started;
        setProgress(Math.min(elapsed / duration, 1));
        if (elapsed < duration) {
          rafId = window.requestAnimationFrame(tick);
        } else {
          finishPreloader();
        }
      }

      rafId = window.requestAnimationFrame(tick);

      // Hard failsafes: loader ends by 4s, gate opens by 5.5s.
      window.setTimeout(function () {
        if (!finished) finishPreloader();
      }, 4000);
      window.setTimeout(function () {
        if (!gateOpened) openGate();
      }, 5500);

      // Final safety: never leave the page locked or content unrevealed.
      window.setTimeout(function () {
        body.classList.remove("is-locked");
        html.classList.add("page-ready");
        $$(".reveal, [data-reveal]").forEach(function (el) { el.classList.add("in-view"); });
      }, 6000);

      if (pre) pre.addEventListener("click", skip);
      if (gate) gate.addEventListener("click", skip);
    } catch (e) {
      console.error("Gate/Preloader error:", e);
      var p = document.getElementById("preloader");
      if (p && p.parentNode) p.parentNode.removeChild(p);
      var g = document.getElementById("gate");
      if (g && g.parentNode) g.parentNode.removeChild(g);
      body.classList.remove("is-locked");
      html.classList.add("js-ready", "page-ready");
      $$(".reveal, [data-reveal]").forEach(function (el) { el.classList.add("in-view"); });
    }
  }

  /* 03 STICKY HEADER & INTERSECTION OBSERVER REVEALS */
  function initHeaderAndReveals() {
    try {
      var header = document.getElementById("siteHeader");
      var hero = document.getElementById("top");

      if (header && hero && typeof IntersectionObserver !== "undefined") {
        var observer = new IntersectionObserver(function (entries) {
          entries.forEach(function (entry) {
            var stuck = entry.boundingClientRect.top < - (hero.offsetHeight * 0.75);
            header.classList.toggle("is-stuck", stuck);
          });
        }, { threshold: [0, 0.1, 0.5] });
        observer.observe(hero);
      }

      // Arm reveals only now (content stays visible by default until this point).
      html.classList.add("reveal-armed");

      // Single IntersectionObserver for reveals (threshold 0.1)
      if (typeof IntersectionObserver !== "undefined") {
        var revealObserver = new IntersectionObserver(function (entries) {
          entries.forEach(function (entry) {
            if (entry.isIntersecting) {
              entry.target.classList.add("in-view");
              revealObserver.unobserve(entry.target);
            }
          });
        }, { threshold: 0.1, rootMargin: "0px 0px -5% 0px" });

        $$(".reveal, [data-reveal]").forEach(function (el) {
          revealObserver.observe(el);
        });
      } else {
        $$(".reveal, [data-reveal]").forEach(function (el) {
          el.classList.add("in-view");
        });
      }

      // Failsafes: force all reveals in-view after 3s; page-ready at 3.5s.
      window.setTimeout(function () {
        $$(".reveal, [data-reveal]").forEach(function (el) {
          el.classList.add("in-view");
        });
      }, 3000);

      window.setTimeout(function () {
        html.classList.add("page-ready");
        $$(".reveal, [data-reveal]").forEach(function (el) {
          el.classList.add("in-view");
        });
      }, 3500);
    } catch (e) {
      console.error("Header/Reveal error:", e);
      $$(".reveal, [data-reveal]").forEach(function (el) {
        el.classList.add("in-view");
      });
    }
  }

  /* 03b CALIBRATION (temporary; only for #calibrate) */
  function initCalibration() {
    try {
      if (!window.location.hash || window.location.hash !== "#calibrate") return;

      var panel = document.createElement("div");
      panel.className = "calibration-panel is-visible";
      panel.setAttribute("role", "dialog");
      panel.setAttribute("aria-label", "Hero scene calibration");
      panel.innerHTML = [
        "<h3>Scene Calibration</h3>",
        '<p class="calib-note">Fine-tune the shared scene shift. Paste the copied values into :root. Normal visitors never see this panel.</p>',
        '<div class="calib-row"><label for="calSceneY">--scene-y</label><input id="calSceneY" type="range" min="-250" max="150" step="1" value="97"><output id="calSceneYOut" for="calSceneY">97px</output></div>',
        '<div class="calib-row"><label for="calSceneScale">--scene-scale</label><input id="calSceneScale" type="range" min="0.9" max="1.4" step="0.01" value="1"><output id="calSceneScaleOut" for="calSceneScale">1.00</output></div>',
        '<div class="calib-row"><label for="calHands">--hands-overlap</label><input id="calHands" type="range" min="0" max="100" step="1" value="44"><output id="calHandsOut" for="calHands">44px</output></div>',
        '<div class="calib-actions"><button type="button" id="calCopy">Copy values</button></div>',
        '<div class="calib-copied"></div>'
      ].join("");
      document.body.appendChild(panel);

      var root = document.documentElement;
      var controls = [
        { id: "calSceneY", key: "--scene-y", fmt: function (v) { return v + "px"; } },
        { id: "calSceneScale", key: "--scene-scale", fmt: function (v) { return parseFloat(v).toFixed(2); } },
        { id: "calHands", key: "--hands-overlap", fmt: function (v) { return v + "px"; } }
      ];

      function sync() {
        controls.forEach(function (c) {
          var input = panel.querySelector("#" + c.id);
          if (!input) return;
          root.style.setProperty(c.key, c.fmt(input.value));
          var out = panel.querySelector("#" + c.id + "Out");
          if (out) out.textContent = c.fmt(input.value);
        });
      }

      controls.forEach(function (c) {
        var input = panel.querySelector("#" + c.id);
        if (input) input.addEventListener("input", sync);
      });

      var copyBtn = panel.querySelector("#calCopy");
      if (copyBtn) {
        copyBtn.addEventListener("click", function () {
          var sceneY = panel.querySelector("#calSceneY").value;
          var sceneScale = parseFloat(panel.querySelector("#calSceneScale").value).toFixed(2);
          var hands = panel.querySelector("#calHands").value;
          var text = [
            ":root {",
            "  --scene-y: " + sceneY + "px;",
            "  --scene-scale: " + sceneScale + ";",
            "  --hands-overlap: " + hands + "px;",
            "}"
          ].join("\n");
          var done = function () {
            var note = panel.querySelector(".calib-copied");
            if (note) note.textContent = "Copied. Paste into :root.";
          };
          var fallback = function () {
            var ta = document.createElement("textarea");
            ta.value = text;
            ta.setAttribute("readonly", "");
            ta.style.position = "fixed";
            ta.style.opacity = "0";
            document.body.appendChild(ta);
            ta.select();
            try { document.execCommand("copy"); done(); } catch (e) { /* ignore */ }
            document.body.removeChild(ta);
          };
          if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(text).then(done, fallback);
          } else {
            fallback();
          }
        });
      }

      sync();
    } catch (e) {
      console.warn("Calibration init error:", e);
    }
  }

  /* 04 HERO PHOTO DOTS */
  function initHeroPhotoDots() {
    try {
      var dots = Array.prototype.slice.call(document.querySelectorAll("[data-hero-photo]"));
      var stage = document.getElementById("archStage");
      var subject = document.querySelector(".hero-subject--subject");
      var janine = document.querySelector(".hero-subject--janine");
      var photo = document.querySelector(".hero-bg");
      if (!dots.length || !subject || !janine) return;

      // The sea is always the background. The cutout is the foreground on every slide.
      var current = 0;
      var backgroundSrc = "Photos/section1.jpeg?v=11";
      var subjectSources = [
        { src: "Photos/Subject-trim.png?v=7", alt: "Janine leaning on the arch frame" },
        { src: "Photos/Janine-2-trim.png?v=7", alt: "Janine in the garden" },
        { src: "Photos/Janine-3-trim.png?v=7", alt: "Janine by the water" }
      ];
      var trimCache = Object.create(null);
      var switchToken = 0;

      // Crop transparent padding (alpha <= 10) so the visible bottom sits on the frame.
      function trimImage(src, callback) {
        if (trimCache[src]) {
          callback(trimCache[src]);
          return;
        }

        var probe = new Image();
        probe.onload = function () {
          try {
            var w = probe.naturalWidth;
            var h = probe.naturalHeight;
            var canvas = document.createElement("canvas");
            canvas.width = w;
            canvas.height = h;
            var ctx = canvas.getContext("2d", { willReadFrequently: true });
            if (!ctx) {
              trimCache[src] = src;
              callback(src);
              return;
            }

            ctx.drawImage(probe, 0, 0);
            var data = ctx.getImageData(0, 0, w, h).data;
            var minX = w, minY = h, maxX = -1, maxY = -1;

            for (var y = 0; y < h; y++) {
              var row = y * w;
              for (var x = 0; x < w; x++) {
                if (data[(row + x) * 4 + 3] > 10) {
                  if (x < minX) minX = x;
                  if (x > maxX) maxX = x;
                  if (y < minY) minY = y;
                  if (y > maxY) maxY = y;
                }
              }
            }

            if (maxX >= minX && maxY >= minY) {
              var cw = maxX - minX + 1;
              var ch = maxY - minY + 1;
              var out = document.createElement("canvas");
              out.width = cw;
              out.height = ch;
              out.getContext("2d").drawImage(probe, minX, minY, cw, ch, 0, 0, cw, ch);
              var trimmed = out.toDataURL("image/png");
              trimCache[src] = trimmed;
              callback(trimmed);
            } else {
              trimCache[src] = src;
              callback(src);
            }
          } catch (err) {
            // Canvas security/file:// or decoding issue: use the original file.
            trimCache[src] = src;
            callback(src);
          }
        };
        probe.onerror = function () {
          trimCache[src] = src;
          callback(src);
        };
        probe.src = src;
      }

      function setSubject(index, callback) {
        if (!subject || !janine) {
          if (callback) callback();
          return;
        }
        var active = index === 0 ? subject : janine;
        var inactive = index === 0 ? janine : subject;
        var source = subjectSources[index];
        if (!source) {
          if (callback) callback();
          return;
        }
        active.src = source.src;
        active.alt = source.alt;
        active.classList.toggle("slide-1", index === 0);
        active.classList.toggle("slide-2", index === 1);
        active.classList.toggle("slide-3", index === 2);
        active.dataset.slide = String(index);
        inactive.classList.add("is-hidden-slide");
        active.classList.remove("is-hidden-slide");
        active.style.opacity = "1";
        active.style.visibility = "visible";
        if (callback) callback();
      }

      if (stage) stage.classList.add("is-popout");
      if (photo) {
        photo.src = backgroundSrc;
        photo.alt = "";
        photo.style.objectPosition = "center";
      }

      setSubject(0);

      var isTransitioning = false;
      var transitionToken = 0;
      var reduceMotionQuery = window.matchMedia
        ? window.matchMedia("(prefers-reduced-motion: reduce)")
        : null;

      function prefersReducedMotion() {
        return !!(reduceMotionQuery && reduceMotionQuery.matches);
      }

      function slideElement(index) {
        return index === 0 ? subject : janine;
      }

      function updateDots(index) {
        dots.forEach(function (dot, i) {
          var active = i === index;
          dot.classList.toggle("is-active", active);
          dot.setAttribute("aria-pressed", active ? "true" : "false");
        });
      }

      function prepareIncoming(el, index) {
        var source = subjectSources[index];
        if (!source) return false;
        el.src = source.src;
        el.alt = source.alt;
        el.classList.toggle("slide-1", index === 0);
        el.classList.toggle("slide-2", index === 1);
        el.classList.toggle("slide-3", index === 2);
        el.dataset.slide = String(index);
        el.classList.remove("is-hidden-slide", "is-leaving", "is-entering");
        el.style.opacity = "";
        el.style.visibility = "visible";
        el.style.pointerEvents = "";
        el.classList.add("is-entering");
        return true;
      }

      function setFinal(el, index) {
        var source = subjectSources[index];
        if (!source) return;
        el.src = source.src;
        el.alt = source.alt;
        el.classList.toggle("slide-1", index === 0);
        el.classList.toggle("slide-2", index === 1);
        el.classList.toggle("slide-3", index === 2);
        el.dataset.slide = String(index);
        el.classList.remove("is-hidden-slide", "is-leaving", "is-entering");
        el.style.opacity = "1";
        el.style.visibility = "visible";
        el.style.pointerEvents = "";
      }

      function restoreFinalImmediate(el, index) {
        el.style.transition = "none";
        setFinal(el, index);
        el.style.visibility = "visible";
        el.style.opacity = "1";
        el.style.pointerEvents = "";
        // Flush the restored state before re-enabling transitions.
        el.getBoundingClientRect();
        el.style.transition = "";
      }

      function hideCutout(el) {
        if (!el) return;
        el.style.visibility = "hidden";
        el.style.opacity = "0";
      }

      // For 2 <-> 3 the active and incoming cutout are the same Janine layer,
      // so clone that layer for the incoming image while the original steps back.
      function buildIncoming(index, outgoing) {
        var target = slideElement(index);
        if (target !== outgoing) {
          if (!prepareIncoming(target, index)) return null;
          return { el: target, node: null, isClone: false, same: false };
        }

        var clip = outgoing.closest ? outgoing.closest(".hero-subject-clip") : null;
        if (!clip || !clip.parentNode) {
          return { el: outgoing, node: null, isClone: false, same: true };
        }

        var clone = clip.cloneNode(true);
        var cloneImg = clone.querySelector("img.hero-subject");
        if (!cloneImg) return null;
        if (!prepareIncoming(cloneImg, index)) return null;
        clone.setAttribute("aria-hidden", "true");
        var stage = document.getElementById("archStage");
        if (stage) stage.appendChild(clone);
        return { el: cloneImg, node: clone, isClone: true, same: false };
      }

      function setPhoto(index) {
        if (index < 0 || index > dots.length - 1) return;
        if (index === current) return;
        if (isTransitioning) return;

        var from = current;
        var to = index;
        var outgoing = slideElement(from);
        var incomingInfo = buildIncoming(to, outgoing);
        if (!incomingInfo) return;

        if (incomingInfo.same) {
          current = to;
          updateDots(to);
          if (stage) stage.classList.toggle("is-popout", to === 0);
          setFinal(outgoing, to);
          return;
        }

        var incoming = incomingInfo.el;
        var incomingNode = incomingInfo.node;
        var isClone = incomingInfo.isClone;

        if (prefersReducedMotion()) {
          current = to;
          updateDots(to);
          if (stage) stage.classList.toggle("is-popout", to === 0);
          if (isClone) {
            if (incomingNode && incomingNode.parentNode) incomingNode.parentNode.removeChild(incomingNode);
            restoreFinalImmediate(outgoing, to);
          } else {
            setFinal(incoming, to);
            hideCutout(outgoing);
          }
          return;
        }

        isTransitioning = true;
        var token = ++transitionToken;
        current = to;
        updateDots(to);
        if (stage) stage.classList.toggle("is-popout", to === 0);

        // Outgoing: step back, fade, blur.
        outgoing.classList.remove("is-entering");
        outgoing.classList.add("is-leaving");
        outgoing.style.visibility = "visible";
        outgoing.style.opacity = "";
        outgoing.style.pointerEvents = "";

        // Incoming: start below/small/blurred, then rise into its final slide state.
        incoming.classList.remove("is-leaving");
        incoming.classList.add("is-entering");
        incoming.style.visibility = "visible";
        incoming.style.opacity = "";
        incoming.style.pointerEvents = "";
        incoming.style.setProperty("--enter-x", to > from ? "16px" : "-16px");

        // Pink sweep across the arch.
        var frame = document.querySelector(".arch-frame");
        if (frame) {
          frame.classList.add("is-switching");
          window.setTimeout(function () {
            if (token === transitionToken) frame.classList.remove("is-switching");
          }, 800);
        }

        // Old cutout disappears once its 450ms fade is complete.
        window.setTimeout(function () {
          if (token !== transitionToken) return;
          outgoing.style.visibility = "hidden";
          outgoing.style.opacity = "0";
        }, 450);

        // Total transition: 250ms delay + 650ms rise = 900ms.
        window.setTimeout(function () {
          if (token !== transitionToken) return;

          if (isClone) {
            if (incomingNode && incomingNode.parentNode) incomingNode.parentNode.removeChild(incomingNode);
            restoreFinalImmediate(outgoing, to);
          } else {
            setFinal(incoming, to);
            hideCutout(outgoing);
          }

          if (frame) frame.classList.remove("is-switching");
          isTransitioning = false;
        }, 900);
      }

      dots.forEach(function (dot, i) {
        dot.addEventListener("click", function () { setPhoto(i); });
      });
    } catch (e) {
      console.error("Hero photo dots error:", e);
    }
  }

  /* 05 ANCHORS & COPY ADDRESS */
  function initAnchors() {
    try {
      $$('a[href^="#"]').forEach(function (link) {
        if (link.hasAttribute("data-lightbox")) return;

        link.addEventListener("click", function (event) {
          var hash = link.getAttribute("href");
          if (!hash || hash === "#") return;
          var target = document.querySelector(hash);
          if (!target) return;

          event.preventDefault();
          if (lenis) {
            lenis.scrollTo(target, { offset: -60, duration: 1.35 });
          } else {
            var top = target.getBoundingClientRect().top + window.pageYOffset - 60;
            window.scrollTo({ top: top, behavior: reduceMotion ? "auto" : "smooth" });
          }
        });
      });
    } catch (e) {
      console.error("Anchors error:", e);
    }
  }

  function initCopyAddress() {
    try {
      var copyBtn = document.getElementById("copyAddressBtn");
      var copyText = document.getElementById("copyAddressText");

      if (copyBtn && copyText) {
        copyBtn.addEventListener("click", function () {
          var address = "7 Corehouse, Baler, Aurora, Philippines";
          if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(address);
          }
          copyText.textContent = "COPIED ✓";
          window.setTimeout(function () {
            copyText.textContent = "COPY ADDRESS";
          }, 2000);
        });
      }
    } catch (e) {
      console.error("Copy address error:", e);
    }
  }

  /* 06 COURT OF HONOR */
  function renderCourtTab(categoryKey) {
    try {
      var container = document.getElementById("courtPanelContainer");
      if (!container) return;

      var list = COURT_DATA[categoryKey] || [];
      var html = ['<div class="court-roster-grid">'];

      list.forEach(function (item, idx) {
        var numStr = typeof item === 'object' ? item.num : pad(idx + 1, 2);
        var nameStr = typeof item === 'object' ? item.name : item;

        html.push(
          '<div class="court-roster-item" data-reveal>',
            '<span class="court-roster-item__idx mono">' + escapeHTML(numStr) + '</span>',
            '<span class="court-roster-item__name display">' + escapeHTML(nameStr) + '</span>',
          '</div>'
        );
      });

      html.push('</div>');
      container.innerHTML = html.join('');
    } catch (e) {
      console.error("Court tab error:", e);
    }
  }

  function initCourtHonorTabs() {
    try {
      var btns = $$(".court-tab-btn");
      if (!btns.length) return;

      btns.forEach(function (btn) {
        btn.addEventListener("click", function () {
          var tabKey = btn.getAttribute("data-court-tab");
          btns.forEach(function (b) {
            var active = b === btn;
            b.classList.toggle("is-active", active);
            b.setAttribute("aria-selected", active ? "true" : "false");
          });
          renderCourtTab(tabKey);
          if (window.matchMedia("(max-width: 768px)").matches) {
            var rail = btn.closest(".court-honor__tabs");
            if (rail) {
              var target = btn.getBoundingClientRect().left - rail.getBoundingClientRect().left + rail.scrollLeft - (rail.clientWidth - btn.offsetWidth) / 2;
              rail.scrollTo({ left: Math.max(0, target), behavior: "smooth" });
            }
          }
        });
      });

      renderCourtTab("roses");
    } catch (e) {
      console.error("Court tabs init error:", e);
    }
  }

  /* 07 LIGHTBOX */
  var lightboxPhotos = [
    { src: "assets/Photos/web/IMG_3485.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/web/IMG_3503.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/web/IMG_3550.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/web/IMG_3572.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/web/IMG_3611.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/web/IMG_3645.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/web/IMG_3784.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/web/IMG_3806.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/web/IMG_3838.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/web/IMG_3879.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/web/IMG_3904.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/web/IMG_4019.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/web/IMG_3490.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/web/IMG_3510.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/IMG_3509.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/IMG_3535.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/IMG_3938.JPG", caption: "Janine · 2026" },
    { src: "assets/Photos/IMG_3905.JPG", caption: "Janine · 2026" }
  ];;

  var currentLightboxIdx = 0;
  var lastFocusedEl = null;

  function updateLightboxContent(idx) {
    currentLightboxIdx = idx;
    var item = lightboxPhotos[idx];
    var modalImg = document.getElementById("lightboxImg");
    var modalCaption = document.getElementById("lightboxCaption");
    var modalCounter = document.getElementById("lightboxCounter");

    if (modalCaption) modalCaption.textContent = item.caption;
    if (modalCounter) modalCounter.textContent = pad(idx + 1, 2) + " / " + pad(lightboxPhotos.length, 2);

    if (modalImg) {
      modalImg.style.opacity = "0.3";
      modalImg.src = item.src;
      modalImg.onload = function () {
        modalImg.style.opacity = "1";
      };
    }
  }

  function openLightbox(idx, triggerEl) {
    lastFocusedEl = triggerEl || document.activeElement;
    var modal = document.getElementById("lightboxModal");
    if (!modal) return;

    updateLightboxContent(idx);
    modal.hidden = false;
    document.body.style.overflow = "hidden";

    var closeBtn = document.getElementById("lightboxCloseBtn");
    if (closeBtn) closeBtn.focus();
  }

  function closeLightbox() {
    var modal = document.getElementById("lightboxModal");
    if (!modal || modal.hidden) return;

    modal.hidden = true;
    document.body.style.overflow = "";

    if (lastFocusedEl && lastFocusedEl.focus) {
      lastFocusedEl.focus();
    }
  }

  function initLightboxEvents() {
    try {
      var modal = document.getElementById("lightboxModal");
      var overlay = document.getElementById("lightboxOverlay");
      var closeBtn = document.getElementById("lightboxCloseBtn");
      var prevBtn = document.getElementById("lightboxPrevBtn");
      var nextBtn = document.getElementById("lightboxNextBtn");

      if (!modal) return;

      if (overlay) overlay.addEventListener("click", closeLightbox);
      if (closeBtn) closeBtn.addEventListener("click", closeLightbox);

      if (prevBtn) {
        prevBtn.addEventListener("click", function () {
          var prev = (currentLightboxIdx - 1 + lightboxPhotos.length) % lightboxPhotos.length;
          updateLightboxContent(prev);
        });
      }

      if (nextBtn) {
        nextBtn.addEventListener("click", function () {
          var next = (currentLightboxIdx + 1) % lightboxPhotos.length;
          updateLightboxContent(next);
        });
      }

      window.addEventListener("keydown", function (e) {
        if (modal.hidden) return;
        if (e.key === "Escape") closeLightbox();
        if (e.key === "ArrowLeft") {
          var prev = (currentLightboxIdx - 1 + lightboxPhotos.length) % lightboxPhotos.length;
          updateLightboxContent(prev);
        }
        if (e.key === "ArrowRight") {
          var next = (currentLightboxIdx + 1) % lightboxPhotos.length;
          updateLightboxContent(next);
        }
      });

      $$(".polaroid").forEach(function (card) {
        card.addEventListener("click", function () {
          var idx = parseInt(card.getAttribute("data-index") || "0", 10);
          openLightbox(idx, card);
        });

        card.addEventListener("keydown", function (e) {
          if (e.key === "Enter" || e.key === " ") {
            e.preventDefault();
            var idx = parseInt(card.getAttribute("data-index") || "0", 10);
            openLightbox(idx, card);
          }
        });
      });
    } catch (e) {
      console.error("Lightbox error:", e);
    }
  }

  /* 08 RSVP FORM */
  function initRsvp() {
    try {
      var form = document.getElementById("rsvpForm");
      var shell = document.getElementById("passShell");
      var stage = document.getElementById("passStage");
      if (!form || !shell || !stage) return;

      var nameEl = document.getElementById("rsvpName");
      var messageEl = document.getElementById("rsvpMessage");
      var countEl = document.getElementById("messageCount");
      var printBtn = document.getElementById("printPass");
      var editBtn = document.getElementById("editReply");

      if (messageEl && countEl) {
        messageEl.addEventListener("input", function () {
          countEl.textContent = messageEl.value.length + " / 240";
        });
      }

      form.addEventListener("submit", function (event) {
        event.preventDefault();
        var name = nameEl ? nameEl.value.trim() : "";
        if (!name) return;

        var accepts = form.querySelector('input[name="attendance"]:checked');
        var attValue = accepts ? accepts.value : "accepts";

        stage.innerHTML = [
          '<article class="pass">',
            '<div class="pass__top"><span class="pass__brand">JANINE XVIII</span></div>',
            '<h3 class="pass__name">' + escapeHTML(name) + '</h3>',
            '<p class="pass__for mono">' + (attValue === 'accepts' ? 'CONFIRMED GUEST PASS' : 'KEEPSAKE WITH THANKS') + '</p>',
          '</article>'
        ].join('');

        shell.hidden = false;
        form.hidden = true;
      });

      if (printBtn) {
        printBtn.addEventListener("click", function () { window.print(); });
      }

      if (editBtn) {
        editBtn.addEventListener("click", function () {
          shell.hidden = true;
          form.hidden = false;
        });
      }
    } catch (e) {
      console.error("RSVP error:", e);
    }
  }

  /* 09 FOOTER LETTER HOVER */
  function initFooterHover() {
    try {
      var footerWm = document.getElementById("footerWordmarkLtr");
      if (footerWm && finePointer) {
        var ltrs = footerWm.querySelectorAll(".ltr");
        function lightLetter(target) {
          ltrs.forEach(function(l) { l.classList.remove("is-lit"); l.classList.add("is-fading"); });
          if (target && target.classList.contains("ltr")) {
            target.classList.remove("is-fading");
            target.classList.add("is-lit");
          }
        }
        footerWm.addEventListener("mousemove", function(e) {
          var el = document.elementFromPoint(e.clientX, e.clientY);
          if (el && el.classList.contains("ltr")) {
            lightLetter(el);
          }
        });
        footerWm.addEventListener("mouseleave", function() {
          ltrs.forEach(function(l) { l.classList.remove("is-lit"); l.classList.add("is-fading"); });
        });
      }
    } catch (e) {
      console.error("Footer hover error:", e);
    }
  }

  /* 09b FLOWER SOURCING / FADE / FALLBACK */
  function initFlowers() {
    try {
      var items = $$(".flower[data-flower]");
      if (!items.length) return;

      function detectWhiteBackground(img, isLocal) {
        if (!isLocal || !img.complete || !img.naturalWidth) return;
        try {
          var canvas = document.createElement("canvas");
          canvas.width = 160;
          canvas.height = 160;
          var ctx = canvas.getContext("2d", { willReadFrequently: true });
          if (!ctx) return;
          ctx.drawImage(img, 0, 0, 160, 160);
          var pts = [[0, 0], [159, 0], [0, 159], [159, 159], [80, 0], [80, 159], [0, 80], [159, 80]];
          var white = 0;
          pts.forEach(function (p) {
            var d = ctx.getImageData(p[0], p[1], 1, 1).data;
            if (d[3] > 200 && d[0] > 235 && d[1] > 235 && d[2] > 235) white++;
          });
          if (white >= 6) img.classList.add("needs-cutout");
        } catch (e) {
          // Canvas is unavailable (e.g. file:// taint): allow the user to toggle .needs-cutout.
          img.classList.add("needs-cutout");
        }
      }

      function loadOne(img) {
        var entry = FLOWER_CONFIG[img.getAttribute("data-flower")];
        if (!entry) {
          img.style.display = "none";
          return;
        }
        var urls = [entry.src, entry.fallback].filter(Boolean);
        var index = 0;
        var active = false;

        function attempt() {
          if (index >= urls.length) {
            img.style.display = "none";
            return;
          }
          var url = urls[index++];
          var isLocal = url === entry.fallback;
          var preloader = new Image();
          preloader.referrerPolicy = "no-referrer";
          preloader.decoding = "async";
          preloader.onload = function () {
            if (active) return;
            active = true;
            img.dataset.local = isLocal ? "1" : "0";
            img.src = url;
            img.onload = function () {
              img.classList.add("is-ready");
              detectWhiteBackground(img, isLocal);
            };
            img.onerror = function () {
              img.onerror = null;
              attempt();
            };
          };
          preloader.onerror = function () {
            attempt();
          };
          preloader.src = url;
        }

        attempt();
      }

      items.forEach(loadOne);
    } catch (e) {
      console.warn("Flower loader error:", e);
    }
  }

  function initFlowerParallax() {
    try {
      if (reduceMotion) return;
      if (!window.matchMedia("(hover: hover) and (pointer: fine)").matches) return;
      var layers = $$(".flowers--back, .flowers--front");
      if (!layers.length) return;
      var raf = null;
      var tx = 0;
      var ty = 0;

      window.addEventListener("pointermove", function (e) {
        var x = (e.clientX / window.innerWidth - 0.5) * 2;
        var y = (e.clientY / window.innerHeight - 0.5) * 2;
        tx = x * 10;
        ty = y * 10;
        if (raf) return;
        raf = window.requestAnimationFrame(function () {
          layers.forEach(function (layer) {
            layer.style.setProperty("--parallax-x", tx.toFixed(2) + "px");
            layer.style.setProperty("--parallax-y", ty.toFixed(2) + "px");
          });
          raf = null;
        });
      }, { passive: true });
    } catch (e) {
      /* parallax is optional */
    }
  }

  function initHeroParallax() {
    try {
      if (reduceMotion) return;
      if (!window.matchMedia("(hover: hover) and (pointer: fine)").matches) return;
      var bg = document.querySelector(".hero-bg");
      var wrap = document.querySelector(".hero__arch-wrap");
      if (!bg || !wrap) return;

      var targetX = 0;
      var targetY = 0;
      var currentX = 0;
      var currentY = 0;
      var raf = null;

      function apply() {
        currentX += (targetX - currentX) * 0.08;
        currentY += (targetY - currentY) * 0.08;
        if (Math.abs(targetX - currentX) < 0.01) currentX = targetX;
        if (Math.abs(targetY - currentY) < 0.01) currentY = targetY;

        bg.style.setProperty("--parallax-bg-x", (-currentX * 12).toFixed(2) + "px");
        bg.style.setProperty("--parallax-bg-y", (-currentY * 12).toFixed(2) + "px");

        raf = window.requestAnimationFrame(apply);
      }

      wrap.addEventListener("pointermove", function (e) {
        targetX = (e.clientX / window.innerWidth - 0.5) * 2;
        targetY = (e.clientY / window.innerHeight - 0.5) * 2;
        if (!raf) raf = window.requestAnimationFrame(apply);
      }, { passive: true });

      wrap.addEventListener("pointerleave", function () {
        targetX = 0;
        targetY = 0;
        if (!raf) raf = window.requestAnimationFrame(apply);
      }, { passive: true });
    } catch (e) {
      /* parallax is optional */
    }
  }

  /* 09B MEMORIES — TWO CLOTHESLINES (scroll progress; no sticky) */
  function initMemoriesLine() {
    try {
      var section = document.querySelector("#memories");
      var tracks = Array.prototype.slice.call(document.querySelectorAll(".memories .track"));
      if (!section || !tracks.length) return;
      var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      var isMobile = window.matchMedia("(max-width: 768px)").matches;
      var raf = null;

      function measure() {
        tracks.forEach(function (track) {
          track.dataset.maxShift = Math.max(0, track.scrollWidth - window.innerWidth);
        });
      }

      function update() {
        if (reduceMotion) return;
        if (!section) return;
        var rect = section.getBoundingClientRect();
        var p = Math.max(0, Math.min(1, (window.innerHeight - rect.top) / (window.innerHeight + rect.height)));

        if (isMobile) {
          // On phones the rows are horizontally swipeable. Keep the same
          // scroll-linked drift when a row is at its start, but release the
          // transform so the last photo can land fully in view at the row end.
          tracks.forEach(function (track, i) {
            var row = track.closest(".row");
            var max = Math.max(0, track.scrollWidth - window.innerWidth);
            var shift = (row && row.scrollLeft > 0) ? 0 : (i === 0 ? -p * max : -(1 - p) * max);
            track.style.setProperty("transform", "translate3d(" + shift.toFixed(2) + "px, 0, 0)", "important");
          });
          return;
        }

        tracks.forEach(function (track, i) {
          // Row 1: 0 -> -maxShift. Row 2: -maxShift -> 0.
          var max = Math.max(0, track.scrollWidth - window.innerWidth);
          var shift = i === 0 ? -p * max : -(1 - p) * max;
          track.style.setProperty("transform", "translate3d(" + shift.toFixed(2) + "px, 0, 0)", "important");
        });
      }

      function measureUpdate() {
        measure();
        update();
      }

      // Row swipes must release the scroll-linked transform so the last photo
      // can land fully in view; otherwise the track transform pushes it off.
      tracks.forEach(function (track) {
        var row = track.closest(".row");
        if (row) row.addEventListener("scroll", onScroll, { passive: true });
      });

      function onScroll() {
        if (raf) return;
        raf = requestAnimationFrame(function () {
          raf = null;
          update();
        });
      }

      measureUpdate();
      window.addEventListener("scroll", onScroll, { passive: true });
      window.addEventListener("resize", measureUpdate);
      window.addEventListener("load", measureUpdate);

      Array.prototype.forEach.call(document.querySelectorAll(".memories .polaroid img"), function (img) {
        if (!img.complete) img.addEventListener("load", measureUpdate, { once: true });
      });
    } catch (e) {
      console.warn("Memories line error:", e);
    }
  }

/* 10 DESKTOP EXTRAS & ENTRANCE STAGGER */
  function initDesktopExtras() {
    try {
      var desktop = window.matchMedia("(min-width: 901px)").matches;
      var photo = document.querySelector(".location__photo-card");
      var frame = document.querySelector(".location__arch-frame");
      var wrap = document.querySelector(".location__map-wrap");
      var extras = $$(".attire-card__icon, .location__map-label");

      if (desktop) {
        if (!wrap && photo) {
          wrap = document.createElement("div");
          wrap.className = "location__map-wrap";
          photo.appendChild(wrap);
        }
        if (wrap && frame && frame.parentNode !== wrap) wrap.appendChild(frame);
        extras.forEach(function (el) { el.removeAttribute("hidden"); });
      } else {
        if (wrap && frame && frame.parentNode === wrap && photo) photo.appendChild(frame);
        extras.forEach(function (el) { el.setAttribute("hidden", ""); });
      }
    } catch (e) {
      console.error("Desktop extras error:", e);
    }
  }

  function initRevealExtras() {
    try {
      var desktop = window.matchMedia("(min-width: 901px)").matches;
      var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      if (!desktop || reduce || !("IntersectionObserver" in window)) return;

      var items = $$(".palette__intro .attire-card, .palette__swatches .arch-swatch");
      if (!items.length) return;

      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-in-view");
            io.unobserve(entry.target);
          }
        });
      }, { threshold: 0.15, rootMargin: "0px 0px -8% 0px" });

      items.forEach(function (el) { io.observe(el); });
    } catch (e) {
      console.error("Reveal extras error:", e);
    }
  }

/* 11 BOOT & INITIALIZATION */
  function boot() {
    try {
      window.__janineBooted = true;
      body.classList.add("is-ready");
      initPreloaderAndGate();
      initCountdown();
      initHeaderAndReveals();
      initHeroParallax();
      initAnchors();
      initCopyAddress();
      initDesktopExtras();
      initRevealExtras();
      var desktopQuery = window.matchMedia("(min-width: 901px)");
      if (desktopQuery.addEventListener) {
        desktopQuery.addEventListener("change", function () {
          initDesktopExtras();
          initRevealExtras();
        });
      } else if (desktopQuery.addListener) {
        desktopQuery.addListener(function () {
          initDesktopExtras();
          initRevealExtras();
        });
      }
      initCourtHonorTabs();
      initHeroPhotoDots();
      initCalibration();
      initFlowers();
      initFlowerParallax();
      initLightboxEvents();
      initMemoriesLine();
      initFooterHover();
      initRsvp();
    } catch (e) {
      console.error("Boot error:", e);
      body.classList.remove("is-locked");
      body.classList.add("is-ready");
      $$(".reveal, [data-reveal]").forEach(function(el) { el.classList.add("in-view"); });
      $$(".palette__intro .attire-card, .palette__swatches .arch-swatch").forEach(function(el) { el.classList.add("is-in-view"); });
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
