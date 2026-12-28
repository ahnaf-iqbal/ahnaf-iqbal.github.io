/**
 * Client-side animations for static-export compatibility:
 * 1. Hero per-character vertical mask-slide changing text
 * 2. About 3D rotating 4-photo orbit carousel
 * 3. Projects scroll-driven sticky stacking deck recession
 */
(function () {
  const prefersReduced =
    window.matchMedia &&
    window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function initRotatingText() {
    document.querySelectorAll("[data-rotating-text]").forEach((root) => {
      if (root.dataset.bound === "1") return;
      root.dataset.bound = "1";

      const phrases = Array.from(root.querySelectorAll(".rot-phrase"));
      if (phrases.length < 2) return;

      const indicatorWrap = root.closest("section")?.querySelector("[data-rot-indicator]");
      const counterEl = indicatorWrap?.querySelector("[data-rot-counter]");
      const dashes = indicatorWrap
        ? Array.from(indicatorWrap.querySelectorAll("[data-rot-dash]"))
        : [];

      let current = 0;

      const renderState = (activeIdx, exitingIdx) => {
        phrases.forEach((p, idx) => {
          p.classList.remove("is-active", "is-exiting");
          if (idx === activeIdx) p.classList.add("is-active");
          else if (idx === exitingIdx) p.classList.add("is-exiting");
        });
        if (counterEl) {
          counterEl.textContent = String(activeIdx + 1).padStart(2, "0");
        }
        dashes.forEach((d, idx) => {
          d.classList.toggle("is-active", idx === activeIdx);
        });
      };

      renderState(0, -1);
      if (prefersReduced) return;

      setInterval(() => {
        const prev = current;
        current = (current + 1) % phrases.length;
        renderState(current, prev);
      }, 3200);
    });
  }

  function initPhotoOrbit() {
    document.querySelectorAll("[data-photo-orbit]").forEach((stage) => {
      if (stage.dataset.bound === "1") return;
      stage.dataset.bound = "1";

      const cards = Array.from(stage.querySelectorAll(".photo-orbit-card"));
      if (cards.length < 2) return;

      const wrap = stage.closest("[data-orbit-wrap]") || stage.parentElement;
      const counterEl = wrap?.querySelector("[data-orbit-counter]");
      const captionEl = wrap?.querySelector("[data-orbit-caption]");

      let step = 0;
      let paused = false;

      const applySlots = () => {
        const n = cards.length;
        cards.forEach((card, idx) => {
          const rel = (idx - step + n) % n;
          let slot = 2;
          if (rel === 0) slot = 0;
          else if (rel === 1) slot = 3;
          else if (rel === n - 1) slot = 1;
          card.setAttribute("data-slot", String(slot));
        });
        const activeCard = cards[step];
        if (counterEl && activeCard) {
          counterEl.textContent = `${String(step + 1).padStart(2, "0")} / ${String(n).padStart(2, "0")}`;
        }
        if (captionEl && activeCard) {
          captionEl.textContent = activeCard.getAttribute("data-title") || "";
        }
      };

      applySlots();

      let timer = null;
      const go = (delta) => {
        step = (step + delta + cards.length) % cards.length;
        applySlots();
      };
      const restartTimer = () => {
        if (prefersReduced) return;
        if (timer) window.clearInterval(timer);
        timer = window.setInterval(() => {
          if (!paused && !document.hidden) go(1);
        }, 2500);
      };

      // Native finger-swipe: swipe left = next photo, swipe right = previous photo
      let touchX = 0;
      let touchY = 0;
      let touchActive = false;
      let suppressClick = false;
      stage.addEventListener(
        "touchstart",
        (e) => {
          if (!e.touches || e.touches.length !== 1) return;
          touchActive = true;
          touchX = e.touches[0].clientX;
          touchY = e.touches[0].clientY;
          paused = true;
        },
        { passive: true }
      );
      stage.addEventListener(
        "touchend",
        (e) => {
          if (!touchActive) return;
          touchActive = false;
          paused = false;
          const t = e.changedTouches && e.changedTouches[0];
          if (!t) return;
          const dx = t.clientX - touchX;
          const dy = t.clientY - touchY;
          if (Math.abs(dx) > 36 && Math.abs(dx) > Math.abs(dy) * 1.2) {
            suppressClick = true;
            window.setTimeout(() => {
              suppressClick = false;
            }, 400);
            go(dx < 0 ? 1 : -1);
            restartTimer();
          }
        },
        { passive: true }
      );
      stage.addEventListener(
        "touchcancel",
        () => {
          touchActive = false;
          paused = false;
        },
        { passive: true }
      );

      // Tap / click advances and resets the auto-rotate timer (no double-jumps)
      stage.addEventListener("click", () => {
        if (suppressClick) return;
        go(1);
        restartTimer();
      });

      if (!prefersReduced) {
        stage.addEventListener("mouseenter", () => {
          paused = true;
        });
        stage.addEventListener("mouseleave", () => {
          paused = false;
        });
        restartTimer();
      }
    });
  }

  function initStickyDeck() {
    document.querySelectorAll("[data-sticky-deck]").forEach((deck) => {
      if (deck.dataset.bound === "1") return;
      deck.dataset.bound = "1";

      const section = deck.closest("section") || document;
      const pills = Array.from(section.querySelectorAll(".jump-pill"));
      const toggleBtn = section.querySelector('[data-proj-toggle="1"]');
      const toggleLabel = section.querySelector('[data-proj-toggle-label="1"]');
      const extraCards = Array.from(deck.querySelectorAll('[data-proj-extra="1"]'));
      let isExpanded = false;
      let rafId = null;

      const scheduleUpdate = () => {
        if (rafId === null) {
          rafId = window.requestAnimationFrame(updateDeck);
        }
      };

      const setExpanded = (expand) => {
        isExpanded = Boolean(expand);
        extraCards.forEach((c) => c.classList.toggle("is-collapsed", !isExpanded));
        if (toggleBtn) {
          toggleBtn.classList.toggle("is-expanded", isExpanded);
          toggleBtn.setAttribute("aria-expanded", isExpanded ? "true" : "false");
        }
        if (toggleLabel) {
          toggleLabel.textContent = isExpanded ? "Show fewer projects" : "See more projects";
        }
        window.requestAnimationFrame(() => {
          window.dispatchEvent(new Event("resize"));
          scheduleUpdate();
        });
      };

      if (toggleBtn) {
        toggleBtn.addEventListener("click", () => {
          const nextExpanded = !isExpanded;
          const btnTopBefore = toggleBtn.getBoundingClientRect().top;
          setExpanded(nextExpanded);
          if (!nextExpanded) {
            const btnTopAfter = toggleBtn.getBoundingClientRect().top;
            const delta = btnTopAfter - btnTopBefore;
            if (Math.abs(delta) > 1) {
              window.scrollTo({
                top: Math.max(0, window.scrollY + delta),
                behavior: "instant",
              });
            }
            updateDeck();
          }
        });
      }

      const updateDeck = () => {
        rafId = null;
        const cards = Array.from(deck.querySelectorAll("[data-sticky-card]:not(.is-collapsed)"));
        if (!cards.length) return;

        const isDesktop = window.innerWidth >= 768 && !prefersReduced;
        const isLight = Boolean(document.querySelector(".canvas-light"));
        let activeIdx = 0;

        if (!isDesktop) {
          cards.forEach((card) => {
            card.style.transform = "";
            card.style.filter = "";
          });
          return;
        }

        const rects = cards.map((card) => card.getBoundingClientRect());
        cards.forEach((card, i) => {
          const stickyTop = 84 + i * 8;
          if (rects[i].top <= stickyTop + 48) {
            activeIdx = i;
          }

          let depth = 0;
          for (let j = i + 1; j < cards.length; j += 1) {
            const nextStickyTop = 84 + j * 8;
            const approachStart = nextStickyTop + 260;
            const progress = Math.min(
              1,
              Math.max(0, (approachStart - rects[j].top) / 260)
            );
            depth += progress;
          }

          depth = Math.min(depth, 3);
          const scale = Math.max(0.84, 1 - depth * 0.055);
          const brightness = isLight
            ? Math.max(0.86, 1 - depth * 0.055)
            : Math.max(0.52, 1 - depth * 0.22);

          card.style.transform = `scale(${scale.toFixed(4)})`;
          card.style.filter = `brightness(${brightness.toFixed(3)})`;
        });

        pills.forEach((pill, idx) => {
          const active = idx === activeIdx;
          pill.classList.toggle("is-active", active);
          const accent = pill.getAttribute("data-pill-accent");
          if (active && accent) {
            pill.style.borderColor = accent;
            pill.style.color = accent;
            pill.style.backgroundColor = `${accent}16`;
          } else {
            pill.style.borderColor = "";
            pill.style.color = "";
            pill.style.backgroundColor = "";
          }
        });
      };

      // Handle jump-pill clicks reliably even when sticky cards are pinned or collapsed
      pills.forEach((pill, idx) => {
        pill.addEventListener("click", (e) => {
          const allCards = Array.from(deck.querySelectorAll("[data-sticky-card]"));
          const target = allCards[idx];
          if (!target) return;
          e.preventDefault();

          const needsExpand = target.classList.contains("is-collapsed");
          if (needsExpand) {
            setExpanded(true);
          }

          const doScroll = () => {
            const deckRect = deck.getBoundingClientRect();
            const deckTopDoc = window.scrollY + deckRect.top;
            let naturalTop = deckTopDoc;
            const gap = window.innerWidth >= 768 ? 140 : 20;
            for (let k = 0; k < idx; k += 1) {
              naturalTop += allCards[k].offsetHeight + gap;
            }
            const stickyOffset = window.innerWidth >= 768 ? 84 + idx * 8 : 88;
            window.scrollTo({
              top: Math.max(0, naturalTop - stickyOffset),
              behavior: prefersReduced ? "auto" : "smooth",
            });
          };

          if (needsExpand) {
            window.requestAnimationFrame(() => window.requestAnimationFrame(doScroll));
          } else {
            doScroll();
          }
        });
      });

      // Auto-expand if user arrives directly via #project-09..#project-11 hash
      const checkProjectHash = () => {
        const h = window.location.hash;
        if (h === "#project-09" || h === "#project-10" || h === "#project-11") {
          setExpanded(true);
        }
      };
      checkProjectHash();
      window.addEventListener("hashchange", checkProjectHash);

      window.addEventListener("scroll", scheduleUpdate, { passive: true });
      window.addEventListener("resize", scheduleUpdate, { passive: true });
      scheduleUpdate();
    });
  }

  function initExtracurricularHighlight() {
    document.querySelectorAll('[data-ec-section="1"]').forEach((section) => {
      if (section.dataset.ecReady === "1") return;
      section.dataset.ecReady = "1";

      const previewBox = section.querySelector('[data-ec-preview-box="1"]');
      const previewImg = section.querySelector('[data-ec-preview-img="1"]');
      const previewTitle = section.querySelector('[data-ec-preview-title="1"]');
      const previewCaption = section.querySelector('[data-ec-preview-caption="1"]');
      const slidePrev = section.querySelector('[data-ec-slide-prev="1"]');
      const slideNext = section.querySelector('[data-ec-slide-next="1"]');
      const slideCounter = section.querySelector('[data-ec-slide-counter="1"]');
      const slideControls = section.querySelector('[data-ec-slide-controls="1"]');
      const cards = Array.from(section.querySelectorAll("[data-ec-card]"));
      const rows = Array.from(section.querySelectorAll("[data-ec-row]"));
      const tabs = Array.from(section.querySelectorAll("[data-ec-tab]"));
      const slideEls = Array.from(section.querySelectorAll('[data-ec-slide="1"]'));
      if (!previewImg || !previewTitle || !cards.length) return;

      // Group slides by role index
      const roleSlides = {};
      slideEls.forEach((el) => {
        const rIdx = Number(el.getAttribute("data-ec-role-idx") || "0");
        if (!roleSlides[rIdx]) roleSlides[rIdx] = [];
        roleSlides[rIdx].push({
          src: el.getAttribute("data-src") || "",
          title: el.getAttribute("data-title") || "",
          caption: el.getAttribute("data-caption") || "",
        });
      });

      let activeRole = 0;
      let activeSlide = 0;
      let paused = false;

      const renderSlide = () => {
        const slides = roleSlides[activeRole] || [];
        if (!slides.length) return;
        activeSlide = (activeSlide + slides.length) % slides.length;
        const s = slides[activeSlide];
        if (s.src && previewImg.getAttribute("src") !== s.src) {
          previewImg.setAttribute("src", s.src);
        }
        previewImg.setAttribute("alt", s.title || "");
        previewImg.setAttribute("data-cert-src", s.src || "");
        previewImg.setAttribute("data-cert-title", s.title || "");
        previewImg.setAttribute("data-cert-issuer", s.caption || "");
        if (previewTitle) previewTitle.textContent = s.title || "";
        if (previewCaption) previewCaption.textContent = s.caption || "";
        if (slideCounter) slideCounter.textContent = `${activeSlide + 1} / ${slides.length}`;
      };

      const setActive = (idx) => {
        const card = cards[idx];
        if (!card) return;
        const changedRole = activeRole !== idx;
        activeRole = idx;
        if (changedRole) activeSlide = 0;
        cards.forEach((c, i) => c.classList.toggle("is-active", i === idx));
        rows.forEach((r, i) => r.classList.toggle("is-active", i === idx));
        tabs.forEach((t, i) => t.classList.toggle("is-active", i === idx));
        renderSlide();
      };

      const totalRoles = cards.length;

      const stepSlide = (delta) => {
        const slides = roleSlides[activeRole] || [];
        if (!slides.length) return;
        const nextSlide = activeSlide + delta;
        if (nextSlide >= slides.length) {
          // Finished all photos in current role -> advance to next role (wrapping cleanly)
          const nextRole = (activeRole + 1) % totalRoles;
          activeRole = nextRole;
          activeSlide = 0;
          cards.forEach((c, i) => c.classList.toggle("is-active", i === activeRole));
          rows.forEach((r, i) => r.classList.toggle("is-active", i === activeRole));
          tabs.forEach((t, i) => t.classList.toggle("is-active", i === activeRole));
          renderSlide();
        } else if (nextSlide < 0) {
          // Stepped back before first photo -> jump to last photo of previous role
          const prevRole = (activeRole - 1 + totalRoles) % totalRoles;
          const prevSlides = roleSlides[prevRole] || [];
          activeRole = prevRole;
          activeSlide = Math.max(0, prevSlides.length - 1);
          cards.forEach((c, i) => c.classList.toggle("is-active", i === activeRole));
          rows.forEach((r, i) => r.classList.toggle("is-active", i === activeRole));
          tabs.forEach((t, i) => t.classList.toggle("is-active", i === activeRole));
          renderSlide();
        } else {
          activeSlide = nextSlide;
          renderSlide();
        }
      };

      if (slidePrev) {
        slidePrev.addEventListener("click", (e) => {
          e.stopPropagation();
          stepSlide(-1);
        });
      }
      if (slideNext) {
        slideNext.addEventListener("click", (e) => {
          e.stopPropagation();
          stepSlide(1);
        });
      }

      cards.forEach((card, idx) => {
        card.addEventListener("mouseenter", () => {
          paused = true;
          setActive(idx);
        });
        card.addEventListener("mouseleave", () => {
          paused = false;
        });
        card.addEventListener("click", () => setActive(idx));
      });

      tabs.forEach((tab, idx) => {
        tab.addEventListener("click", () => setActive(idx));
      });

      if (previewBox) {
        previewBox.addEventListener("mouseenter", () => { paused = true; });
        previewBox.addEventListener("mouseleave", () => { paused = false; });
      }

      if (!prefersReduced) {
        window.setInterval(() => {
          if (!paused) {
            stepSlide(1);
          }
        }, 3800);
      }

      const toggleBtn = section.querySelector('[data-ec-toggle="1"]');
      const toggleLabel = section.querySelector('[data-ec-toggle-label="1"]');
      const toggleHint = section.querySelector('[data-ec-toggle-hint="1"]');
      const extraRows = Array.from(section.querySelectorAll('[data-ec-extra="1"]'));

      if (toggleBtn && extraRows.length) {
        let expanded = false;
        toggleBtn.addEventListener("click", () => {
          expanded = !expanded;
          extraRows.forEach((row) => row.classList.toggle("is-collapsed", !expanded));
          toggleBtn.classList.toggle("is-expanded", expanded);
          toggleBtn.setAttribute("aria-expanded", expanded ? "true" : "false");
          if (toggleLabel) {
            toggleLabel.textContent = expanded
              ? "Show less"
              : `Show more (+${extraRows.length} older roles)`;
          }
          if (toggleHint) {
            toggleHint.style.display = expanded ? "none" : "block";
          }
        });
      }

      setActive(0);
    });
  }

  function initEducationToggle() {
    document.querySelectorAll('[data-edu-section="1"]').forEach((section) => {
      if (section.dataset.eduReady === "1") return;
      section.dataset.eduReady = "1";

      const toggleBtn = section.querySelector('[data-edu-toggle="1"]');
      const toggleLabel = section.querySelector('[data-edu-toggle-label="1"]');
      const toggleHint = section.querySelector('[data-edu-toggle-hint="1"]');
      const extraRow = section.querySelector('[data-edu-extra="1"]');
      if (!toggleBtn || !extraRow) return;

      let expanded = false;
      toggleBtn.addEventListener("click", () => {
        expanded = !expanded;
        extraRow.classList.toggle("is-collapsed", !expanded);
        toggleBtn.classList.toggle("is-expanded", expanded);
        toggleBtn.setAttribute("aria-expanded", expanded ? "true" : "false");
        if (toggleLabel) {
          toggleLabel.textContent = expanded
            ? "Show less"
            : "Show earlier milestones (JSC & PSC)";
        }
        if (toggleHint) {
          toggleHint.style.display = expanded ? "none" : "block";
        }
      });
    });
  }

  function initCertifications() {
    document.querySelectorAll('[data-cert-section="1"]').forEach((section) => {
      if (section.dataset.certReady === "1") return;
      section.dataset.certReady = "1";

      const tabs = Array.from(section.querySelectorAll("[data-cert-tab]"));
      const cards = Array.from(section.querySelectorAll("[data-cert-cat]"));

      const setCategory = (catId) => {
        tabs.forEach((tab) => {
          const active = tab.getAttribute("data-cert-tab") === catId;
          tab.classList.toggle("is-active", active);
          tab.setAttribute("aria-pressed", active ? "true" : "false");
        });
        cards.forEach((card) => {
          const match = card.getAttribute("data-cert-cat") === catId;
          card.classList.toggle("is-collapsed", !match);
        });
      };

      tabs.forEach((tab) => {
        tab.addEventListener("click", () => {
          const catId = tab.getAttribute("data-cert-tab");
          if (catId) setCategory(catId);
        });
      });

      const lightbox = section.querySelector('[data-cert-lightbox="1"]');
      const modalImg = section.querySelector('[data-cert-modal-img="1"]');
      const modalTitle = section.querySelector('[data-cert-modal-title="1"]');
      const modalIssuer = section.querySelector('[data-cert-modal-issuer="1"]');
      const closeBtn = section.querySelector('[data-cert-modal-close="1"]');
      if (!lightbox || !modalImg) return;

      const openModal = (trigger) => {
        const src = trigger.getAttribute("data-cert-src") || "";
        const title = trigger.getAttribute("data-cert-title") || "";
        const issuer = trigger.getAttribute("data-cert-issuer") || "";
        modalImg.setAttribute("src", src);
        modalImg.setAttribute("alt", title);
        if (modalTitle) modalTitle.textContent = title;
        if (modalIssuer) modalIssuer.textContent = issuer;
        lightbox.classList.add("is-open");
        lightbox.setAttribute("aria-hidden", "false");
        document.body.style.overflow = "hidden";
      };

      const closeModal = () => {
        lightbox.classList.remove("is-open");
        lightbox.setAttribute("aria-hidden", "true");
        document.body.style.overflow = "";
      };

      // Bind every trigger across the entire page (Experience + Certifications)
      document.querySelectorAll('[data-cert-trigger="1"]').forEach((trigger) => {
        if (trigger.dataset.certTriggerReady === "1") return;
        trigger.dataset.certTriggerReady = "1";
        trigger.addEventListener("click", () => openModal(trigger));
        trigger.addEventListener("keydown", (e) => {
          if (e.key === "Enter" || e.key === " ") {
            e.preventDefault();
            openModal(trigger);
          }
        });
      });

      if (closeBtn) {
        closeBtn.addEventListener("click", closeModal);
      }

      lightbox.addEventListener("click", (e) => {
        if (e.target === lightbox) closeModal();
      });

      document.addEventListener("keydown", (e) => {
        if (e.key === "Escape" && lightbox.classList.contains("is-open")) {
          closeModal();
        }
      });
    });
  }

  function initPhotographyCarousel() {
    document.querySelectorAll('[data-pg-carousel="1"]').forEach((box) => {
      if (box.dataset.pgReady === "1") return;
      box.dataset.pgReady = "1";

      const img = box.querySelector('[data-pg-img="1"]');
      const titleEl = box.querySelector('[data-pg-title="1"]');
      const capEl = box.querySelector('[data-pg-caption="1"]');
      const counterEl = box.querySelector('[data-pg-counter="1"]');
      const prevBtn = box.querySelector('[data-pg-prev="1"]');
      const nextBtn = box.querySelector('[data-pg-next="1"]');
      const dots = Array.from(box.querySelectorAll("[data-pg-dot]"));
      const items = Array.from(box.querySelectorAll("[data-pg-item]")).map((el) => ({
        src: el.getAttribute("data-src") || "",
        title: el.getAttribute("data-title") || "",
        caption: el.getAttribute("data-caption") || "",
      }));
      if (!img || !items.length) return;

      let cur = 0;
      let paused = false;

      const show = (nextIdx) => {
        cur = (nextIdx + items.length) % items.length;
        const it = items[cur];
        img.setAttribute("src", it.src);
        img.setAttribute("alt", it.title);
        img.setAttribute("data-cert-src", it.src);
        img.setAttribute("data-cert-title", it.title);
        img.setAttribute("data-cert-issuer", it.caption);
        if (titleEl) titleEl.textContent = it.title;
        if (capEl) capEl.textContent = it.caption;
        if (counterEl) {
          counterEl.textContent = `${String(cur + 1).padStart(2, "0")} / ${String(items.length).padStart(2, "0")}`;
        }
        dots.forEach((d, i) => d.classList.toggle("is-active", i === cur));
      };

      if (prevBtn) prevBtn.addEventListener("click", (e) => { e.stopPropagation(); show(cur - 1); });
      if (nextBtn) nextBtn.addEventListener("click", (e) => { e.stopPropagation(); show(cur + 1); });
      dots.forEach((d, i) => d.addEventListener("click", () => show(i)));

      box.addEventListener("mouseenter", () => { paused = true; });
      box.addEventListener("mouseleave", () => { paused = false; });

      if (!prefersReduced) {
        window.setInterval(() => {
          if (!paused) show(cur + 1);
        }, 4600);
      }
    });
  }

  function initPlayingSlider() {
    document.querySelectorAll('[data-play-slider="1"]').forEach((slider) => {
      if (slider.dataset.playReady === "1") return;
      slider.dataset.playReady = "1";

      const track = slider.querySelector('[data-play-track="1"]');
      const dots = Array.from(slider.querySelectorAll("[data-play-dot]"));
      if (!track || dots.length < 2) return;

      let idx = 0;
      let paused = false;
      const total = dots.length;

      const goTo = (nextIdx) => {
        idx = (nextIdx + total) % total;
        track.style.transform = `translateX(-${(idx * 100) / total}%)`;
        dots.forEach((d, i) => d.classList.toggle("is-active", i === idx));
      };

      dots.forEach((d, i) => d.addEventListener("click", () => goTo(i)));
      slider.addEventListener("mouseenter", () => { paused = true; });
      slider.addEventListener("mouseleave", () => { paused = false; });

      if (!prefersReduced) {
        window.setInterval(() => {
          if (!paused) goTo(idx + 1);
        }, 3600);
      }
    });
  }

  function initBeyondWorkToggle() {
    document.querySelectorAll('[data-bw-section="1"]').forEach((section) => {
      if (section.dataset.bwReady === "1") return;
      section.dataset.bwReady = "1";

      const toggleBtn = section.querySelector('[data-bw-toggle="1"]');
      const toggleLabel = section.querySelector('[data-bw-toggle-label="1"]');
      const toggleHint = section.querySelector('[data-bw-toggle-hint="1"]');
      const extraGroup = section.querySelector('[data-bw-extra="1"]');
      if (!toggleBtn || !extraGroup) return;

      let expanded = false;
      const setExpanded = (state) => {
        expanded = state;
        extraGroup.classList.toggle("is-collapsed", !expanded);
        toggleBtn.classList.toggle("is-expanded", expanded);
        toggleBtn.setAttribute("aria-expanded", expanded ? "true" : "false");
        if (toggleLabel) {
          toggleLabel.textContent = expanded
            ? "Show less"
            : "See more (Music, TV Series, Games & Anime)";
        }
        if (toggleHint) {
          toggleHint.style.display = expanded ? "none" : "block";
        }
      };

      toggleBtn.addEventListener("click", () => setExpanded(!expanded));

      // Clicking 02 Music or 03 TV Series jump pills expands first then scrolls
      section.querySelectorAll("[data-bw-jump]").forEach((pill) => {
        pill.addEventListener("click", (e) => {
          const targetId = pill.getAttribute("data-bw-jump");
          if (!expanded) {
            e.preventDefault();
            setExpanded(true);
            window.requestAnimationFrame(() => {
              const target = targetId ? document.getElementById(targetId) : null;
              if (target) {
                target.scrollIntoView({ behavior: prefersReduced ? "auto" : "smooth" });
              }
            });
          }
        });
      });

      // Auto-expand if user arrives via #music or #entertainment hash
      if (window.location.hash === "#music" || window.location.hash === "#entertainment") {
        setExpanded(true);
      }
    });
  }

  function initCaseStudyModals() {
    document.querySelectorAll("[data-case-trigger]").forEach((btn) => {
      if (btn.dataset.caseTriggerReady === "1") return;
      btn.dataset.caseTriggerReady = "1";

      btn.addEventListener("click", () => {
        const id = btn.getAttribute("data-case-trigger");
        if (!id) return;
        const modal = document.querySelector(`[data-case-modal="${id}"]`);
        if (!modal) return;
        modal.classList.add("is-open");
        modal.setAttribute("aria-hidden", "false");
        document.body.style.overflow = "hidden";
      });
    });

    document.querySelectorAll("[data-case-modal]").forEach((modal) => {
      if (modal.dataset.caseModalReady === "1") return;
      modal.dataset.caseModalReady = "1";

      const closeModal = () => {
        modal.classList.remove("is-open");
        modal.setAttribute("aria-hidden", "true");
        document.body.style.overflow = "";
      };

      const closeBtn = modal.querySelector("[data-case-close]");
      if (closeBtn) closeBtn.addEventListener("click", closeModal);
      modal.addEventListener("click", (e) => {
        if (e.target === modal) closeModal();
      });
      document.addEventListener("keydown", (e) => {
        if (e.key === "Escape" && modal.classList.contains("is-open")) {
          closeModal();
        }
      });
    });
  }

  function initShelfScanner() {
    document.querySelectorAll('[data-shelf-scanner="1"]').forEach((scanner) => {
      if (scanner.dataset.shelfReady === "1") return;
      scanner.dataset.shelfReady = "1";

      const tabs = Array.from(scanner.querySelectorAll("[data-shelf-tab]"));
      const slides = Array.from(scanner.querySelectorAll("[data-shelf-slide]"));
      if (!tabs.length || !slides.length) return;

      let cur = 0;
      let paused = false;

      const setSlide = (idx) => {
        cur = (idx + slides.length) % slides.length;
        tabs.forEach((t, i) => t.classList.toggle("is-active", i === cur));
        slides.forEach((s, i) => s.classList.toggle("is-active", i === cur));
      };

      tabs.forEach((t, i) => t.addEventListener("click", () => setSlide(i)));
      scanner.addEventListener("mouseenter", () => { paused = true; });
      scanner.addEventListener("mouseleave", () => { paused = false; });

      if (!prefersReduced) {
        window.setInterval(() => {
          if (!paused) setSlide(cur + 1);
        }, 5200);
      }
    });
  }

  function initContactForm() {
    document.querySelectorAll('[data-contact-form="1"]').forEach((form) => {
      if (form.dataset.contactReady === "1") return;
      form.dataset.contactReady = "1";

      const feedback = form.querySelector('[data-contact-feedback="1"]');
      const submitBtn = form.querySelector('[data-contact-submit="1"]');
      const endpoint = (form.dataset.contactEndpoint || "").trim();
      const targetEmail = (form.dataset.contactEmail || "ahnafiqbal15@gmail.com").trim();

      const showFeedback = (msg, isError) => {
        if (!feedback) return;
        feedback.textContent = msg;
        feedback.style.display = "block";
        feedback.style.color = isError ? "#f87171" : "";
      };

      form.addEventListener("submit", async (e) => {
        e.preventDefault();
        const fd = new FormData(form);
        const name = String(fd.get("name") || "").trim();
        const email = String(fd.get("email") || "").trim();
        const subject = String(fd.get("subject") || "").trim();
        const message = String(fd.get("message") || "").trim();

        if (!name || !email || !subject || !message) {
          showFeedback("Please fill out all fields before sending.", true);
          return;
        }

        if (endpoint) {
          if (submitBtn) submitBtn.disabled = true;
          showFeedback("Sending your message...", false);
          fd.set("_subject", `[Portfolio] ${subject}`);
          try {
            const res = await fetch(endpoint, {
              method: "POST",
              body: fd,
              headers: { Accept: "application/json" },
            });
            if (res.ok) {
              showFeedback("Message received — thank you! I will get back to you soon.", false);
              form.reset();
            } else {
              throw new Error("Non-OK response");
            }
          } catch (_err) {
            const body = `From: ${name} (${email})\n\n${message}`;
            window.location.href = `mailto:${targetEmail}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
            showFeedback("Opening your email client as a fallback.", false);
          } finally {
            if (submitBtn) submitBtn.disabled = false;
          }
          return;
        }

        const body = `Hi Ahnaf,\n\n${message}\n\n— ${name}\n${email}`;
        const mailtoUrl = `mailto:${targetEmail}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
        window.location.href = mailtoUrl;
        showFeedback("Opening your email client with this message — ready to send.", false);
      });
    });
  }

  function initFooterEnhancements() {
    // 1. Live Dhaka local time (Asia/Dhaka, GMT+6)
    document.querySelectorAll('[data-dhaka-clock="1"]').forEach((el) => {
      if (el.dataset.clockReady === "1") return;
      el.dataset.clockReady = "1";

      const updateClock = () => {
        try {
          const now = new Date();
          const formatted = new Intl.DateTimeFormat("en-US", {
            timeZone: "Asia/Dhaka",
            hour: "numeric",
            minute: "2-digit",
            hour12: true,
          }).format(now);
          el.textContent = `${formatted} GMT+6`;
        } catch (_err) {
          el.textContent = "Dhaka · GMT+6";
        }
      };

      updateClock();
      window.setInterval(updateClock, 15000);
    });

    // 2. Delicate animated constellation mesh canvas
    document.querySelectorAll('[data-footer-mesh="1"]').forEach((canvas) => {
      if (canvas.dataset.meshReady === "1") return;
      canvas.dataset.meshReady = "1";

      const ctx = canvas.getContext("2d");
      if (!ctx) return;

      let w = 0;
      let h = 0;
      let dpr = 1;
      const nodes = [];
      const NODE_COUNT = 26;

      const resize = () => {
        const rect = canvas.getBoundingClientRect();
        w = Math.max(300, Math.round(rect.width));
        h = Math.max(240, Math.round(rect.height));
        dpr = Math.min(window.devicePixelRatio || 1, 2);
        canvas.width = w * dpr;
        canvas.height = h * dpr;
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      };

      resize();
      window.addEventListener("resize", resize);

      for (let i = 0; i < NODE_COUNT; i++) {
        nodes.push({
          x: Math.random() * w,
          y: Math.random() * h,
          vx: (Math.random() - 0.5) * 0.22,
          vy: (Math.random() - 0.5) * 0.22,
          r: i % 5 === 0 ? 2.4 : 1.35,
          glow: i % 5 === 0,
        });
      }

      const draw = () => {
        ctx.clearRect(0, 0, w, h);
        const lineRgb = "148, 184, 174";
        const dotRgb = "138, 150, 147";
        const glowRgb = "139, 176, 166";
        const maxDist = 156;

        for (let i = 0; i < nodes.length; i++) {
          const a = nodes[i];
          if (!prefersReduced) {
            a.x += a.vx;
            a.y += a.vy;
            if (a.x < -10) a.x = w + 10;
            if (a.x > w + 10) a.x = -10;
            if (a.y < -10) a.y = h + 10;
            if (a.y > h + 10) a.y = -10;
          }

          for (let j = i + 1; j < nodes.length; j++) {
            const b = nodes[j];
            const dx = a.x - b.x;
            const dy = a.y - b.y;
            const dist = Math.hypot(dx, dy);
            if (dist < maxDist) {
              const alpha = (1 - dist / maxDist) * 0.18;
              ctx.strokeStyle = `rgba(${lineRgb}, ${alpha.toFixed(3)})`;
              ctx.lineWidth = 0.85;
              ctx.beginPath();
              ctx.moveTo(a.x, a.y);
              ctx.lineTo(b.x, b.y);
              ctx.stroke();
            }
          }
        }

        for (const n of nodes) {
          if (n.glow) {
            ctx.beginPath();
            ctx.arc(n.x, n.y, 7.5, 0, Math.PI * 2);
            ctx.fillStyle = `rgba(${glowRgb}, 0.16)`;
            ctx.fill();
            ctx.beginPath();
            ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
            ctx.fillStyle = `rgba(${glowRgb}, 0.88)`;
            ctx.fill();
          } else {
            ctx.beginPath();
            ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
            ctx.fillStyle = `rgba(${dotRgb}, 0.42)`;
            ctx.fill();
          }
        }

        if (!prefersReduced) {
          window.requestAnimationFrame(draw);
        }
      };

      draw();
    });
  }

  function initNavScrollSpy() {
    document.querySelectorAll('[data-navbar="1"]').forEach((header) => {
      if (header.dataset.bound === "1") return;
      header.dataset.bound = "1";

      const track = header.querySelector('[data-nav-track="1"]');
      const pill = header.querySelector('[data-nav-pill="1"]');
      const links = Array.from(header.querySelectorAll(".nav-link, .nav-cta-btn"))
        .map((el) => {
          let id = el.getAttribute("data-nav-section") || "";
          if (!id) {
            const href = el.getAttribute("href") || "";
            const hashIdx = href.indexOf("#");
            if (hashIdx >= 0) id = href.slice(hashIdx + 1);
          }
          return id ? { el, id, inTrack: Boolean(track && track.contains(el)) } : null;
        })
        .filter(Boolean);

      if (!links.length) return;

      let rafId = null;
      let currentActiveId = "";
      let clickLockUntil = 0;

      const positionPill = (activeId) => {
        if (!track || !pill) return;
        const match = links.find((item) => item.id === activeId && item.inTrack);
        if (!match || match.el.offsetWidth === 0) {
          pill.style.opacity = "0";
          return;
        }
        const left = match.el.offsetLeft;
        const width = match.el.offsetWidth;
        pill.style.transform = `translate3d(${left}px, 0, 0)`;
        pill.style.width = `${width}px`;
        pill.style.opacity = "1";
        track.classList.add("has-pill");
      };

      const setActive = (activeId) => {
        currentActiveId = activeId;
        links.forEach(({ el, id }) => {
          const active = id === activeId;
          el.classList.toggle("is-active", active);
          if (active) el.setAttribute("aria-current", "location");
          else el.removeAttribute("aria-current");
        });
        positionPill(activeId);
      };

      const updateActive = (force) => {
        rafId = null;
        if (!force && Date.now() < clickLockUntil) {
          positionPill(currentActiveId);
          return;
        }
        const targets = links
          .map(({ id }) => ({ id, node: document.getElementById(id) }))
          .filter((item) => item.node);

        if (!targets.length) return;

        const atBottom =
          window.innerHeight + window.scrollY >=
          document.documentElement.scrollHeight - 40;
        if (atBottom) {
          setActive(targets[targets.length - 1].id);
          return;
        }

        const threshold = Math.min(200, Math.max(130, window.innerHeight * 0.24));
        let currentId = targets[0].id;
        for (const item of targets) {
          if (item.node.getBoundingClientRect().top <= threshold) {
            currentId = item.id;
          }
        }
        setActive(currentId);
      };

      const schedule = () => {
        if (rafId === null) {
          rafId = window.requestAnimationFrame(() => updateActive(false));
        }
      };

      links.forEach(({ el, id }) => {
        el.addEventListener("click", () => {
          clickLockUntil = Date.now() + 700;
          setActive(id);
        });
      });

      window.addEventListener("scroll", schedule, { passive: true });
      window.addEventListener("resize", () => {
        positionPill(currentActiveId || links[0].id);
        schedule();
      }, { passive: true });

      if (window.ResizeObserver && track) {
        const ro = new ResizeObserver(() => {
          positionPill(currentActiveId || links[0].id);
        });
        ro.observe(track);
      }

      if (document.fonts && document.fonts.ready) {
        document.fonts.ready.then(() => {
          positionPill(currentActiveId || links[0].id);
        });
      }

      updateActive(true);
    });
  }

  function initAmbientCursor() {
    if (window.__sageCursorBound) return;
    if (
      !window.matchMedia ||
      !window.matchMedia("(hover: hover) and (pointer: fine)").matches
    ) {
      return;
    }
    window.__sageCursorBound = true;

    const glow = document.createElement("div");
    glow.className = "sage-cursor-glow";
    glow.setAttribute("aria-hidden", "true");

    const dot = document.createElement("div");
    dot.className = "sage-cursor-dot";
    dot.setAttribute("aria-hidden", "true");

    document.body.appendChild(glow);
    document.body.appendChild(dot);

    const interactiveSel =
      'a, button, [role="button"], summary, label, .jump-pill, .cert-filter-tab, .ec-tab, .walkthrough-tab-btn, .shelf-tab-btn, .photo-orbit-card, .glass-panel [data-lightbox-src], [data-modal-open]';
    const inputSel = 'input, textarea, select, [contenteditable="true"]';

    let targetX = -100;
    let targetY = -100;
    let glowX = -100;
    let glowY = -100;
    let glowScale = 1;
    let targetGlowScale = 1;
    let dotScale = 1;
    let isInteractive = false;
    let isPressed = false;
    let visible = false;
    let rafId = null;
    let lastTarget = null;

    const syncTheme = () => {
      const isLight = Boolean(document.querySelector(".canvas-light"));
      glow.classList.toggle("is-light", isLight);
      dot.classList.toggle("is-light", isLight);
    };

    const applyDotTransform = () => {
      dotScale = isPressed ? 0.78 : isInteractive ? 1.2 : 1;
      dot.style.transform = `translate3d(${targetX}px, ${targetY}px, 0) scale(${dotScale})`;
    };

    const tick = () => {
      rafId = null;
      if (!visible) return;
      const ease = prefersReduced ? 1 : 0.42;
      glowX += (targetX - glowX) * ease;
      glowY += (targetY - glowY) * ease;
      glowScale += (targetGlowScale - glowScale) * 0.25;
      glow.style.transform = `translate3d(${glowX.toFixed(1)}px, ${glowY.toFixed(1)}px, 0) scale(${glowScale.toFixed(3)})`;

      if (
        Math.abs(targetX - glowX) > 0.2 ||
        Math.abs(targetY - glowY) > 0.2 ||
        Math.abs(targetGlowScale - glowScale) > 0.005
      ) {
        rafId = window.requestAnimationFrame(tick);
      }
    };

    const scheduleTick = () => {
      if (rafId === null) {
        rafId = window.requestAnimationFrame(tick);
      }
    };

    const showAt = (x, y) => {
      targetX = x;
      targetY = y;
      if (!visible) {
        visible = true;
        glowX = x;
        glowY = y;
        document.body.classList.add("has-sage-cursor");
        glow.classList.add("is-visible");
        dot.classList.add("is-visible");
        glow.style.transform = `translate3d(${glowX}px, ${glowY}px, 0) scale(${glowScale})`;
      }
      applyDotTransform();
      scheduleTick();
    };

    const hide = () => {
      visible = false;
      isInteractive = false;
      isPressed = false;
      targetGlowScale = 1;
      glow.classList.remove("is-visible", "is-interactive");
      dot.classList.remove("is-visible", "is-interactive");
    };

    document.addEventListener(
      "pointermove",
      (e) => {
        if (e.pointerType && e.pointerType !== "mouse") return;
        showAt(e.clientX, e.clientY);

        if (e.target !== lastTarget) {
          lastTarget = e.target;
          const el = e.target;
          const onInput = Boolean(el && el.closest && el.closest(inputSel));
          glow.classList.toggle("is-hidden-for-input", onInput);
          dot.classList.toggle("is-hidden-for-input", onInput);

          if (!onInput) {
            const nextInteractive = Boolean(
              el && el.closest && el.closest(interactiveSel)
            );
            if (nextInteractive !== isInteractive) {
              isInteractive = nextInteractive;
              targetGlowScale = isInteractive ? 1.45 : 1;
              glow.classList.toggle("is-interactive", isInteractive);
              dot.classList.toggle("is-interactive", isInteractive);
              applyDotTransform();
              scheduleTick();
            }
          }
        }
      },
      { passive: true }
    );

    document.addEventListener("pointerdown", () => {
      isPressed = true;
      applyDotTransform();
    });

    document.addEventListener("pointerup", () => {
      isPressed = false;
      applyDotTransform();
    });

    document.documentElement.addEventListener("mouseleave", hide);
    window.addEventListener("blur", hide);

    const themeObs = new MutationObserver(() => {
      window.requestAnimationFrame(syncTheme);
    });
    themeObs.observe(document.documentElement, {
      attributes: true,
      attributeFilter: ["class", "data-theme"],
    });
    document.addEventListener("click", (e) => {
      if (e.target && e.target.closest && e.target.closest('[aria-label*="theme"]')) {
        window.requestAnimationFrame(syncTheme);
      }
    });
    syncTheme();
  }

  function initIntroSplash() {
    const splash = document.getElementById("intro-splash");
    if (!splash || splash.dataset.bound === "1") return;
    splash.dataset.bound = "1";

    if (prefersReduced) {
      splash.classList.add("is-done");
      return;
    }

    document.documentElement.classList.add("intro-locking");

    let dismissed = false;
    let autoTimer = null;
    let cleanupTimer = null;

    const holdMs = 2740;
    const fadeMs = 460;

    const dismiss = () => {
      if (dismissed) return;
      dismissed = true;
      if (autoTimer) window.clearTimeout(autoTimer);
      document.documentElement.classList.remove("intro-locking");
      splash.classList.add("is-leaving");
      cleanupTimer = window.setTimeout(() => {
        splash.classList.add("is-done");
        splash.setAttribute("aria-hidden", "true");
      }, fadeMs);
    };

    splash.addEventListener("click", dismiss);
    splash.addEventListener("keydown", (e) => {
      if (e.key === "Escape" || e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        dismiss();
      }
    });

    const onEsc = (e) => {
      if (e.key === "Escape") {
        dismiss();
        window.removeEventListener("keydown", onEsc);
      }
    };
    window.addEventListener("keydown", onEsc);

    // Desktop: 2.74s + 460ms = 3.20s | Mobile (<768px): fast 0.72s showcase
    autoTimer = window.setTimeout(() => {
      window.removeEventListener("keydown", onEsc);
      dismiss();
    }, holdMs);

    // Guarantee cleanup reference is retained
    splash._cleanupTimer = cleanupTimer;
  }

  function initMobileExperience() {
    // 1. Mobile Hero 8-photo swipe counter
    document.querySelectorAll('[data-mobile-hero-track="1"]').forEach((track) => {
      if (track.dataset.mobBound === "1") return;
      track.dataset.mobBound = "1";
      const counter = track.parentElement?.querySelector('[data-mobile-hero-counter="1"]');
      const slides = track.querySelectorAll(".mobile-hero-slide");
      if (!counter || !slides.length) return;

      let raf = null;
      const update = () => {
        raf = null;
        const w = track.clientWidth || 1;
        const idx = Math.max(0, Math.min(slides.length - 1, Math.round(track.scrollLeft / w)));
        counter.textContent = `${idx + 1} / ${slides.length}`;
      };
      track.addEventListener(
        "scroll",
        () => {
          if (raf === null) raf = window.requestAnimationFrame(update);
        },
        { passive: true }
      );
    });

    // 2. Mobile Hero 3-col Bento KPI Tap-to-Reveal Sheet
    const kpiModal = document.querySelector('[data-kpi-modal="1"]');
    if (kpiModal && kpiModal.dataset.mobBound !== "1") {
      kpiModal.dataset.mobBound = "1";
      const labelEl = kpiModal.querySelector('[data-kpi-modal-label="1"]');
      const valueEl = kpiModal.querySelector('[data-kpi-modal-value="1"]');
      const descEl = kpiModal.querySelector('[data-kpi-modal-desc="1"]');
      const closeBtn = kpiModal.querySelector('[data-kpi-modal-close="1"]');

      const closeKpi = () => {
        kpiModal.classList.remove("is-open");
        kpiModal.setAttribute("aria-hidden", "true");
        document.body.style.overflow = "";
      };

      document.addEventListener("click", (e) => {
        const trigger = e.target && e.target.closest && e.target.closest('[data-kpi-trigger="1"]');
        if (!trigger) return;
        if (labelEl) labelEl.textContent = trigger.getAttribute("data-kpi-label") || "";
        if (valueEl) valueEl.textContent = trigger.getAttribute("data-kpi-value") || "";
        if (descEl) descEl.textContent = trigger.getAttribute("data-kpi-desc") || "";
        kpiModal.classList.add("is-open");
        kpiModal.setAttribute("aria-hidden", "false");
        document.body.style.overflow = "hidden";
      });

      if (closeBtn) closeBtn.addEventListener("click", closeKpi);
      kpiModal.addEventListener("click", (e) => {
        if (e.target === kpiModal) closeKpi();
      });
      window.addEventListener("keydown", (e) => {
        if (e.key === "Escape" && kpiModal.classList.contains("is-open")) closeKpi();
      });
    }

    // 3. Floating Bottom Dock + Section Drawer + Active Scroll Tracking
    const dock = document.querySelector('[data-mobile-dock="1"]');
    const drawer = document.querySelector('[data-dock-drawer="1"]');
    if (dock && drawer && dock.dataset.mobBound !== "1") {
      dock.dataset.mobBound = "1";
      const toggleBtn = dock.querySelector('[data-dock-drawer-toggle="1"]');
      const closeBtn = drawer.querySelector('[data-dock-drawer-close="1"]');
      const dockLinks = Array.from(dock.querySelectorAll("[data-dock-group]"));
      const drawerLinks = Array.from(drawer.querySelectorAll('[data-drawer-link="1"]'));

      const setDrawerOpen = (open) => {
        drawer.classList.toggle("is-open", open);
        drawer.setAttribute("aria-hidden", open ? "false" : "true");
        if (toggleBtn) {
          toggleBtn.classList.toggle("is-active", open);
          toggleBtn.setAttribute("aria-expanded", open ? "true" : "false");
        }
        document.body.style.overflow = open ? "hidden" : "";
      };

      if (toggleBtn) {
        toggleBtn.addEventListener("click", () => {
          setDrawerOpen(!drawer.classList.contains("is-open"));
        });
      }
      if (closeBtn) closeBtn.addEventListener("click", () => setDrawerOpen(false));
      drawer.addEventListener("click", (e) => {
        if (e.target === drawer) setDrawerOpen(false);
      });
      drawerLinks.forEach((lnk) => {
        lnk.addEventListener("click", () => setDrawerOpen(false));
      });
      window.addEventListener("keydown", (e) => {
        if (e.key === "Escape" && drawer.classList.contains("is-open")) setDrawerOpen(false);
      });

      const sectionIds = [
        "home",
        "experience",
        "extracurricular",
        "education",
        "projects",
        "skills",
        "hobbies",
        "about",
        "contact",
      ];
      let dockRaf = null;
      const syncDock = () => {
        dockRaf = null;
        if (window.innerWidth >= 768) return;
        const threshold = Math.min(200, Math.max(110, window.innerHeight * 0.25));
        let activeSec = "home";
        for (const id of sectionIds) {
          const el = document.getElementById(id);
          if (el && el.getBoundingClientRect().top <= threshold) {
            activeSec = id;
          }
        }
        let activeGroup = "home";
        if (activeSec === "experience" || activeSec === "extracurricular" || activeSec === "education") {
          activeGroup = "experience";
        } else if (activeSec === "projects") {
          activeGroup = "projects";
        } else if (activeSec !== "home") {
          activeGroup = "more";
        }

        dockLinks.forEach((btn) => {
          btn.classList.toggle("is-active", btn.getAttribute("data-dock-group") === activeGroup);
        });
        if (toggleBtn && !drawer.classList.contains("is-open")) {
          toggleBtn.classList.toggle("is-active", activeGroup === "more");
        }
        drawerLinks.forEach((lnk) => {
          const sec = lnk.getAttribute("data-drawer-section");
          if (sec) lnk.classList.toggle("is-active", sec === activeSec);
        });
      };

      const scheduleDock = () => {
        if (dockRaf === null) dockRaf = window.requestAnimationFrame(syncDock);
      };
      window.addEventListener("scroll", scheduleDock, { passive: true });
      window.addEventListener("resize", scheduleDock, { passive: true });
      syncDock();
    }

    // 4. Synced Mobile Segmented Tabs (Experience & Extracurricular)
    document.querySelectorAll("[data-mob-tab-group]").forEach((group) => {
      if (group.dataset.mobBound === "1") return;
      group.dataset.mobBound = "1";
      const btns = Array.from(group.querySelectorAll("[data-mob-tab-btn]"));
      const panes = Array.from(group.querySelectorAll("[data-mob-tab-pane]"));

      btns.forEach((btn) => {
        btn.addEventListener("click", () => {
          const targetIdx = btn.getAttribute("data-mob-tab-btn");
          btns.forEach((b) => b.classList.toggle("is-active", b === btn));
          panes.forEach((p) => {
            const active = p.getAttribute("data-mob-tab-pane") === targetIdx;
            p.classList.toggle("is-active", active);
            if (active) {
              const track = p.querySelector('[data-mob-photo-track="1"]');
              if (track) track.scrollTo({ left: 0, behavior: "instant" });
            }
          });
        });
      });
    });

    // 5. Swipeable Role Photo Strip Live Counter + Caption
    document.querySelectorAll('[data-mob-photo-track="1"]').forEach((track) => {
      if (track.dataset.mobBound === "1") return;
      track.dataset.mobBound = "1";
      const label = track.parentElement?.querySelector('[data-mob-photo-label="1"]');
      const slides = Array.from(track.querySelectorAll(".mob-photo-slide"));
      if (!label || !slides.length) return;

      let raf = null;
      const update = () => {
        raf = null;
        const w = track.clientWidth || 1;
        const idx = Math.max(0, Math.min(slides.length - 1, Math.round(track.scrollLeft / w)));
        const shortText = slides[idx].getAttribute("data-slide-short") || "";
        label.textContent = `${idx + 1} / ${slides.length} · ${shortText}`;
      };
      track.addEventListener(
        "scroll",
        () => {
          if (raf === null) raf = window.requestAnimationFrame(update);
        },
        { passive: true }
      );
    });

    // 6. Collapsible Accordions (Experience, Extracurricular, Education)
    // 6b. Deep-link jumps: Skills "Applied in" -> exact project card; "Practiced at" -> Experience tab
    if (!window.__mobJumpBound) {
      window.__mobJumpBound = true;
      document.addEventListener("click", (e) => {
        if (window.innerWidth >= 768) return;
        const el = e.target && e.target.closest ? e.target : null;
        if (!el) return;

        const projLink = el.closest("[data-mob-proj-jump]");
        if (projLink) {
          const pid = projLink.getAttribute("data-mob-proj-jump");
          const wrap = document.querySelector('[data-mob-projects="1"]');
          const track = wrap && wrap.querySelector('[data-mob-proj-track="1"]');
          const card = wrap && wrap.querySelector(`[data-mob-proj-id="${pid}"]`);
          if (!wrap || !track || !card) return;
          e.preventDefault();

          const allChip = wrap.querySelector('[data-mob-proj-filter="all"]');
          if (allChip && !allChip.classList.contains("is-active")) allChip.click();

          const section = document.getElementById("projects");
          if (section) {
            section.scrollIntoView({ behavior: prefersReduced ? "auto" : "smooth", block: "start" });
          }

          window.requestAnimationFrame(() => {
            const trackRect = track.getBoundingClientRect();
            const cardRect = card.getBoundingClientRect();
            const left = Math.max(0, track.scrollLeft + (cardRect.left - trackRect.left) - 2);
            track.scrollTo({ left, behavior: prefersReduced ? "auto" : "smooth" });
            card.classList.remove("is-jump-highlight");
            void card.offsetWidth;
            card.classList.add("is-jump-highlight");
            window.setTimeout(() => card.classList.remove("is-jump-highlight"), 1700);
          });
          return;
        }

        const expLink = el.closest("[data-mob-exp-tab]");
        if (expLink) {
          const tabIdx = expLink.getAttribute("data-mob-exp-tab");
          const tabBtn = document.querySelector(
            `[data-mob-tab-group="experience"] [data-mob-tab-btn="${tabIdx}"]`
          );
          if (tabBtn) tabBtn.click();
        }
      });
    }
    document.querySelectorAll('[data-mob-acc-btn="1"]').forEach((btn) => {
      if (btn.dataset.mobBound === "1") return;
      btn.dataset.mobBound = "1";
      const wrap = btn.closest(".mob-acc-wrap");
      const body = wrap?.querySelector('[data-mob-acc-body="1"]');
      if (!body) return;

      btn.addEventListener("click", () => {
        const nextOpen = body.classList.contains("is-collapsed");
        body.classList.toggle("is-collapsed", !nextOpen);
        btn.setAttribute("aria-expanded", nextOpen ? "true" : "false");
      });
    });

    // 7. Mobile Horizontal Swipeable Project Deck + Filter Chips + Pagination
    document.querySelectorAll('[data-mob-projects="1"]').forEach((wrap) => {
      if (wrap.dataset.mobBound === "1") return;
      wrap.dataset.mobBound = "1";

      const filterBtns = Array.from(wrap.querySelectorAll("[data-mob-proj-filter]"));
      const track = wrap.querySelector('[data-mob-proj-track="1"]');
      const cards = Array.from(wrap.querySelectorAll("[data-mob-proj-card]"));
      const counter = wrap.querySelector('[data-mob-proj-counter="1"]');
      const dots = Array.from(wrap.querySelectorAll("[data-mob-proj-dot]"));
      if (!track || !cards.length) return;

      let visibleCards = cards.slice();
      let scrollRaf = null;

      const updatePagination = () => {
        scrollRaf = null;
        const totalVis = visibleCards.length;
        if (!totalVis) return;
        const trackRect = track.getBoundingClientRect();
        let bestIdx = 0;
        let bestDist = Infinity;
        visibleCards.forEach((c, i) => {
          const dist = Math.abs(c.getBoundingClientRect().left - trackRect.left);
          if (dist < bestDist) {
            bestDist = dist;
            bestIdx = i;
          }
        });
        if (counter) {
          counter.textContent = `${String(bestIdx + 1).padStart(2, "0")} / ${String(totalVis).padStart(2, "0")}`;
        }
        dots.forEach((d, i) => {
          d.classList.toggle("is-hidden", i >= totalVis);
          d.classList.toggle("is-active", i === bestIdx);
        });
      };

      filterBtns.forEach((btn) => {
        btn.addEventListener("click", () => {
          const cat = btn.getAttribute("data-mob-proj-filter") || "all";
          filterBtns.forEach((b) => b.classList.toggle("is-active", b === btn));
          visibleCards = [];
          cards.forEach((card) => {
            const match = cat === "all" || card.getAttribute("data-mob-proj-cat") === cat;
            card.classList.toggle("is-filtered-out", !match);
            if (match) visibleCards.push(card);
          });
          track.scrollTo({ left: 0, behavior: "instant" });
          updatePagination();
        });
      });

      track.addEventListener(
        "scroll",
        () => {
          if (scrollRaf === null) scrollRaf = window.requestAnimationFrame(updatePagination);
        },
        { passive: true }
      );
      updatePagination();
    });

    // 7b. Mobile Certifications Vault Horizontal Swipe Carousel + Category Filter
    document.querySelectorAll('[data-mob-certs="1"]').forEach((wrap) => {
      if (wrap.dataset.mobBound === "1") return;
      wrap.dataset.mobBound = "1";

      const filterBtns = Array.from(wrap.querySelectorAll("[data-mob-cert-filter]"));
      const track = wrap.querySelector('[data-mob-cert-track="1"]');
      const cards = Array.from(wrap.querySelectorAll("[data-mob-cert-card]"));
      const counter = wrap.querySelector('[data-mob-cert-counter="1"]');
      if (!track || !cards.length) return;

      let visibleCards = cards.slice();
      let scrollRaf = null;

      const updateCounter = () => {
        scrollRaf = null;
        const totalVis = visibleCards.length;
        if (!totalVis || !counter) return;
        const trackRect = track.getBoundingClientRect();
        let bestIdx = 0;
        let bestDist = Infinity;
        visibleCards.forEach((c, i) => {
          const dist = Math.abs(c.getBoundingClientRect().left - trackRect.left);
          if (dist < bestDist) {
            bestDist = dist;
            bestIdx = i;
          }
        });
        counter.textContent = `${String(bestIdx + 1).padStart(2, "0")} / ${String(totalVis).padStart(2, "0")}`;
      };

      filterBtns.forEach((btn) => {
        btn.addEventListener("click", () => {
          const cat = btn.getAttribute("data-mob-cert-filter") || "all";
          filterBtns.forEach((b) => b.classList.toggle("is-active", b === btn));
          visibleCards = [];
          cards.forEach((card) => {
            const match = cat === "all" || card.getAttribute("data-mob-cert-cat") === cat;
            card.classList.toggle("is-filtered-out", !match);
            if (match) visibleCards.push(card);
          });
          track.scrollTo({ left: 0, behavior: "instant" });
          updateCounter();
        });
      });

      track.addEventListener(
        "scroll",
        () => {
          if (scrollRaf === null) scrollRaf = window.requestAnimationFrame(updateCounter);
        },
        { passive: true }
      );
      updateCounter();
    });

    // 7c. Mobile Beyond Work -> Watch & Play Sub-Filter (All | TV Series | Games | Anime)
    document.querySelectorAll('[data-mob-wp-wrap="1"]').forEach((wrap) => {
      if (wrap.dataset.mobBound === "1") return;
      wrap.dataset.mobBound = "1";
      const btns = Array.from(wrap.querySelectorAll("[data-mob-wp-filter]"));
      const cards = Array.from(wrap.querySelectorAll("[data-mob-wp-card]"));
      const track = wrap.querySelector('[data-mob-wp-track="1"]');
      if (!btns.length || !cards.length) return;

      btns.forEach((btn) => {
        btn.addEventListener("click", () => {
          const cat = btn.getAttribute("data-mob-wp-filter") || "all";
          btns.forEach((b) => b.classList.toggle("is-active", b === btn));
          cards.forEach((c) => {
            const match = cat === "all" || c.getAttribute("data-mob-wp-card") === cat;
            c.classList.toggle("is-filtered-out", !match);
          });
          if (track) track.scrollTo({ left: 0, behavior: "instant" });
        });
      });
    });

    // 7d. Mobile Contact: Copy Email button + Quick Message Bottom Sheet
    document.querySelectorAll("[data-copy-email]").forEach((btn) => {
      if (btn.dataset.mobBound === "1") return;
      btn.dataset.mobBound = "1";
      btn.addEventListener("click", async () => {
        const email = btn.getAttribute("data-copy-email") || "";
        const label = btn.querySelector('[data-copy-label="1"]');
        try {
          if (navigator.clipboard && navigator.clipboard.writeText) {
            await navigator.clipboard.writeText(email);
          }
        } catch (_err) {
          /* ignore clipboard fallback */
        }
        if (label) {
          label.textContent = "Copied!";
          window.setTimeout(() => {
            label.textContent = "Copy";
          }, 1800);
        }
      });
    });

    const msgSheet = document.querySelector('[data-mob-msg-sheet="1"]');
    if (msgSheet && msgSheet.dataset.mobBound !== "1") {
      msgSheet.dataset.mobBound = "1";
      const closeBtn = msgSheet.querySelector('[data-mob-msg-close="1"]');
      const nameInput = msgSheet.querySelector("#mob-contact-name");
      const subjectInput = msgSheet.querySelector("#mob-contact-subject");

      const closeMsg = () => {
        msgSheet.classList.remove("is-open");
        msgSheet.setAttribute("aria-hidden", "true");
        document.body.style.overflow = "";
      };

      document.addEventListener("click", (e) => {
        const trigger = e.target && e.target.closest && e.target.closest('[data-mob-msg-open="1"]');
        if (!trigger) return;
        const prefillSubj = trigger.getAttribute("data-mob-msg-subject") || "";
        if (subjectInput && prefillSubj) {
          subjectInput.value = prefillSubj;
        }
        msgSheet.classList.add("is-open");
        msgSheet.setAttribute("aria-hidden", "false");
        document.body.style.overflow = "hidden";
        if (nameInput) {
          window.setTimeout(() => nameInput.focus(), 260);
        }
      });

      if (closeBtn) closeBtn.addEventListener("click", closeMsg);
      msgSheet.addEventListener("click", (e) => {
        if (e.target === msgSheet) closeMsg();
      });
      window.addEventListener("keydown", (e) => {
        if (e.key === "Escape" && msgSheet.classList.contains("is-open")) closeMsg();
      });
    }

    // 8. Mobile Project Detail Bottom Sheet
    const projSheet = document.querySelector('[data-mob-proj-sheet="1"]');
    if (projSheet && projSheet.dataset.mobBound !== "1") {
      projSheet.dataset.mobBound = "1";
      const metaEl = projSheet.querySelector('[data-mps-meta="1"]');
      const titleEl = projSheet.querySelector('[data-mps-title="1"]');
      const imgEl = projSheet.querySelector('[data-mps-img="1"]');
      const taglineEl = projSheet.querySelector('[data-mps-tagline="1"]');
      const summaryEl = projSheet.querySelector('[data-mps-summary="1"]');
      const bulletsEl = projSheet.querySelector('[data-mps-bullets="1"]');
      const tagsEl = projSheet.querySelector('[data-mps-tags="1"]');
      const liveEl = projSheet.querySelector('[data-mps-live="1"]');
      const ghEl = projSheet.querySelector('[data-mps-github="1"]');
      const closeBtn = projSheet.querySelector('[data-mps-close="1"]');

      const closeSheet = () => {
        projSheet.classList.remove("is-open");
        projSheet.setAttribute("aria-hidden", "true");
        document.body.style.overflow = "";
      };

      document.addEventListener("click", (e) => {
        const trigger = e.target && e.target.closest && e.target.closest("[data-mob-proj-open]");
        if (!trigger) return;
        const projId = trigger.getAttribute("data-mob-proj-open");
        const store = document.querySelector(`[data-ms-store="${projId}"]`);
        if (!store) return;

        const txt = (sel) => store.querySelector(sel)?.textContent?.trim() || "";
        const cat = txt('[data-ms-cat="1"]');
        const dates = txt('[data-ms-dates="1"]');
        const title = txt('[data-ms-title="1"]');
        const tagline = txt('[data-ms-tagline="1"]');
        const summary = txt('[data-ms-summary="1"]');
        const imgSrc = txt('[data-ms-img="1"]');
        const ghUrl = txt('[data-ms-github="1"]');
        const liveUrl = txt('[data-ms-live="1"]');

        if (metaEl) metaEl.textContent = `${cat.toUpperCase()} · ${dates.toUpperCase()}`;
        if (titleEl) titleEl.textContent = title;
        if (taglineEl) taglineEl.textContent = tagline;
        if (summaryEl) summaryEl.textContent = summary;
        if (imgEl && imgSrc) {
          imgEl.setAttribute("src", imgSrc);
          imgEl.setAttribute("alt", `${title} preview`);
        }

        if (bulletsEl) {
          bulletsEl.innerHTML = "";
          store.querySelectorAll('[data-ms-bullet="1"]').forEach((bNode) => {
            const row = document.createElement("div");
            row.className = "mob-sheet-bullet-row";
            const dot = document.createElement("span");
            dot.className = "mob-sheet-bullet-dot";
            const text = document.createElement("span");
            text.textContent = bNode.textContent || "";
            row.appendChild(dot);
            row.appendChild(text);
            bulletsEl.appendChild(row);
          });
        }

        if (tagsEl) {
          tagsEl.innerHTML = "";
          store.querySelectorAll('[data-ms-tag="1"]').forEach((tNode) => {
            const pill = document.createElement("span");
            pill.className = "mob-sheet-tag";
            pill.textContent = tNode.textContent || "";
            tagsEl.appendChild(pill);
          });
        }

        if (liveEl) {
          if (liveUrl) {
            liveEl.setAttribute("href", liveUrl);
            liveEl.style.display = "inline-flex";
          } else {
            liveEl.style.display = "none";
          }
        }
        if (ghEl) {
          if (ghUrl) {
            ghEl.setAttribute("href", ghUrl);
            ghEl.style.display = "inline-flex";
          } else {
            ghEl.style.display = "none";
          }
        }

        projSheet.classList.add("is-open");
        projSheet.setAttribute("aria-hidden", "false");
        document.body.style.overflow = "hidden";
      });

      if (closeBtn) closeBtn.addEventListener("click", closeSheet);
      projSheet.addEventListener("click", (e) => {
        if (e.target === projSheet) closeSheet();
      });
      window.addEventListener("keydown", (e) => {
        if (e.key === "Escape" && projSheet.classList.contains("is-open")) closeSheet();
      });
    }
  }

  function bootAll() {
    initIntroSplash();
    initMobileExperience();
    initAmbientCursor();
    initNavScrollSpy();
    initRotatingText();
    initPhotoOrbit();
    initStickyDeck();
    initExtracurricularHighlight();
    initEducationToggle();
    initCertifications();
    initPhotographyCarousel();
    initPlayingSlider();
    initBeyondWorkToggle();
    initCaseStudyModals();
    initShelfScanner();
    initContactForm();
    initFooterEnhancements();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", bootAll);
  } else {
    bootAll();
  }

  const observer = new MutationObserver(() => {
    bootAll();
  });
  observer.observe(document.documentElement, { childList: true, subtree: true });
})();
