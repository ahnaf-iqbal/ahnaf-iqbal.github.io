(() => {
  const prefersReduced =
    window.matchMedia &&
    window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function setupHiDPI(canvas) {
    const isMobile = canvas.dataset.demoMobile === "1";
    const rect = canvas.getBoundingClientRect();
    const w = isMobile ? 520 : Math.max(300, Math.floor(rect.width || 520));
    const h = isMobile ? 340 : Math.max(260, Math.floor(rect.height || 360));
    const dpr = Math.min(window.devicePixelRatio || 1, isMobile ? 2 : 2.5);
    const pw = Math.floor(w * dpr);
    const ph = Math.floor(h * dpr);
    if (canvas.width !== pw || canvas.height !== ph) {
      canvas.width = pw;
      canvas.height = ph;
    }
    const ctx = canvas.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { ctx, w, h };
  }

  function theme() {
    const light = !!document.querySelector(".canvas-light");
    return {
      light,
      bg: light ? "#F8FAFC" : "#080C16",
      surface: light ? "#FFFFFF" : "#0F1626",
      surfaceAlt: light ? "#F1F5F9" : "#151E32",
      grid: light ? "rgba(15,23,42,0.055)" : "rgba(148,163,184,0.07)",
      border: light ? "rgba(15,23,42,0.11)" : "rgba(148,163,184,0.16)",
      text: light ? "#0F172A" : "#F8FAFC",
      sub: light ? "#475569" : "#94A3B8",
      muted: light ? "#64748B" : "#64748B",
      chipBg: light ? "rgba(255,255,255,0.92)" : "rgba(10,15,28,0.88)",
    };
  }

  function drawGrid(ctx, w, h, th, step = 28, ox = 0) {
    ctx.strokeStyle = th.grid;
    ctx.lineWidth = 1;
    for (let x = -step + (ox % step); x < w; x += step) {
      ctx.beginPath();
      ctx.moveTo(x, 0);
      ctx.lineTo(x, h);
      ctx.stroke();
    }
    for (let y = 0; y < h; y += step) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(w, y);
      ctx.stroke();
    }
  }

  /* =====================================================================
     1. WASTEREFINE — Iconic Bangladeshi Recyclables:
        Dettol Jug (Rigid Plastic), ACI Aerosol 800ml (Metal),
        White Foam Tray (Soft Plastic) & Folded Bangla Newspaper (Paper)
        with Interactive Pixel-Exact DINOv2 Boundary Laser Wipe
     ===================================================================== */
  function createWasteRefineDemo(canvas) {
    let mouseX = null;
    canvas.addEventListener("mousemove", (e) => {
      const r = canvas.getBoundingClientRect();
      mouseX = (e.clientX - r.left) / Math.max(1, r.width);
    });
    canvas.addEventListener("mouseleave", () => {
      mouseX = null;
    });

    // 1. Dettol Antiseptic Jug (Rigid Plastic) with real cut-out handle hole
    function drawDettolJug(ctx, x, y, s, rot, seg, th) {
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate(rot);
      ctx.scale(s, s);

      const jugPath = () => {
        ctx.beginPath();
        // Outer HDPE jug silhouette (clockwise)
        ctx.moveTo(-10, -44);
        ctx.lineTo(10, -44);
        ctx.lineTo(12, -34);
        ctx.quadraticCurveTo(28, -28, 30, -10);
        ctx.lineTo(30, 26);
        ctx.quadraticCurveTo(30, 42, 14, 42);
        ctx.lineTo(-14, 42);
        ctx.quadraticCurveTo(-30, 42, -30, 26);
        ctx.lineTo(-30, -10);
        ctx.quadraticCurveTo(-28, -28, -12, -34);
        ctx.closePath();
      };

      const handleHole = () => {
        ctx.beginPath();
        ctx.roundRect(-23, -16, 10, 34, 5);
      };

      if (seg) {
        // Even-odd fill so the cut-out handle hole stays unmasked (boundary-aware!)
        ctx.beginPath();
        ctx.moveTo(-10, -44);
        ctx.lineTo(10, -44);
        ctx.lineTo(12, -34);
        ctx.quadraticCurveTo(28, -28, 30, -10);
        ctx.lineTo(30, 26);
        ctx.quadraticCurveTo(30, 42, 14, 42);
        ctx.lineTo(-14, 42);
        ctx.quadraticCurveTo(-30, 42, -30, 26);
        ctx.lineTo(-30, -10);
        ctx.quadraticCurveTo(-28, -28, -12, -34);
        ctx.closePath();
        ctx.roundRect(-23, -16, 10, 34, 5);
        ctx.fillStyle = "rgba(59,130,246,0.32)";
        ctx.fill("evenodd");

        ctx.strokeStyle = "#3B82F6";
        ctx.lineWidth = 2.4;
        ctx.shadowColor = "#3B82F6";
        ctx.shadowBlur = 12;
        jugPath();
        ctx.stroke();
        handleHole();
        ctx.stroke();
        ctx.shadowBlur = 0;
      } else {
        // Translucent milky-white HDPE body with handle cutout
        ctx.save();
        ctx.beginPath();
        ctx.moveTo(-10, -44);
        ctx.lineTo(10, -44);
        ctx.lineTo(12, -34);
        ctx.quadraticCurveTo(28, -28, 30, -10);
        ctx.lineTo(30, 26);
        ctx.quadraticCurveTo(30, 42, 14, 42);
        ctx.lineTo(-14, 42);
        ctx.quadraticCurveTo(-30, 42, -30, 26);
        ctx.lineTo(-30, -10);
        ctx.quadraticCurveTo(-28, -28, -12, -34);
        ctx.closePath();
        ctx.roundRect(-23, -16, 10, 34, 5);
        ctx.fillStyle = th.light ? "#E2E8F0" : "#CBD5E1";
        ctx.fill("evenodd");
        ctx.restore();

        // Outer & handle rim strokes
        ctx.strokeStyle = th.light ? "#94A3B8" : "#94A3B8";
        ctx.lineWidth = 1.3;
        jugPath();
        ctx.stroke();
        handleHole();
        ctx.stroke();

        // Green Dettol screw cap
        ctx.fillStyle = "#047857";
        ctx.beginPath();
        ctx.roundRect(-10, -47, 20, 11, 2.5);
        ctx.fill();

        // White + Green Dettol Label on right half
        ctx.fillStyle = "#FFFFFF";
        ctx.beginPath();
        ctx.roundRect(-6, -22, 30, 50, 6);
        ctx.fill();
        ctx.fillStyle = "#15803D";
        ctx.beginPath();
        ctx.roundRect(-6, 4, 30, 24, [0, 0, 6, 6]);
        ctx.fill();

        // Green Dettol emblem circle
        ctx.fillStyle = "#16A34A";
        ctx.beginPath();
        ctx.arc(9, -6, 11, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = "#FFFFFF";
        ctx.font = "700 6.5px 'Geist', sans-serif";
        ctx.textAlign = "center";
        ctx.fillText("Dettol", 9, -4);

        // Orange '+' cross on lower label
        ctx.fillStyle = "#F97316";
        ctx.fillRect(6.5, 11, 5, 1.8);
        ctx.fillRect(8.1, 9.4, 1.8, 5);
      }
      ctx.restore();
    }

    // 2. ACI Aerosol 800ml Can (Metal)
    function drawAciAerosol(ctx, x, y, s, rot, seg, th) {
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate(rot);
      ctx.scale(s, s);

      const canPath = () => {
        ctx.beginPath();
        ctx.roundRect(-14, -54, 28, 108, 7);
      };

      if (seg) {
        canPath();
        ctx.fillStyle = "rgba(244,63,94,0.32)";
        ctx.fill();
        ctx.strokeStyle = "#F43F5E";
        ctx.lineWidth = 2.4;
        ctx.shadowColor = "#F43F5E";
        ctx.shadowBlur = 12;
        ctx.stroke();
        ctx.shadowBlur = 0;
      } else {
        // Clip inside cylinder body
        ctx.save();
        canPath();
        ctx.clip();

        // Deep royal blue metallic body
        const bodyGrad = ctx.createLinearGradient(-14, 0, 14, 0);
        bodyGrad.addColorStop(0, "#1E3A8A");
        bodyGrad.addColorStop(0.45, "#2563EB");
        bodyGrad.addColorStop(1, "#172554");
        ctx.fillStyle = bodyGrad;
        ctx.fillRect(-14, -54, 28, 108);

        // Top white spray nozzle cap
        ctx.fillStyle = "#F1F5F9";
        ctx.fillRect(-14, -54, 28, 22);
        ctx.fillStyle = "#CBD5E1";
        ctx.beginPath();
        ctx.roundRect(-6, -50, 12, 10, 3);
        ctx.fill();

        // Red & yellow neck collar
        ctx.fillStyle = "#DC2626";
        ctx.fillRect(-14, -32, 28, 8);
        // Teal-green 800ml band
        ctx.fillStyle = "#0F766E";
        ctx.fillRect(-14, -24, 28, 22);
        ctx.fillStyle = "#FACC15";
        ctx.font = "700 8.5px 'Geist Mono', monospace";
        ctx.textAlign = "center";
        ctx.fillText("800ml", 0, -10);

        // Green ACI circle logo
        ctx.fillStyle = "#16A34A";
        ctx.beginPath();
        ctx.arc(0, 10, 8, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = "#FFFFFF";
        ctx.font = "700 6px 'Geist', sans-serif";
        ctx.fillText("ACI", 0, 12);

        // White vertical label text
        ctx.fillStyle = "#E0F2FE";
        ctx.font = "700 5.5px 'Geist Mono', monospace";
        ctx.fillText("AEROSOL", 0, 29);

        // Bottom teal accent rim
        ctx.fillStyle = "#0F766E";
        ctx.fillRect(-14, 42, 28, 12);
        ctx.restore();

        canPath();
        ctx.strokeStyle = th.light ? "#64748B" : "#94A3B8";
        ctx.lineWidth = 1.2;
        ctx.stroke();
      }
      ctx.restore();
    }

    // 3. Aarong Earth Matte Black Soft-Plastic Pouch (Soft Plastic)
    function drawAarongPouch(ctx, x, y, s, rot, seg, th) {
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate(rot);
      ctx.scale(s, s);

      const pouchPath = () => {
        ctx.beginPath();
        // Slightly crinkled flexible soft-plastic sachet with top tear notch
        ctx.moveTo(-26, -33);
        ctx.lineTo(14, -34);
        ctx.lineTo(17, -30); // tear notch
        ctx.lineTo(20, -34);
        ctx.lineTo(26, -33);
        ctx.quadraticCurveTo(29, 0, 27, 33);
        ctx.quadraticCurveTo(0, 35, -27, 33);
        ctx.quadraticCurveTo(-29, 0, -26, -33);
        ctx.closePath();
      };

      if (seg) {
        pouchPath();
        ctx.fillStyle = "rgba(245,158,11,0.32)";
        ctx.fill();
        ctx.strokeStyle = "#F59E0B";
        ctx.lineWidth = 2.4;
        ctx.shadowColor = "#F59E0B";
        ctx.shadowBlur = 12;
        ctx.stroke();
        ctx.shadowBlur = 0;
      } else {
        ctx.save();
        pouchPath();
        ctx.clip();

        // Matte black soft-plastic foil with subtle crinkle sheen
        const sheen = ctx.createLinearGradient(-28, -30, 28, 30);
        sheen.addColorStop(0, "#1E222B");
        sheen.addColorStop(0.45, "#2E3440");
        sheen.addColorStop(0.6, "#171A21");
        sheen.addColorStop(1, "#252A34");
        ctx.fillStyle = sheen;
        ctx.fillRect(-30, -36, 60, 72);

        // Crimped heat-seal side & top borders
        ctx.strokeStyle = "rgba(255,255,255,0.12)";
        ctx.lineWidth = 1;
        ctx.strokeRect(-23, -29, 46, 58);

        // White Bangla "আড়ং আর্থ" header
        ctx.fillStyle = "#F8FAFC";
        ctx.font = "700 8px 'Nirmala UI', 'Noto Sans Bengali', sans-serif";
        ctx.textAlign = "center";
        ctx.fillText("আড়ং", 0, -16);
        ctx.font = "700 9.5px 'Nirmala UI', 'Noto Sans Bengali', sans-serif";
        ctx.fillText("আর্থ", 0, -5);

        // Warm herbal gold accent subtitle & divider
        ctx.fillStyle = "#D4AF37";
        ctx.fillRect(-14, 0, 28, 1);
        ctx.font = "600 5.5px 'Nirmala UI', 'Noto Sans Bengali', sans-serif";
        ctx.fillText("হারবাল হেয়ার ডাই", 0, 9);

        // Compact white barcode strip near bottom
        ctx.fillStyle = "#F8FAFC";
        ctx.beginPath();
        ctx.roundRect(-14, 15, 28, 9, 1.5);
        ctx.fill();
        ctx.fillStyle = "#0F172A";
        for (let bx = -11; bx <= 10; bx += 3) {
          ctx.fillRect(bx, 16.5, (bx % 2 === 0) ? 1.5 : 1, 6);
        }
        ctx.restore();

        pouchPath();
        ctx.strokeStyle = "rgba(203,213,225,0.42)";
        ctx.lineWidth = 1.2;
        ctx.stroke();
      }
      ctx.restore();
    }

    // 4. Folded Bangla Newspaper (Paper)
    function drawBanglaPaper(ctx, x, y, s, rot, seg, th) {
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate(rot);
      ctx.scale(s, s);

      const paperPath = () => {
        ctx.beginPath();
        ctx.roundRect(-34, -27, 68, 54, 3);
      };

      if (seg) {
        paperPath();
        ctx.fillStyle = "rgba(34,197,94,0.30)";
        ctx.fill();
        ctx.strokeStyle = "#22C55E";
        ctx.lineWidth = 2.4;
        ctx.shadowColor = "#22C55E";
        ctx.shadowBlur = 12;
        ctx.stroke();
        ctx.shadowBlur = 0;
      } else {
        // Slightly offset back page for folded newspaper depth
        ctx.fillStyle = "#D6D3C4";
        ctx.beginPath();
        ctx.roundRect(-31, -24, 68, 54, 3);
        ctx.fill();

        // Main warm newsprint sheet
        paperPath();
        ctx.fillStyle = "#F3EFE2";
        ctx.fill();
        ctx.strokeStyle = "#B8B29E";
        ctx.lineWidth = 1.2;
        ctx.stroke();

        // Bangla Newspaper Masthead ("দৈনিক বাংলা")
        ctx.fillStyle = "#B91C1C";
        ctx.fillRect(-30, -23, 60, 1.5);
        ctx.fillStyle = "#1E293B";
        ctx.font = "700 9.5px 'Nirmala UI', 'Noto Sans Bengali', sans-serif";
        ctx.textAlign = "center";
        ctx.fillText("দৈনিক বাংলা", 0, -12.5);
        ctx.fillStyle = "#64748B";
        ctx.fillRect(-30, -9, 60, 0.8);

        // Left column: miniature headline photo box + Bangla subhead lines
        ctx.fillStyle = "#94A3B8";
        ctx.fillRect(-29, -5, 26, 17);
        ctx.fillStyle = "#475569";
        ctx.fillRect(-29, 15, 26, 2);
        ctx.fillRect(-29, 19, 21, 1.6);

        // Right column: printed newsprint text lines
        ctx.fillStyle = "#334155";
        ctx.fillRect(1, -5, 28, 2.5);
        ctx.fillStyle = "#64748B";
        for (let ly = 0; ly <= 18; ly += 4) {
          ctx.fillRect(1, ly, ly === 18 ? 19 : 28, 1.5);
        }
      }
      ctx.restore();
    }

    function drawConveyorBelt(ctx, w, h, beltOffset, isMaskSide, th) {
      const railH = 34;
      const beltTop = railH;
      const beltBottom = h - railH;
      const beltH = beltBottom - beltTop;

      // Top & bottom brushed metallic MRF conveyor rails
      const railCol = isMaskSide ? "#0B111E" : th.light ? "#CBD5E1" : "#111827";
      const railLine = isMaskSide ? "rgba(20,184,166,0.28)" : th.light ? "#94A3B8" : "#263147";
      ctx.fillStyle = railCol;
      ctx.fillRect(0, 0, w, railH);
      ctx.fillRect(0, beltBottom, w, railH);

      // Matte industrial rubber belt surface (gives crisp contrast for white Dettol & foam tray!)
      const beltGrad = ctx.createLinearGradient(0, beltTop, 0, beltBottom);
      if (isMaskSide) {
        beltGrad.addColorStop(0, "#0A1221");
        beltGrad.addColorStop(0.5, "#0D1729");
        beltGrad.addColorStop(1, "#0A1221");
      } else if (th.light) {
        beltGrad.addColorStop(0, "#2B3445");
        beltGrad.addColorStop(0.5, "#364154");
        beltGrad.addColorStop(1, "#2B3445");
      } else {
        beltGrad.addColorStop(0, "#121826");
        beltGrad.addColorStop(0.5, "#1A2234");
        beltGrad.addColorStop(1, "#121826");
      }
      ctx.fillStyle = beltGrad;
      ctx.fillRect(0, beltTop, w, beltH);

      // Moving conveyor belt slats / ribs
      const slatSpacing = 54;
      const shift = beltOffset % slatSpacing;
      ctx.strokeStyle = isMaskSide
        ? "rgba(45,212,191,0.09)"
        : "rgba(255,255,255,0.06)";
      ctx.lineWidth = 2;
      for (let sx = -slatSpacing + shift; sx < w + slatSpacing; sx += slatSpacing) {
        ctx.beginPath();
        ctx.moveTo(sx, beltTop + 2);
        ctx.lineTo(sx, beltBottom - 2);
        ctx.stroke();

        // Subtle chevron arrows along belt centerline showing movement direction
        const cy = beltTop + beltH * 0.5;
        ctx.strokeStyle = isMaskSide
          ? "rgba(45,212,191,0.12)"
          : "rgba(255,255,255,0.05)";
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(sx + 18, cy - 8);
        ctx.lineTo(sx + 25, cy);
        ctx.lineTo(sx + 18, cy + 8);
        ctx.stroke();
      }

      // Metallic guard-rail bevel borders + rivets
      ctx.strokeStyle = railLine;
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(0, beltTop);
      ctx.lineTo(w, beltTop);
      ctx.moveTo(0, beltBottom);
      ctx.lineTo(w, beltBottom);
      ctx.stroke();

      // Overhead camera viewfinder corner brackets on the belt
      ctx.strokeStyle = isMaskSide ? "rgba(45,212,191,0.45)" : "rgba(255,255,255,0.18)";
      ctx.lineWidth = 1.5;
      const m = 14;
      const b = 12;
      // Top-left & top-right
      ctx.beginPath();
      ctx.moveTo(m, beltTop + m + b); ctx.lineTo(m, beltTop + m); ctx.lineTo(m + b, beltTop + m);
      ctx.moveTo(w - m - b, beltTop + m); ctx.lineTo(w - m, beltTop + m); ctx.lineTo(w - m, beltTop + m + b);
      // Bottom-left & bottom-right
      ctx.moveTo(m, beltBottom - m - b); ctx.lineTo(m, beltBottom - m); ctx.lineTo(m + b, beltBottom - m);
      ctx.moveTo(w - m - b, beltBottom - m); ctx.lineTo(w - m, beltBottom - m); ctx.lineTo(w - m, beltBottom - m - b);
      ctx.stroke();
    }

    return (t) => {
      const { ctx, w, h } = setupHiDPI(canvas);
      const th = theme();
      ctx.fillStyle = th.bg;
      ctx.fillRect(0, 0, w, h);

      const beltOffset = prefersReduced ? 0 : t * 34;

      const scanFrac =
        mouseX !== null
          ? Math.max(0.08, Math.min(0.92, mouseX))
          : prefersReduced
          ? 0.56
          : 0.5 + 0.42 * Math.sin(t * 0.8);
      const scanX = scanFrac * w;

      const drift = prefersReduced ? 0 : Math.sin(t * 0.75) * 4;
      const items = [
        { draw: drawDettolJug, x: w * 0.21, y: h * 0.48 + drift, s: 1.08, rot: -0.18, tag: "Rigid Plastic · 98%", col: "#3B82F6" },
        { draw: drawBanglaPaper, x: w * 0.44, y: h * 0.61 - drift * 0.7, s: 1.05, rot: -0.09, tag: "Paper · 97%", col: "#22C55E" },
        { draw: drawAarongPouch, x: w * 0.58, y: h * 0.37 + drift * 0.8, s: 1.04, rot: 0.14, tag: "Soft Plastic · 95%", col: "#F59E0B" },
        { draw: drawAciAerosol, x: w * 0.80, y: h * 0.54 - drift, s: 1.02, rot: 0.44, tag: "Metal · 99%", col: "#F43F5E" },
      ];

      // Draw ONE uniform MRF Conveyor Belt across the entire frame (never turns black!)
      drawConveyorBelt(ctx, w, h, beltOffset, false, th);

      // Draw all 4 real Bangladeshi recyclables with physical shadows across the full belt
      items.forEach((it) => {
        ctx.save();
        ctx.shadowColor = "rgba(0,0,0,0.42)";
        ctx.shadowBlur = 12;
        ctx.shadowOffsetY = 5;
        it.draw(ctx, it.x, it.y, it.s, it.rot, false, th);
        ctx.restore();
      });

      // Left of laser ONLY: overlay the translucent glowing DINOv2 segmentation masks + labels directly onto the objects!
      ctx.save();
      ctx.beginPath();
      ctx.rect(0, 34, scanX, h - 68);
      ctx.clip();
      items.forEach((it) => {
        it.draw(ctx, it.x, it.y, it.s, it.rot, true, th);
      });
      items.forEach((it) => {
        ctx.font = "600 9.5px 'Geist Mono', monospace";
        const tw = ctx.measureText(it.tag).width + 14;
        const bx = Math.min(w - tw - 10, Math.max(10, it.x - tw / 2));
        ctx.fillStyle = "rgba(9,14,26,0.9)";
        ctx.strokeStyle = it.col + "DD";
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.roundRect(bx, it.y - 10, tw, 20, 6);
        ctx.fill();
        ctx.stroke();
        ctx.fillStyle = it.col;
        ctx.textAlign = "left";
        ctx.fillText(it.tag, bx + 7, it.y + 3);
      });
      ctx.restore();

      // Laser scanner beam (confined cleanly to the belt area between rails)
      const grad = ctx.createLinearGradient(scanX - 32, 0, scanX + 4, 0);
      grad.addColorStop(0, "rgba(20,184,166,0)");
      grad.addColorStop(1, "rgba(20,184,166,0.32)");
      ctx.fillStyle = grad;
      ctx.fillRect(scanX - 32, 34, 32, h - 68);

      ctx.strokeStyle = "#14B8A6";
      ctx.lineWidth = 2.2;
      ctx.beginPath();
      ctx.moveTo(scanX, 34);
      ctx.lineTo(scanX, h - 34);
      ctx.stroke();

      // Handle on laser
      ctx.fillStyle = "#0F172A";
      ctx.strokeStyle = "#14B8A6";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.arc(scanX, h * 0.5, 11, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#2DD4BF";
      ctx.font = "700 9.5px 'Geist Mono', monospace";
      ctx.textAlign = "center";
      ctx.fillText("<>", scanX, h * 0.5 + 3.5);

      // Top rail labels (always crisp & high-contrast in both modes)
      ctx.font = "600 10px 'Geist Mono', monospace";
      ctx.textAlign = "left";
      ctx.fillStyle = th.light ? "#0F766E" : "#2DD4BF";
      ctx.fillText("DINOV2 BOUNDARY MASK", 14, 21);
      ctx.textAlign = "right";
      ctx.fillStyle = th.light ? "#334155" : "#94A3B8";
      ctx.fillText("MRF CONVEYOR · HOVER TO SCRUB", w - 14, 21);

      // Bottom rail HUD
      ctx.textAlign = "left";
      ctx.fillStyle = th.light ? "#1E293B" : "#E2E8F0";
      ctx.fillText("Boundary-Aware Decoder · 4 Classes", 14, h - 13);
      ctx.textAlign = "right";
      ctx.fillStyle = th.light ? "#0F766E" : "#14B8A6";
      ctx.fillText("2,213 Images", w - 14, h - 13);
    };
  }

  /* =====================================================================
     2. STOCKWATCH — Sleek DSE Financial Terminal with Brand Logos
        Featuring GP, Square Pharma, BRAC Bank, Walton, BATBC & Robi
        with Circular Brand Emblems, Rich Heatmap, Live Price Tag & AI Brief
     ===================================================================== */
  function createStockWatchDemo(canvas) {
    const stocks = [
      {
        id: "gp",
        sym: "GP",
        short: "GP",
        name: "Grameenphone Ltd.",
        sector: "TELECOM",
        price: 342.8,
        pct: "+2.45%",
        up: true,
        brand: "#00A8E8",
        brief: "4G data ARPU climbs 6.2% YoY — subscriber growth beats consensus",
      },
      {
        id: "square",
        sym: "SQURPHARMA",
        short: "SQUARE",
        name: "Square Pharmaceuticals",
        sector: "PHARMA",
        price: 228.4,
        pct: "+1.82%",
        up: true,
        brand: "#E11D48",
        brief: "Export orders hit record quarterly volume across EU & ASEAN markets",
      },
      {
        id: "brac",
        sym: "BRACBANK",
        short: "BRAC",
        name: "BRAC Bank PLC",
        sector: "BANKING",
        price: 54.6,
        pct: "+3.14%",
        up: true,
        brand: "#0284C7",
        brief: "Digital SME loan disbursements surge 18% with lowest sector NPL",
      },
      {
        id: "walton",
        sym: "WALTONHIL",
        short: "WALTON",
        name: "Walton Hi-Tech Ind.",
        sector: "TECH",
        price: 512.0,
        pct: "-0.88%",
        up: false,
        brand: "#2563EB",
        brief: "EU compressor export guidance updated ahead of Q3 earnings release",
      },
    ];

    const logoSrcs = {
      gp: "/logos/dse/gp.png",
      square: "/logos/dse/square_icon.png",
      brac: "/logos/dse/brac_icon.png",
      walton: "/logos/dse/walton_icon.png",
      bat: "/logos/dse/bat.png",
      robi: "/logos/dse/robi_icon.png",
    };
    const logoImgs = {};
    Object.keys(logoSrcs).forEach((k) => {
      const im = new Image();
      im.src = logoSrcs[k];
      logoImgs[k] = im;
    });

    // Draw REAL Official Company Logo inside a crisp circular medallion
    function drawCompanyLogo(ctx, id, cx, cy, r) {
      ctx.save();
      ctx.translate(cx, cy);
      // Square Pharma icon has a dark slate background, others sit cleanly on white
      ctx.fillStyle = id === "square" ? "#333F4D" : "#FFFFFF";
      ctx.beginPath();
      ctx.arc(0, 0, r, 0, Math.PI * 2);
      ctx.fill();
      ctx.strokeStyle = "rgba(255,255,255,0.22)";
      ctx.lineWidth = 1;
      ctx.stroke();

      const img = logoImgs[id];
      if (img && img.complete && img.naturalWidth > 0) {
        ctx.beginPath();
        ctx.arc(0, 0, r - 0.5, 0, Math.PI * 2);
        ctx.clip();

        const padScale = id === "brac" ? 1.0 : id === "square" ? 0.9 : 0.74;
        const maxD = r * 2 * padScale;
        const ir = img.naturalWidth / img.naturalHeight;
        let dw = maxD, dh = maxD;
        if (ir > 1) {
          dh = maxD / ir;
        } else {
          dw = maxD * ir;
        }
        ctx.drawImage(img, -dw / 2, -dh / 2, dw, dh);
      }
      ctx.restore();
    }

    let manual = 0;
    let manualLockUntil = 0;
    canvas.addEventListener("click", (e) => {
      const r = canvas.getBoundingClientRect();
      const relX = e.clientX - r.left;
      const relY = e.clientY - r.top;
      if (relY < 46) {
        const hit = Math.floor((relX - 14) / 72);
        if (hit >= 0 && hit < stocks.length) {
          manual = hit;
          manualLockUntil = performance.now() + 6000;
          return;
        }
      }
      manual = (manual + 1) % stocks.length;
      manualLockUntil = performance.now() + 6000;
    });

    return (t) => {
      const { ctx, w, h } = setupHiDPI(canvas);
      const th = theme();
      ctx.fillStyle = th.bg;
      ctx.fillRect(0, 0, w, h);

      const autoShift =
        prefersReduced || performance.now() < manualLockUntil
          ? 0
          : Math.floor(t / 4.2);
      const idx = (manual + autoShift) % stocks.length;
      const cur = stocks[idx];
      const pad = 14;
      const accentCol = cur.up ? "#10B981" : "#F43F5E";

      // Soft ambient terminal radial wash matching active gain/dip
      const amb = ctx.createRadialGradient(w * 0.78, h * 0.25, 10, w * 0.78, h * 0.25, w * 0.55);
      amb.addColorStop(0, cur.up ? "rgba(56,189,248,0.12)" : "rgba(244,63,94,0.12)");
      amb.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = amb;
      ctx.fillRect(0, 0, w, h);

      // Top Bar: Branded Clickable DSE Ticker Pills
      let px = pad;
      stocks.forEach((s, i) => {
        const act = i === idx;
        ctx.fillStyle = act ? "rgba(56,189,248,0.14)" : th.surface;
        ctx.strokeStyle = act ? "#38BDF8" : th.border;
        ctx.lineWidth = act ? 1.3 : 1;
        ctx.beginPath();
        ctx.roundRect(px, 11, 68, 24, 999);
        ctx.fill();
        ctx.stroke();

        drawCompanyLogo(ctx, s.id, px + 13, 23, 7.5);
        ctx.fillStyle = act ? th.text : th.sub;
        ctx.font = "600 9px 'Geist Mono', monospace";
        ctx.textAlign = "left";
        ctx.fillText(s.short, px + 24, 26);
        px += 73;
      });

      // Top-Right: Crisp Price + Delta Pill Badge
      const wobble = prefersReduced ? 0 : Math.sin(t * 2.4 + idx) * 0.65;
      const livePrice = (cur.price + wobble).toFixed(2);
      ctx.textAlign = "right";
      ctx.fillStyle = th.text;
      ctx.font = "700 15px 'Geist', sans-serif";
      ctx.fillText(`৳${livePrice}`, w - pad, 22);

      // Rounded delta badge
      ctx.font = "600 9px 'Geist Mono', monospace";
      const dText = `DSE ${cur.pct}`;
      const dw = ctx.measureText(dText).width + 12;
      ctx.fillStyle = accentCol + "22";
      ctx.strokeStyle = accentCol + "66";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.roundRect(w - pad - dw, 26, dw, 15, 999);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = accentCol;
      ctx.textAlign = "center";
      ctx.fillText(dText, w - pad - dw / 2, 36.5);

      // Left Pane: Rich 6-Company DSE Heatmap WITH Brand Logos!
      const topY = 48;
      const paneH = h - 102;
      const heatW = Math.floor((w - pad * 3) * 0.45);
      const tiles = [
        { id: "gp", s: "GP", p: "+2.45%", col: "#10B981", x: 0, y: 0, tw: 0.53, th: 0.47, mapIdx: 0 },
        { id: "square", s: "SQUARE", p: "+1.82%", col: "#14B8A6", x: 0.55, y: 0, tw: 0.45, th: 0.47, mapIdx: 1 },
        { id: "brac", s: "BRAC", p: "+3.14%", col: "#0EA5E9", x: 0, y: 0.50, tw: 0.55, th: 0.28, mapIdx: 2 },
        { id: "walton", s: "WALTON", p: "-0.88%", col: "#F43F5E", x: 0.57, y: 0.50, tw: 0.43, th: 0.28, mapIdx: 3 },
        { id: "bat", s: "BATBC", p: "+1.18%", col: "#22C55E", x: 0, y: 0.81, tw: 0.51, th: 0.19, mapIdx: -1 },
        { id: "robi", s: "ROBI", p: "+0.74%", col: "#E11D48", x: 0.53, y: 0.81, tw: 0.47, th: 0.19, mapIdx: -1 },
      ];

      tiles.forEach((tl) => {
        const isSel = tl.mapIdx === idx;
        const tx = pad + tl.x * heatW;
        const ty = topY + tl.y * paneH;
        const tw = tl.tw * heatW;
        const thh = tl.th * paneH;

        const tGrad = ctx.createLinearGradient(tx, ty, tx, ty + thh);
        tGrad.addColorStop(0, tl.col + (isSel ? "42" : "24"));
        tGrad.addColorStop(1, tl.col + (isSel ? "1C" : "0C"));
        ctx.fillStyle = tGrad;
        ctx.strokeStyle = isSel ? tl.col : th.border;
        ctx.lineWidth = isSel ? 1.8 : 1;
        ctx.beginPath();
        ctx.roundRect(tx, ty, tw, thh, 10);
        ctx.fill();
        ctx.stroke();

        if (thh > 68) {
          drawCompanyLogo(ctx, tl.id, tx + tw / 2, ty + thh * 0.34, 13);
          ctx.textAlign = "center";
          ctx.fillStyle = th.text;
          ctx.font = "700 10.5px 'Geist', sans-serif";
          ctx.fillText(tl.s, tx + tw / 2, ty + thh * 0.68);
          ctx.fillStyle = tl.col;
          ctx.font = "600 9.5px 'Geist Mono', monospace";
          ctx.fillText(tl.p, tx + tw / 2, ty + thh * 0.84);
        } else if (thh > 44) {
          drawCompanyLogo(ctx, tl.id, tx + 16, ty + thh / 2, 9.5);
          ctx.textAlign = "left";
          ctx.fillStyle = th.text;
          ctx.font = "700 9.5px 'Geist', sans-serif";
          ctx.fillText(tl.s, tx + 30, ty + thh / 2 - 1);
          ctx.fillStyle = tl.col;
          ctx.font = "600 8.5px 'Geist Mono', monospace";
          ctx.fillText(tl.p, tx + 30, ty + thh / 2 + 10);
        } else {
          drawCompanyLogo(ctx, tl.id, tx + 13, ty + thh / 2, 7.5);
          ctx.textAlign = "left";
          ctx.fillStyle = th.text;
          ctx.font = "700 8.5px 'Geist', sans-serif";
          ctx.fillText(tl.s, tx + 24, ty + thh / 2 + 3);
          ctx.textAlign = "right";
          ctx.fillStyle = tl.col;
          ctx.font = "600 8.5px 'Geist Mono', monospace";
          ctx.fillText(tl.p, tx + tw - 6, ty + thh / 2 + 3);
        }
      });

      // Right Pane: Sleek Branded Live Equity & Volume Terminal
      const chartX = pad * 2 + heatW;
      const chartW = w - chartX - pad;
      ctx.fillStyle = th.surface;
      ctx.strokeStyle = th.border;
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.roundRect(chartX, topY, chartW, paneH, 12);
      ctx.fill();
      ctx.stroke();

      // Active Company Header with Logo inside Chart Card
      drawCompanyLogo(ctx, cur.id, chartX + 20, topY + 22, 11);
      ctx.textAlign = "left";
      ctx.fillStyle = th.text;
      ctx.font = "700 11.5px 'Geist', sans-serif";
      ctx.fillText(cur.name, chartX + 36, topY + 20);
      ctx.fillStyle = th.sub;
      ctx.font = "600 8.5px 'Geist Mono', monospace";
      ctx.fillText(`${cur.sym} · ${cur.sector}`, chartX + 36, topY + 32);

      // Live pulsing status dot top-right of chart
      ctx.fillStyle = "#10B981";
      ctx.beginPath();
      ctx.arc(chartX + chartW - 44, topY + 18, 3, 0, Math.PI * 2);
      ctx.fill();
      ctx.textAlign = "right";
      ctx.fillStyle = "#10B981";
      ctx.font = "600 8.5px 'Geist Mono', monospace";
      ctx.fillText("LIVE", chartX + chartW - 14, topY + 21);

      // Subtle chart gridlines
      const plotTop = topY + 42;
      const plotBottom = topY + paneH - 12;
      const plotH = plotBottom - plotTop;
      ctx.strokeStyle = th.grid;
      ctx.lineWidth = 1;
      for (let g = 0; g <= 3; g++) {
        const gy = plotTop + (plotH / 3) * g;
        ctx.beginPath();
        ctx.moveTo(chartX + 10, gy);
        ctx.lineTo(chartX + chartW - 10, gy);
        ctx.stroke();
      }

      // Animated Volume Histogram along bottom
      const lineCol = cur.up ? "#38BDF8" : "#F43F5E";
      const volBars = 24;
      const barStep = (chartW - 20) / volBars;
      for (let v = 0; v < volBars; v++) {
        const vh = 6 + Math.abs(Math.sin(v * 1.35 + idx * 2.1 + (prefersReduced ? 0 : t * 0.9))) * 22;
        ctx.fillStyle = lineCol + "26";
        ctx.beginPath();
        ctx.roundRect(chartX + 10 + v * barStep, plotBottom - vh, Math.max(2.5, barStep - 3), vh, [2, 2, 0, 0]);
        ctx.fill();
      }

      // Smooth Streaming Equity Curve
      const pts = 36;
      const coords = [];
      for (let i = 0; i < pts; i++) {
        const f = i / (pts - 1);
        const x = chartX + 10 + f * (chartW - 58);
        const ph = f * 4.7 + (prefersReduced ? 0 : t * 1.15) + idx * 1.8;
        const trend = cur.up ? f * 0.45 : (1 - f) * 0.36;
        const val = 0.22 + trend + Math.sin(ph) * 0.08 + Math.cos(ph * 1.9) * 0.04;
        const y = plotBottom - 8 - Math.max(0.1, Math.min(0.88, val)) * (plotH - 14);
        coords.push({ x, y });
      }

      const grad = ctx.createLinearGradient(0, plotTop, 0, plotBottom);
      grad.addColorStop(0, lineCol + "40");
      grad.addColorStop(1, lineCol + "00");
      ctx.beginPath();
      ctx.moveTo(coords[0].x, plotBottom);
      coords.forEach((p) => ctx.lineTo(p.x, p.y));
      ctx.lineTo(coords[coords.length - 1].x, plotBottom);
      ctx.closePath();
      ctx.fillStyle = grad;
      ctx.fill();

      ctx.save();
      ctx.beginPath();
      coords.forEach((p, i) => (i === 0 ? ctx.moveTo(p.x, p.y) : ctx.lineTo(p.x, p.y)));
      ctx.strokeStyle = lineCol;
      ctx.lineWidth = 2.4;
      ctx.shadowColor = lineCol;
      ctx.shadowBlur = 10;
      ctx.stroke();
      ctx.restore();

      // Dashed live price crosshair + floating right-edge price tag pill!
      const head = coords[coords.length - 1];
      ctx.save();
      ctx.setLineDash([3, 3]);
      ctx.strokeStyle = lineCol + "66";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(chartX + 10, head.y);
      ctx.lineTo(chartX + chartW - 44, head.y);
      ctx.stroke();
      ctx.restore();

      ctx.fillStyle = lineCol;
      ctx.beginPath();
      ctx.roundRect(chartX + chartW - 46, head.y - 8.5, 40, 17, 4);
      ctx.fill();
      ctx.fillStyle = "#080C16";
      ctx.font = "700 8.5px 'Geist Mono', monospace";
      ctx.textAlign = "center";
      ctx.fillText(livePrice, chartX + chartW - 26, head.y + 3);

      ctx.fillStyle = lineCol;
      ctx.beginPath();
      ctx.arc(head.x, head.y, 3.8, 0, Math.PI * 2);
      ctx.fill();
      ctx.strokeStyle = lineCol + "44";
      ctx.lineWidth = 5;
      ctx.beginPath();
      ctx.arc(head.x, head.y, 6 + (prefersReduced ? 0 : Math.sin(t * 4) * 2), 0, Math.PI * 2);
      ctx.stroke();

      // Bottom Glass AI Brief Strip with Glowing AI Badge + Email Sent Chip
      ctx.fillStyle = th.chipBg;
      ctx.strokeStyle = "rgba(56,189,248,0.4)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.roundRect(pad, h - 42, w - pad * 2, 30, 10);
      ctx.fill();
      ctx.stroke();

      // Glowing AI badge pill
      ctx.fillStyle = "rgba(56,189,248,0.18)";
      ctx.beginPath();
      ctx.roundRect(pad + 6, h - 36, 26, 18, 6);
      ctx.fill();
      ctx.fillStyle = "#38BDF8";
      ctx.font = "700 9px 'Geist Mono', monospace";
      ctx.textAlign = "center";
      ctx.fillText("AI", pad + 19, h - 24);

      ctx.textAlign = "left";
      ctx.fillStyle = th.text;
      ctx.font = "500 10px 'Geist', sans-serif";
      ctx.fillText(cur.brief, pad + 39, h - 24);
    };
  }

  /* =====================================================================
     3. STUDENT PERFORMANCE — Illustrated Socioeconomic Story Scene
        3 real dataset features:
        1) Parents' Education (father_edu · mother_edu)
        2) School Location (location)
        3) Study Group (stu_group)
        -> Random Forest (97.97% Acc) + K-Means (k=3) -> Report Card
     ===================================================================== */
  function createStudentPerfDemo(canvas) {
    const stories = [
      {
        id: "high",
        badge: "HIGH TIER · 89.7 AVG",
        grade: "A+",
        score: "89.7",
        color: "#14B8A6",
        parentLabel: "Graduate Parents",
        parentSub: "Parents' Education",
        locLabel: "Urban School",
        locSub: "School Location",
        groupLabel: "Small Family (3–4)",
        groupSub: "Family Size",
        caption: "Insight: Strong home & school ecosystems sustain top results across all 5 subjects.",
        subjects: [
          { k: "ENG", v: "90" },
          { k: "MTH", v: "90" },
          { k: "SCI", v: "89" },
          { k: "SOC", v: "90" },
          { k: "ART", v: "90" },
        ],
      },
      {
        id: "mid",
        badge: "MID TIER · 74.9 AVG",
        grade: "A-",
        score: "74.9",
        color: "#818CF8",
        parentLabel: "Secondary Ed.",
        parentSub: "Parents' Education",
        locLabel: "Semi-Urban School",
        locSub: "School Location",
        groupLabel: "Medium Family (5–6)",
        groupSub: "Family Size",
        caption: "Insight: Targeted study mentoring can reliably lift mid-tier students into top grades.",
        subjects: [
          { k: "ENG", v: "75" },
          { k: "MTH", v: "74" },
          { k: "SCI", v: "74" },
          { k: "SOC", v: "76" },
          { k: "ART", v: "76" },
        ],
      },
      {
        id: "low",
        badge: "AT-RISK · 56.8 AVG",
        grade: "C+",
        score: "56.8",
        color: "#F59E0B",
        parentLabel: "Primary Ed.",
        parentSub: "Parents' Education",
        locLabel: "Rural School",
        locSub: "School Location",
        groupLabel: "Large Family (7+)",
        groupSub: "Family Size",
        caption: "Insight: Early resource support before board exams helps close the achievement gap.",
        subjects: [
          { k: "ENG", v: "55" },
          { k: "MTH", v: "54" },
          { k: "SCI", v: "56" },
          { k: "SOC", v: "57" },
          { k: "ART", v: "62" },
        ],
      },
    ];

    let manual = 0;
    let manualLockUntil = 0;
    canvas.addEventListener("click", (e) => {
      const r = canvas.getBoundingClientRect();
      const relX = e.clientX - r.left;
      const relY = e.clientY - r.top;
      if (relY < 42) {
        const hit = Math.floor((relX - 14) / 86);
        if (hit >= 0 && hit < stories.length) {
          manual = hit;
          manualLockUntil = performance.now() + 7000;
          return;
        }
      }
      manual = (manual + 1) % stories.length;
      manualLockUntil = performance.now() + 7000;
    });

    // 1. Illustrated Parents' Education Icon (Graduation Cap / Diploma / Book)
    function drawParentsEdIcon(ctx, cx, cy, mode, col) {
      ctx.save();
      ctx.translate(cx, cy);
      if (mode === "high") {
        // Graduation mortarboard cap
        ctx.fillStyle = col;
        ctx.beginPath();
        ctx.moveTo(0, -13);
        ctx.lineTo(18, -4);
        ctx.lineTo(0, 5);
        ctx.lineTo(-18, -4);
        ctx.closePath();
        ctx.fill();
        ctx.fillStyle = "#0F766E";
        ctx.fillRect(-9, 2, 18, 7.5);
        ctx.strokeStyle = "#FACC15";
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        ctx.moveTo(15, -2);
        ctx.lineTo(15, 9);
        ctx.stroke();
      } else if (mode === "mid") {
        // Rolled Diploma Certificate with ribbon
        ctx.fillStyle = "#E0E7FF";
        ctx.strokeStyle = col;
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.roundRect(-15, -7, 30, 14, 6);
        ctx.fill();
        ctx.stroke();
        ctx.fillStyle = col;
        ctx.fillRect(-3, -7, 6, 14);
        ctx.beginPath();
        ctx.arc(0, 7, 4, 0, Math.PI * 2);
        ctx.fill();
      } else {
        // Basic Primary Slate / Notebook
        ctx.fillStyle = "#475569";
        ctx.strokeStyle = col;
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        ctx.roundRect(-14, -11, 28, 22, 3);
        ctx.fill();
        ctx.stroke();
        ctx.strokeStyle = "#FDE68A";
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(-9, -4); ctx.lineTo(8, -4);
        ctx.moveTo(-9, 1);  ctx.lineTo(5, 1);
        ctx.moveTo(-9, 6);  ctx.lineTo(2, 6);
        ctx.stroke();
      }
      ctx.restore();
    }

    // 2. Illustrated School Location Icon (Urban vs Semi-Urban vs Rural School + BD Flag)
    function drawSchoolIcon(ctx, cx, cy, mode, col) {
      ctx.save();
      ctx.translate(cx, cy);
      if (mode === "high") {
        ctx.fillStyle = "#334155";
        ctx.beginPath();
        ctx.roundRect(-18, -9, 36, 23, 3);
        ctx.fill();
        ctx.fillStyle = "#475569";
        ctx.fillRect(-11, -16, 22, 8);
        ctx.fillStyle = "#FDE68A";
        for (let wx = -13; wx <= 8; wx += 7.5) {
          ctx.fillRect(wx, -5, 4.5, 4.5);
          ctx.fillRect(wx, 3, 4.5, 4.5);
        }
        ctx.fillStyle = col;
        ctx.fillRect(-3.5, 8, 7, 6);
      } else if (mode === "mid") {
        ctx.fillStyle = "#475569";
        ctx.beginPath();
        ctx.roundRect(-18, -5, 36, 19, 3);
        ctx.fill();
        ctx.fillStyle = "#64748B";
        ctx.beginPath();
        ctx.moveTo(-21, -5);
        ctx.lineTo(0, -15);
        ctx.lineTo(21, -5);
        ctx.closePath();
        ctx.fill();
        ctx.fillStyle = "#CBD5E1";
        ctx.fillRect(-13, 0, 5.5, 5.5);
        ctx.fillRect(7.5, 0, 5.5, 5.5);
        ctx.fillStyle = col;
        ctx.fillRect(-3.5, 4, 7, 10);
      } else {
        ctx.fillStyle = "#78716C";
        ctx.fillRect(-16, -2, 32, 16);
        ctx.fillStyle = "#94A3B8";
        ctx.beginPath();
        ctx.moveTo(-20, -2);
        ctx.lineTo(0, -13);
        ctx.lineTo(20, -2);
        ctx.closePath();
        ctx.fill();
        ctx.fillStyle = "#44403C";
        ctx.fillRect(-10, 4, 6.5, 10);
        ctx.fillStyle = "#FDE68A";
        ctx.fillRect(4, 2, 6, 5.5);
      }
      // Mini Bangladesh Flag
      ctx.strokeStyle = "#CBD5E1";
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.moveTo(15, -9);
      ctx.lineTo(15, -22);
      ctx.stroke();
      ctx.fillStyle = "#006A4E";
      ctx.fillRect(15, -22, 10, 6.5);
      ctx.fillStyle = "#F42A41";
      ctx.beginPath();
      ctx.arc(19.5, -18.8, 2, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    }

    // 3. Illustrated Family Size Icon (Small 3-4 vs Medium 5-6 vs Large 7+)
    function drawGroupIcon(ctx, cx, cy, mode, col) {
      ctx.save();
      ctx.translate(cx, cy);
      const drawPerson = (px, py, s, fill) => {
        ctx.fillStyle = fill;
        ctx.beginPath();
        ctx.arc(px, py - 5 * s, 3.8 * s, 0, Math.PI * 2);
        ctx.fill();
        ctx.beginPath();
        ctx.roundRect(px - 4.6 * s, py + 0.5 * s, 9.2 * s, 10 * s, [4.5 * s, 4.5 * s, 2, 2]);
        ctx.fill();
      };
      if (mode === "high") {
        // Small nuclear family (3 figures)
        drawPerson(-9, 1, 0.95, col);
        drawPerson(0, 3, 0.8, "#5EEAD4");
        drawPerson(9, 1, 0.95, col);
      } else if (mode === "mid") {
        // Medium family (4 figures)
        drawPerson(-12, 1, 0.85, col);
        drawPerson(-4, 2.5, 0.78, "#A5B4FC");
        drawPerson(4, 2.5, 0.78, "#A5B4FC");
        drawPerson(12, 1, 0.85, col);
      } else {
        // Large joint household (5 tightly grouped figures)
        drawPerson(-14, 1, 0.78, col);
        drawPerson(-7, 2.5, 0.72, "#FCD34D");
        drawPerson(0, 1, 0.78, col);
        drawPerson(7, 2.5, 0.72, "#FCD34D");
        drawPerson(14, 1, 0.78, col);
      }
      ctx.restore();
    }

    return (t) => {
      const { ctx, w, h } = setupHiDPI(canvas);
      const th = theme();
      ctx.fillStyle = th.bg;
      ctx.fillRect(0, 0, w, h);

      const autoShift =
        prefersReduced || performance.now() < manualLockUntil
          ? 0
          : Math.floor(t / 4.4);
      const idx = (manual + autoShift) % stories.length;
      const st = stories[idx];
      const pad = 14;

      const amb = ctx.createRadialGradient(w * 0.56, h * 0.5, 8, w * 0.56, h * 0.5, w * 0.45);
      amb.addColorStop(0, st.color + "1E");
      amb.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = amb;
      ctx.fillRect(0, 0, w, h);

      // Top Story Switcher Pills
      const tabLabels = ["High Tier", "Mid Tier", "At-Risk"];
      let tx = pad;
      tabLabels.forEach((lbl, i) => {
        const act = i === idx;
        const c = stories[i].color;
        ctx.fillStyle = act ? c + "22" : th.surface;
        ctx.strokeStyle = act ? c : th.border;
        ctx.lineWidth = act ? 1.3 : 1;
        ctx.beginPath();
        ctx.roundRect(tx, 12, 80, 22, 999);
        ctx.fill();
        ctx.stroke();

        ctx.fillStyle = act ? c : th.sub;
        ctx.font = "600 9px 'Geist Mono', monospace";
        ctx.textAlign = "center";
        ctx.fillText(lbl, tx + 40, 26);
        tx += 86;
      });

      ctx.textAlign = "right";
      ctx.fillStyle = th.sub;
      ctx.font = "600 9.5px 'Geist Mono', monospace";
      ctx.fillText("n = 8,599 · RF 97.97%", w - pad, 26);

      // 3-Column Illustrated Story Flow
      const leftX = pad;
      const cardW = Math.min(176, w * 0.36);
      const rowYs = [h * 0.29, h * 0.51, h * 0.73];
      const lensX = w * 0.55;
      const lensY = h * 0.51;

      rowYs.forEach((ry, rIdx) => {
        const sx = leftX + cardW;
        ctx.strokeStyle = st.color + "44";
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(sx, ry);
        ctx.bezierCurveTo(sx + 34, ry, lensX - 38, lensY, lensX - 28, lensY);
        ctx.stroke();

        if (!prefersReduced) {
          const u = (t * 0.65 + rIdx * 0.33) % 1;
          const inv = 1 - u;
          const px =
            inv * inv * inv * sx +
            3 * inv * inv * u * (sx + 34) +
            3 * inv * u * u * (lensX - 38) +
            u * u * u * (lensX - 28);
          const py =
            inv * inv * inv * ry +
            3 * inv * inv * u * ry +
            3 * inv * u * u * lensY +
            u * u * u * lensY;
          ctx.fillStyle = st.color;
          ctx.shadowColor = st.color;
          ctx.shadowBlur = 8;
          ctx.beginPath();
          ctx.arc(px, py, 3.2, 0, Math.PI * 2);
          ctx.fill();
          ctx.shadowBlur = 0;
        }
      });

      const repX = w * 0.66;
      const repW = w - repX - pad;
      ctx.strokeStyle = st.color + "77";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(lensX + 28, lensY);
      ctx.lineTo(repX, lensY);
      ctx.stroke();
      if (!prefersReduced) {
        const u2 = (t * 0.9) % 1;
        const ox = lensX + 28 + u2 * (repX - (lensX + 28));
        ctx.fillStyle = st.color;
        ctx.beginPath();
        ctx.arc(ox, lensY, 3.5, 0, Math.PI * 2);
        ctx.fill();
      }

      // Draw Left 3 Cards: Parents' Education, School Location, Study Group
      const factors = [
        { draw: (cx, cy) => drawParentsEdIcon(ctx, cx, cy, st.id, st.color), lbl: st.parentLabel, sub: st.parentSub, y: rowYs[0] },
        { draw: (cx, cy) => drawSchoolIcon(ctx, cx, cy, st.id, st.color), lbl: st.locLabel, sub: st.locSub, y: rowYs[1] },
        { draw: (cx, cy) => drawGroupIcon(ctx, cx, cy, st.id, st.color), lbl: st.groupLabel, sub: st.groupSub, y: rowYs[2] },
      ];
      factors.forEach((f, i) => {
        const bob = prefersReduced ? 0 : Math.sin(t * 1.8 + i) * 1.5;
        ctx.fillStyle = th.surface;
        ctx.strokeStyle = th.border;
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.roundRect(leftX, f.y - 26 + bob, cardW, 52, 11);
        ctx.fill();
        ctx.stroke();

        f.draw(leftX + 28, f.y + 1 + bob);
        ctx.textAlign = "left";
        ctx.fillStyle = th.text;
        ctx.font = "600 10px 'Geist', sans-serif";
        ctx.fillText(f.lbl, leftX + 54, f.y - 2 + bob);
        ctx.fillStyle = th.sub;
        ctx.font = "500 8px 'Geist Mono', monospace";
        ctx.fillText(f.sub, leftX + 54, f.y + 11 + bob);
      });

      // Center: Rotating ML Decision Lens (RF 97.97% + K-Means)
      ctx.save();
      ctx.translate(lensX, lensY);
      ctx.fillStyle = th.surface;
      ctx.strokeStyle = st.color;
      ctx.lineWidth = 2;
      ctx.shadowColor = st.color;
      ctx.shadowBlur = 14;
      ctx.beginPath();
      ctx.arc(0, 0, 27, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.shadowBlur = 0;

      ctx.rotate(prefersReduced ? 0 : t * 0.7);
      ctx.setLineDash([5, 5]);
      ctx.strokeStyle = st.color + "88";
      ctx.lineWidth = 1.4;
      ctx.beginPath();
      ctx.arc(0, 0, 34, 0, Math.PI * 2);
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.restore();

      ctx.textAlign = "center";
      ctx.fillStyle = st.color;
      ctx.font = "700 8.5px 'Geist Mono', monospace";
      ctx.fillText("97.9%", lensX, lensY - 1);
      ctx.fillStyle = th.sub;
      ctx.font = "600 7px 'Geist Mono', monospace";
      ctx.fillText("RF+KM", lensX, lensY + 9);

      // Right: Illustrated Student Report Card / Marksheet
      const repTop = h * 0.19;
      const repH = h * 0.64;
      ctx.fillStyle = th.surface;
      ctx.strokeStyle = st.color + "88";
      ctx.lineWidth = 1.4;
      ctx.beginPath();
      ctx.roundRect(repX, repTop, repW, repH, 14);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = st.color + "1A";
      ctx.beginPath();
      ctx.roundRect(repX + 1, repTop + 1, repW - 2, 34, [13, 13, 0, 0]);
      ctx.fill();

      ctx.textAlign = "left";
      ctx.fillStyle = st.color;
      ctx.font = "700 8.5px 'Geist Mono', monospace";
      ctx.fillText("PREDICTED REPORT CARD", repX + 12, repTop + 15);
      ctx.fillStyle = th.text;
      ctx.font = "700 10px 'Geist', sans-serif";
      ctx.fillText(st.badge, repX + 12, repTop + 28);

      // Grade Stamp Circle
      const gx = repX + repW - 28;
      const gy = repTop + 62;
      ctx.fillStyle = st.color + "22";
      ctx.strokeStyle = st.color;
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.arc(gx, gy, 17, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.textAlign = "center";
      ctx.fillStyle = st.color;
      ctx.font = "700 13px 'Geist', sans-serif";
      ctx.fillText(st.grade, gx, gy + 5);

      ctx.textAlign = "left";
      ctx.fillStyle = th.text;
      ctx.font = "700 26px 'Newsreader', serif";
      ctx.fillText(st.score, repX + 12, repTop + 70);
      ctx.fillStyle = th.sub;
      ctx.font = "600 9px 'Geist Mono', monospace";
      ctx.fillText("MEAN SCORE / 100", repX + 12, repTop + 84);

      let sy = repTop + 104;
      st.subjects.forEach((sb) => {
        ctx.textAlign = "left";
        ctx.fillStyle = th.sub;
        ctx.font = "600 8.5px 'Geist Mono', monospace";
        ctx.fillText(sb.k, repX + 12, sy);

        const barX = repX + 42;
        const barW = Math.max(30, repW - 78);
        ctx.fillStyle = th.surfaceAlt;
        ctx.beginPath();
        ctx.roundRect(barX, sy - 6.5, barW, 5.5, 3);
        ctx.fill();
        ctx.fillStyle = st.color;
        ctx.beginPath();
        ctx.roundRect(barX, sy - 6.5, barW * (Number(sb.v) / 100), 5.5, 3);
        ctx.fill();

        ctx.textAlign = "right";
        ctx.fillStyle = th.text;
        ctx.font = "600 8.5px 'Geist Mono', monospace";
        ctx.fillText(sb.v, repX + repW - 12, sy);
        sy += 17;
      });

      // Bottom Story Caption Bar
      ctx.fillStyle = th.chipBg;
      ctx.strokeStyle = st.color + "66";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.roundRect(pad, h - 40, w - pad * 2, 28, 9);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = st.color;
      ctx.beginPath();
      ctx.arc(pad + 12, h - 26, 3.5, 0, Math.PI * 2);
      ctx.fill();

      ctx.textAlign = "left";
      ctx.fillStyle = th.text;
      ctx.font = "500 10px 'Geist', sans-serif";
      ctx.fillText(st.caption, pad + 24, h - 22.5);
    };
  }

  /* =====================================================================
     4. SMART CAR RENTAL — Sleek Illustrated Smart Parking & IoT Rental Bay
        No graph grid: asphalt bay, parking stalls, MFRC522 RFID kiosk +
        blue keyfob, striped SG90 barrier, IR1/IR2 tripwires, detailed
        top-down sports car, tracking ESP32-CAM cone, I2C LCD & GPS HUD.
        Click to toggle Authorized Rental <-> Theft Alert mode.
     ===================================================================== */
  function createSmartCarDemo(canvas) {
    let manualAlert = null;
    let manualStart = 0;
    let manualUntil = 0;

    canvas.addEventListener("click", (e) => {
      const r = canvas.getBoundingClientRect();
      const relX = e.clientX - r.left;
      const relY = e.clientY - r.top;
      const now = performance.now() * 0.001;
      if (relY < 42) {
        if (relX < 135) manualAlert = false;
        else if (relX < 255) manualAlert = true;
        else manualAlert = !manualAlert;
      } else {
        manualAlert = manualAlert === null ? true : !manualAlert;
      }
      manualStart = now;
      manualUntil = now + 7.5;
    });

    function drawSportsCar(ctx, cx, cy, col, braking) {
      ctx.save();
      ctx.translate(cx, cy);
      // Soft ground drop shadow
      ctx.fillStyle = "rgba(0,0,0,0.45)";
      ctx.beginPath();
      ctx.roundRect(-30, -14, 62, 32, 10);
      ctx.fill();

      // Headlight beams
      const hl = ctx.createLinearGradient(28, 0, 88, 0);
      hl.addColorStop(0, "rgba(254,240,138,0.34)");
      hl.addColorStop(1, "rgba(254,240,138,0)");
      ctx.fillStyle = hl;
      ctx.beginPath();
      ctx.moveTo(28, -11);
      ctx.lineTo(88, -24);
      ctx.lineTo(88, 24);
      ctx.lineTo(28, 11);
      ctx.closePath();
      ctx.fill();

      // 4 tires peeking out
      ctx.fillStyle = "#0F172A";
      [[-20, -16], [14, -16], [-20, 12], [14, 12]].forEach(([wx, wy]) => {
        ctx.beginPath();
        ctx.roundRect(wx, wy, 10, 4.5, 2);
        ctx.fill();
      });

      // Sleek sculpted body
      const bodyGrad = ctx.createLinearGradient(-30, -14, 30, 14);
      bodyGrad.addColorStop(0, "#B91C1C");
      bodyGrad.addColorStop(0.5, col);
      bodyGrad.addColorStop(1, "#DC2626");
      ctx.fillStyle = bodyGrad;
      ctx.beginPath();
      ctx.roundRect(-30, -14, 60, 28, 9);
      ctx.fill();

      // Hood racing accents
      ctx.strokeStyle = "rgba(255,255,255,0.22)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(8, -8); ctx.lineTo(24, -7);
      ctx.moveTo(8, 8);  ctx.lineTo(24, 7);
      ctx.stroke();

      // Dark tinted windshield + roof + rear glass
      ctx.fillStyle = "#0F172A";
      ctx.beginPath();
      ctx.roundRect(-14, -10.5, 27, 21, 6);
      ctx.fill();
      // Windshield sheen
      ctx.fillStyle = "rgba(148,163,184,0.28)";
      ctx.beginPath();
      ctx.moveTo(6, -8.5);
      ctx.lineTo(12, -7.5);
      ctx.lineTo(12, 7.5);
      ctx.lineTo(6, 8.5);
      ctx.closePath();
      ctx.fill();

      // Rear carbon spoiler
      ctx.fillStyle = "#1E293B";
      ctx.fillRect(-29, -12, 4, 24);

      // Front LED headlights
      ctx.fillStyle = "#FEF08A";
      ctx.fillRect(27, -11, 3, 5);
      ctx.fillRect(27, 6, 3, 5);

      // Brake lights glow red when stopped at gate
      if (braking) {
        ctx.fillStyle = "#FF2E4C";
        ctx.shadowColor = "#FF2E4C";
        ctx.shadowBlur = 10;
        ctx.fillRect(-31, -11, 2.5, 6);
        ctx.fillRect(-31, 5, 2.5, 6);
        ctx.shadowBlur = 0;
      }
      ctx.restore();
    }

    return (t) => {
      const { ctx, w, h } = setupHiDPI(canvas);
      const th = theme();
      ctx.fillStyle = th.bg;
      ctx.fillRect(0, 0, w, h);

      const pad = 14;
      const trialDur = 6.2; // seconds per trial (Trial 1 = Authorized, Trial 2 = Auth Failed Alert)
      let alertMode = false;
      let cycle = 0.55;
      if (!prefersReduced) {
        if (manualAlert !== null && t < manualUntil) {
          alertMode = manualAlert;
          cycle = ((t - manualStart) / trialDur) % 1;
        } else {
          const trialIdx = Math.floor(t / trialDur) % 2;
          alertMode = trialIdx === 1;
          cycle = (t % trialDur) / trialDur;
        }
      }

      // Top Mode Pills (highlight active trial automatically; also clickable!)
      const modes = [
        { label: "Trial 1 · Authorized", active: !alertMode, col: "#10B981", x: pad, w: 128 },
        { label: "Trial 2 · Alert", active: alertMode, col: "#F43F5E", x: pad + 134, w: 108 },
      ];
      modes.forEach((m) => {
        ctx.fillStyle = m.active ? m.col + "22" : th.surface;
        ctx.strokeStyle = m.active ? m.col : th.border;
        ctx.lineWidth = m.active ? 1.3 : 1;
        ctx.beginPath();
        ctx.roundRect(m.x, 10, m.w, 22, 999);
        ctx.fill();
        ctx.stroke();

        ctx.fillStyle = m.active ? m.col : th.sub;
        ctx.font = "600 9px 'Geist Mono', monospace";
        ctx.textAlign = "center";
        ctx.fillText(m.label, m.x + m.w / 2, 24);
      });

      // Top-Right Compact GPS Pill
      ctx.textAlign = "right";
      ctx.fillStyle = "#38BDF8";
      ctx.font = "600 9px 'Geist Mono', monospace";
      ctx.fillText("NEO-6M · 23.8103°N 90.4125°E", w - pad, 24);

      // Smart Asphalt Lot Stage (Zero graph grid!)
      const lotTop = 44;
      const lotBottom = h - 46;
      const lotH = lotBottom - lotTop;
      const lotW = w - pad * 2;

      const asphaltGrad = ctx.createLinearGradient(0, lotTop, 0, lotBottom);
      asphaltGrad.addColorStop(0, th.light ? "#263042" : "#111726");
      asphaltGrad.addColorStop(0.5, th.light ? "#313D52" : "#182133");
      asphaltGrad.addColorStop(1, th.light ? "#263042" : "#111726");
      ctx.fillStyle = asphaltGrad;
      ctx.strokeStyle = th.border;
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.roundRect(pad, lotTop, lotW, lotH, 14);
      ctx.fill();
      ctx.stroke();

      // Marked Parking Stalls on upper-right of the smart bay
      const bayX = pad + lotW * 0.56;
      const bayY = lotTop + 12;
      const bayW = lotW * 0.40;
      const bayH = 56;
      ctx.strokeStyle = "rgba(255,255,255,0.18)";
      ctx.lineWidth = 1.4;
      ctx.beginPath();
      ctx.roundRect(bayX, bayY, bayW, bayH, 6);
      ctx.moveTo(bayX + bayW * 0.5, bayY);
      ctx.lineTo(bayX + bayW * 0.5, bayY + bayH);
      ctx.stroke();

      ctx.font = "600 8.5px 'Geist Mono', monospace";
      ctx.textAlign = "center";
      ctx.fillStyle = "rgba(255,255,255,0.34)";
      ctx.fillText("BAY P-01", bayX + bayW * 0.25, bayY + 14);
      ctx.fillText("BAY P-02", bayX + bayW * 0.75, bayY + 14);

      // Parked black sports car sitting cleanly inside BAY P-02 (matches your real prototype!)
      ctx.save();
      ctx.translate(bayX + bayW * 0.75, bayY + 35);
      ctx.fillStyle = "#0F172A";
      ctx.strokeStyle = "rgba(148,163,184,0.35)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.roundRect(-24, -10, 48, 20, 7);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#1E293B";
      ctx.beginPath();
      ctx.roundRect(-10, -7, 20, 14, 4);
      ctx.fill();
      ctx.restore();

      // Main Drive Lane (lower half of lot)
      const laneY = lotTop + lotH * 0.67;
      ctx.strokeStyle = "rgba(250,204,21,0.3)";
      ctx.lineWidth = 1.4;
      ctx.setLineDash([12, 10]);
      ctx.beginPath();
      ctx.moveTo(pad + 18, laneY);
      ctx.lineTo(pad + lotW - 18, laneY);
      ctx.stroke();
      ctx.setLineDash([]);

      // Determine Vehicle Kinematics & Gate States
      const gateX = pad + lotW * 0.43;
      const ir1X = gateX - 24;
      const ir2X = gateX + 48;

      let carX = pad + lotW * 0.16;
      let granted = false;
      let gateLift = 0;
      let rfidTap = false;
      let alarmActive = false;
      let braking = false;

      if (!alertMode) {
        rfidTap = cycle >= 0.08 && cycle < 0.28;
        granted = cycle >= 0.22;
        gateLift = granted ? Math.min(1, (cycle - 0.22) / 0.14) : 0;
        if (cycle < 0.34) {
          carX = pad + lotW * 0.18;
          braking = true;
        } else {
          const driveFrac = Math.min(1, (cycle - 0.34) / 0.52);
          carX = pad + lotW * (0.18 + driveFrac * 0.66);
          braking = driveFrac > 0.92;
        }
      } else {
        // Trial 2: Unregistered RFID tag taps -> Authorization Fails -> Red Alert & Buzzer!
        rfidTap = cycle >= 0.08 && cycle < 0.28;
        const creep = Math.min(1, cycle / 0.24);
        carX = pad + lotW * (0.16 + creep * 0.14);
        braking = true;
        alarmActive = cycle >= 0.24;
      }

      const ir1Broken = Math.abs(carX - ir1X) < 34;
      const ir2Broken = Math.abs(carX - ir2X) < 34;

      // Draw Visible IR1 Entry & IR2 Exit Laser Tripwires across drive lane
      const drawIR = (ix, label, broken, danger) => {
        const col = danger ? "#F43F5E" : broken ? "#F59E0B" : "rgba(56,189,248,0.45)";
        ctx.save();
        ctx.setLineDash([3, 3]);
        ctx.strokeStyle = col;
        ctx.lineWidth = broken || danger ? 2 : 1.2;
        ctx.beginPath();
        ctx.moveTo(ix, laneY - 34);
        ctx.lineTo(ix, laneY + 34);
        ctx.stroke();
        ctx.restore();

        ctx.fillStyle = col;
        ctx.beginPath();
        ctx.arc(ix, laneY - 34, 3, 0, Math.PI * 2);
        ctx.arc(ix, laneY + 34, 3, 0, Math.PI * 2);
        ctx.fill();

        ctx.font = "600 8px 'Geist Mono', monospace";
        ctx.textAlign = "center";
        ctx.fillStyle = broken || danger ? col : "rgba(255,255,255,0.42)";
        ctx.fillText(label, ix, laneY + 46);
      };

      drawIR(ir1X, "IR1 ENTRY", ir1Broken, alarmActive);
      drawIR(ir2X, "IR2 EXIT", ir2Broken, false);

      // Mounted Pan-Tilt ESP32-CAM Dome (top-left of bay) actively tracking the car!
      const camX = pad + 30;
      const camY = lotTop + 28;
      const panAng = Math.atan2(laneY - camY, carX - camX);
      const camCol = alarmActive ? "#F43F5E" : "#38BDF8";
      const cone = ctx.createRadialGradient(camX, camY, 4, camX, camY, 175);
      cone.addColorStop(0, alarmActive ? "rgba(244,63,94,0.34)" : "rgba(56,189,248,0.28)");
      cone.addColorStop(1, "rgba(56,189,248,0)");
      ctx.fillStyle = cone;
      ctx.beginPath();
      ctx.moveTo(camX, camY);
      ctx.arc(camX, camY, 175, panAng - 0.24, panAng + 0.24);
      ctx.closePath();
      ctx.fill();

      ctx.fillStyle = "#0F172A";
      ctx.strokeStyle = camCol;
      ctx.lineWidth = 1.6;
      ctx.beginPath();
      ctx.arc(camX, camY, 11, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = camCol;
      ctx.beginPath();
      ctx.arc(camX + Math.cos(panAng) * 4, camY + Math.sin(panAng) * 4, 3.5, 0, Math.PI * 2);
      ctx.fill();
      ctx.font = "600 8px 'Geist Mono', monospace";
      ctx.textAlign = "left";
      ctx.fillStyle = camCol;
      ctx.fillText("ESP32-CAM", camX + 16, camY + 3);

      // Physical Mounted 16x2 Backlit LCD/LED Screen right above MFRC522 kiosk (matches real prototype!)
      const mins = Math.floor(cycle * 36);
      const fare = 120 + mins * 8;
      const lcdW = 114;
      const lcdH = 34;
      const lcdX = gateX - lcdW / 2;
      const lcdY = lotTop + 12;

      // Dark PCB module frame + 4 corner brass mounting holes
      ctx.fillStyle = "#0B1220";
      ctx.strokeStyle = alarmActive ? "#F43F5E" : granted ? "#10B981" : "#38BDF8";
      ctx.lineWidth = 1.3;
      ctx.beginPath();
      ctx.roundRect(lcdX, lcdY, lcdW, lcdH, 6);
      ctx.fill();
      ctx.stroke();

      // Corner screw dots
      ctx.fillStyle = "#94A3B8";
      [[4, 4], [lcdW - 4, 4], [4, lcdH - 4], [lcdW - 4, lcdH - 4]].forEach(([sx, sy]) => {
        ctx.beginPath();
        ctx.arc(lcdX + sx, lcdY + sy, 1.4, 0, Math.PI * 2);
        ctx.fill();
      });

      // Glowing backlit character screen inside the PCB bezel
      const flash = alarmActive && !prefersReduced && Math.floor(t * 6) % 2 === 0;
      ctx.fillStyle = alarmActive
        ? flash
          ? "#991B1B"
          : "#450A0A"
        : granted
        ? "#064E3B"
        : "#0C2A4D";
      ctx.beginPath();
      ctx.roundRect(lcdX + 7, lcdY + 4.5, lcdW - 14, lcdH - 9, 3);
      ctx.fill();

      // 2-line LED/LCD character readout
      ctx.font = "700 8px 'Geist Mono', monospace";
      ctx.textAlign = "center";
      ctx.fillStyle = alarmActive ? "#FECACA" : granted ? "#6EE7B7" : "#7DD3FC";
      const line1 = alarmActive
        ? "! AUTH FAILED !"
        : granted
        ? "ACCESS GRANTED"
        : "TAP RFID CARD";
      const line2 = alarmActive
        ? "RED ALERT · LOCKED"
        : granted
        ? `BDT ${fare}  (${String(mins).padStart(2, "0")}m)`
        : "GATE LOCKED";
      ctx.fillText(line1, gateX, lcdY + 14.5);
      ctx.fillText(line2, gateX, lcdY + 25.5);

      // MFRC522 RFID Kiosk Island
      const kioskY = laneY - 62;
      ctx.fillStyle = "#0F172A";
      ctx.strokeStyle = alarmActive ? "#F43F5E" : granted ? "#10B981" : "#38BDF8";
      ctx.lineWidth = 1.6;
      ctx.beginPath();
      ctx.roundRect(gateX - 20, kioskY, 40, 26, 7);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = alarmActive ? "#F43F5E" : granted ? "#10B981" : "#38BDF8";
      ctx.font = "700 8px 'Geist Mono', monospace";
      ctx.textAlign = "center";
      ctx.fillText("MFRC522", gateX, kioskY + 15.5);

      // Animated RF Wave Pulse or Red Alarm Ripple
      if ((rfidTap || alarmActive) && !prefersReduced) {
        const rr = 14 + ((t * 36) % 26);
        ctx.strokeStyle = alarmActive ? "#F43F5E" : "#10B981";
        ctx.lineWidth = 1.8;
        ctx.globalAlpha = Math.max(0.1, 1 - (rr - 14) / 26);
        ctx.beginPath();
        ctx.arc(gateX, kioskY + 13, rr, 0, Math.PI * 2);
        ctx.stroke();
        ctx.globalAlpha = 1;
      }

      // Animated RFID Keyfob tapping reader (Blue = Valid Tag on Trial 1, Red = Invalid Tag on Trial 2)
      if (cycle < 0.34) {
        const tapSlide = rfidTap ? Math.sin(((cycle - 0.08) / 0.2) * Math.PI) * 18 : 0;
        ctx.fillStyle = alertMode ? "#DC2626" : "#2563EB";
        ctx.beginPath();
        ctx.ellipse(gateX - 38 + tapSlide, kioskY + 13, 10, 6.5, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.strokeStyle = alertMode ? "#FCA5A5" : "#93C5FD";
        ctx.lineWidth = 1.2;
        ctx.stroke();
      }

      // Striped SG90 Servo Barrier Arm
      ctx.save();
      ctx.translate(gateX, laneY - 34);
      ctx.rotate(-gateLift * (Math.PI / 2.05));
      ctx.fillStyle = "#F8FAFC";
      ctx.beginPath();
      ctx.roundRect(-2.5, 0, 5, 68, 2.5);
      ctx.fill();
      ctx.fillStyle = granted ? "#10B981" : "#EF4444";
      for (let sy = 8; sy < 62; sy += 16) {
        ctx.fillRect(-2.5, sy, 5, 7);
      }
      ctx.restore();

      // Detailed Red Sports Car driving through the smart bay
      drawSportsCar(ctx, carX, laneY, "#EF4444", braking);

      // Bottom Authentic Green/Red Backlit 16x2 I2C LCD Status Strip
      const lcdCol = alarmActive ? "#F43F5E" : granted ? "#10B981" : "#F59E0B";
      ctx.fillStyle = alarmActive
        ? "rgba(69,10,10,0.9)"
        : th.light
        ? "#0F172A"
        : "rgba(9,16,24,0.92)";
      ctx.strokeStyle = lcdCol + "88";
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.roundRect(pad, h - 38, w - pad * 2, 28, 9);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = lcdCol;
      ctx.beginPath();
      ctx.arc(pad + 13, h - 24, 3.5, 0, Math.PI * 2);
      ctx.fill();

      const lcdText = alarmActive
        ? "I2C LCD: UNAUTHORIZED ENTRY · ALARM & BUZZER ACTIVE"
        : granted
        ? `I2C LCD: ACCESS GRANTED · DURATION ${String(mins).padStart(2, "0")}m · FARE BDT ${fare}`
        : "I2C LCD: TAP RFID KEYFOB AT GATE TO UNLOCK VEHICLE";

      ctx.font = "600 9.5px 'Geist Mono', monospace";
      ctx.textAlign = "left";
      ctx.fillStyle = alarmActive ? "#FCA5A5" : "#E2E8F0";
      ctx.fillText(lcdText, pad + 24, h - 20.5);
    };
  }

  /* =====================================================================
     5. HIGHWAY SURFER — Playable & Auto-Pilot 3D PyOpenGL Endless Runner
        ONLY Barriers (High Overhead Striped Gates -> Sideways Slide;
        Low Road Barriers -> Parabolic Jump) + Lane Switch + 2x Boost
     ===================================================================== */
  function createHighwaySurferDemo(canvas) {
    let targetLane = 1;
    let currentLane = 1;
    let manualUntil = 0;
    let jumpStart = -10;
    let slideStart = -10;
    const jumpDur = 0.68;
    const slideDur = 0.68;

    const triggerJump = (nowSec) => {
      if (nowSec - jumpStart > jumpDur * 0.85) jumpStart = nowSec;
    };
    const triggerSlide = (nowSec) => {
      if (nowSec - slideStart > slideDur * 0.85) slideStart = nowSec;
    };

    // Interactive on-canvas bottom controls + click-to-steer
    canvas.addEventListener("click", (e) => {
      const r = canvas.getBoundingClientRect();
      const x = e.clientX - r.left;
      const y = e.clientY - r.top;
      const nowSec = performance.now() * 0.001;
      manualUntil = nowSec + 4.5;

      // Bottom control strip hit zones
      if (y > r.height - 46) {
        const bw = 58;
        const startX = (r.width - bw * 4 - 18) / 2;
        const idx = Math.floor((x - startX) / (bw + 6));
        if (idx === 0) targetLane = Math.max(0, targetLane - 1);
        else if (idx === 1) triggerJump(nowSec);
        else if (idx === 2) triggerSlide(nowSec);
        else if (idx === 3) targetLane = Math.min(2, targetLane + 1);
        return;
      }

      const rel = x / Math.max(1, r.width);
      if (rel < 0.35) targetLane = Math.max(0, targetLane - 1);
      else if (rel > 0.65) targetLane = Math.min(2, targetLane + 1);
      else triggerJump(nowSec);
    });

    // Only Barriers: "high" = overhead striped gate (slide under), "low" = road barrier (jump over)
    const barriers = [
      { lane: 1, z: 0.14, kind: "low" },
      { lane: 0, z: 0.44, kind: "high" },
      { lane: 2, z: 0.66, kind: "low" },
      { lane: 1, z: 0.88, kind: "high" },
    ];

    return (t) => {
      const { ctx, w, h } = setupHiDPI(canvas);
      ctx.fillStyle = "#060811";
      ctx.fillRect(0, 0, w, h);

      const nowSec = performance.now() * 0.001;
      const horizonY = h * 0.30;
      const vpX = w * 0.5;
      const roadHalfBottom = w * 0.44;
      const roadHalfTop = w * 0.11;

      // Periodic 2x Turbo Boost burst (every ~9s for 2.2s, matching boost_duration=2.0)
      const isBoost = !prefersReduced && t % 9.0 > 6.6;
      const speedMult = isBoost ? 1.55 : 1.0;
      const worldPhase = prefersReduced ? 0 : t * 0.34 * speedMult;

      // Dusk sky & subtle city skyline silhouette on horizon
      const sky = ctx.createLinearGradient(0, 0, 0, horizonY);
      sky.addColorStop(0, "#05070F");
      sky.addColorStop(1, isBoost ? "#2E1065" : "#17142B");
      ctx.fillStyle = sky;
      ctx.fillRect(0, 0, w, horizonY);

      const hGlow = ctx.createRadialGradient(vpX, horizonY, 6, vpX, horizonY, w * 0.45);
      hGlow.addColorStop(0, isBoost ? "rgba(245,158,11,0.34)" : "rgba(168,85,247,0.34)");
      hGlow.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = hGlow;
      ctx.fillRect(0, 0, w, h);

      // Subtle skyline blocks on horizon
      ctx.fillStyle = "rgba(15,23,42,0.75)";
      const bldgs = [
        [0.06, 22, 26], [0.13, 18, 36], [0.21, 24, 20], [0.30, 16, 30],
        [0.68, 20, 28], [0.76, 26, 38], [0.85, 18, 22], [0.91, 22, 30],
      ];
      bldgs.forEach(([fx, bw, bh]) => {
        ctx.fillRect(fx * w, horizonY - bh, bw, bh);
      });

      // Perspective 3-lane highway asphalt
      ctx.beginPath();
      ctx.moveTo(vpX - roadHalfTop, horizonY);
      ctx.lineTo(vpX + roadHalfTop, horizonY);
      ctx.lineTo(vpX + roadHalfBottom, h);
      ctx.lineTo(vpX - roadHalfBottom, h);
      ctx.closePath();
      const roadGrad = ctx.createLinearGradient(0, horizonY, 0, h);
      roadGrad.addColorStop(0, "#1A1E2C");
      roadGrad.addColorStop(1, "#2A3042");
      ctx.fillStyle = roadGrad;
      ctx.fill();

      // Road glowing edge rails
      ctx.strokeStyle = isBoost ? "rgba(245,158,11,0.75)" : "rgba(168,85,247,0.6)";
      ctx.lineWidth = 1.8;
      ctx.beginPath();
      ctx.moveTo(vpX - roadHalfTop, horizonY);
      ctx.lineTo(vpX - roadHalfBottom, h);
      ctx.moveTo(vpX + roadHalfTop, horizonY);
      ctx.lineTo(vpX + roadHalfBottom, h);
      ctx.stroke();

      // Passing highway streetlights along both shoulders
      for (let i = 0; i < 5; i++) {
        const z = ((i / 5) + worldPhase * 1.15) % 1;
        const p = z * z;
        const y = horizonY + p * (h - horizonY);
        const half = roadHalfTop + p * (roadHalfBottom - roadHalfTop);
        const postH = 14 + p * 74;
        [-1, 1].forEach((side) => {
          const sx = vpX + side * (half + 6 + p * 14);
          ctx.strokeStyle = "rgba(148,163,184,0.38)";
          ctx.lineWidth = Math.max(1, 1 + p * 2);
          ctx.beginPath();
          ctx.moveTo(sx, y);
          ctx.lineTo(sx, y - postH);
          ctx.lineTo(sx - side * (4 + p * 14), y - postH);
          ctx.stroke();

          ctx.fillStyle = isBoost ? "#FDE047" : "#E9D5FF";
          ctx.beginPath();
          ctx.arc(sx - side * (4 + p * 14), y - postH, 1.5 + p * 2.5, 0, Math.PI * 2);
          ctx.fill();
        });
      }

      // Scrolling dashed white lane dividers
      ctx.save();
      ctx.setLineDash([7, 7]);
      ctx.lineDashOffset = prefersReduced ? 0 : -t * (isBoost ? 165 : 100);
      ctx.strokeStyle = "rgba(248,250,252,0.72)";
      ctx.lineWidth = 1.4;
      [-1 / 3, 1 / 3].forEach((f) => {
        ctx.beginPath();
        ctx.moveTo(vpX + f * roadHalfTop, horizonY);
        ctx.lineTo(vpX + f * roadHalfBottom, h);
        ctx.stroke();
      });
      ctx.restore();

      // Speed-streak lines during 2x Boost
      if (isBoost) {
        ctx.strokeStyle = "rgba(250,204,21,0.28)";
        ctx.lineWidth = 1.2;
        for (let s = 0; s < 8; s++) {
          const ang = (s / 8) * Math.PI * 2 + t * 2;
          const r1 = 35 + ((t * 220 + s * 40) % 120);
          ctx.beginPath();
          ctx.moveTo(vpX + Math.cos(ang) * r1, horizonY + Math.sin(ang) * r1 * 0.6);
          ctx.lineTo(vpX + Math.cos(ang) * (r1 + 26), horizonY + Math.sin(ang) * (r1 + 26) * 0.6);
          ctx.stroke();
        }
      }

      // Smart Auto-Pilot: automatically Jumps low barriers & Slides under overhead striped gates!
      if (!prefersReduced && nowSec > manualUntil) {
        barriers.forEach((b) => {
          const bz = (b.z + worldPhase) % 1;
          if (bz > 0.72 && bz < 0.86 && b.lane === targetLane) {
            if (b.kind === "low") {
              triggerJump(nowSec);
            } else {
              triggerSlide(nowSec);
            }
          }
        });
        // Occasionally weave lanes smoothly for variety
        if (Math.floor(t / 3.4) !== Math.floor((t - 0.02) / 3.4)) {
          const next = (targetLane + 1) % 3;
          targetLane = next;
        }
      }

      currentLane += (targetLane - currentLane) * 0.16;

      // Compute jump elevation & sideways slide angle (matching PyOpenGL jump & slide_rotation_angle!)
      const jumpAge = nowSec - jumpStart;
      const isJumping = !prefersReduced && jumpAge >= 0 && jumpAge <= jumpDur;
      const jumpNorm = isJumping ? Math.sin((jumpAge / jumpDur) * Math.PI) : 0;
      const jumpLift = jumpNorm * 58;

      const slideAge = nowSec - slideStart;
      const isSliding = !prefersReduced && slideAge >= 0 && slideAge <= slideDur;
      const slideNorm = isSliding ? Math.sin((slideAge / slideDur) * Math.PI) : 0;

      // Sort barriers back-to-front by depth
      const sorted = barriers
        .map((b) => ({ ...b, zNow: prefersReduced ? b.z : (b.z + worldPhase) % 1 }))
        .sort((a, b) => a.zNow - b.zNow);

      const drawBarrier = (b) => {
        const p = b.zNow * b.zNow;
        const y = horizonY + p * (h - horizonY);
        const half = roadHalfTop + p * (roadHalfBottom - roadHalfTop);
        const laneX = vpX + (b.lane - 1) * half * 0.66;
        const gw = 26 + p * 86;

        if (b.kind === "high") {
          // drawbarrier1: High Red/White Striped Overhead Gate (Slide Under!)
          const bannerH = 16 + p * 44;
          const clearance = 14 + p * 38;
          const topY = y - clearance - bannerH;

          ctx.strokeStyle = "#D4A373";
          ctx.lineWidth = Math.max(2, 1.6 + p * 3);
          ctx.beginPath();
          ctx.moveTo(laneX - gw / 2, y);
          ctx.lineTo(laneX - gw / 2, topY);
          ctx.moveTo(laneX + gw / 2, y);
          ctx.lineTo(laneX + gw / 2, topY);
          ctx.stroke();

          const stripes = 7;
          const sw = gw / stripes;
          for (let s = 0; s < stripes; s++) {
            ctx.fillStyle = s % 2 === 0 ? "#EF4444" : "#F8FAFC";
            ctx.fillRect(laneX - gw / 2 + s * sw, topY, sw + 0.5, bannerH);
          }
        } else {
          // drawbarrier2: Low Red/White Road Barrier (Jump Over!)
          const bh = 10 + p * 26;
          const stripes = 6;
          const sw = gw / stripes;
          ctx.fillStyle = "rgba(0,0,0,0.4)";
          ctx.fillRect(laneX - gw / 2, y - 2, gw, 4);
          for (let s = 0; s < stripes; s++) {
            ctx.fillStyle = s % 2 === 0 ? "#F59E0B" : "#1E293B";
            ctx.fillRect(laneX - gw / 2 + s * sw, y - bh, sw + 0.5, bh);
          }
          ctx.strokeStyle = "#FDE047";
          ctx.lineWidth = 1;
          ctx.strokeRect(laneX - gw / 2, y - bh, gw, bh);
        }
      };

      // Draw barriers behind the player (z < 0.88)
      sorted.filter((b) => b.zNow < 0.88).forEach(drawBarrier);

      // Draw Player Motorcycle + Rider (with parabolic Jump & 90° Sideways Slide!)
      const baseY = h - 68;
      const rx = vpX + (currentLane - 1) * roadHalfBottom * 0.64;
      const lean = (targetLane - currentLane) * 0.24 + slideNorm * 1.12;
      const bob = prefersReduced || isJumping ? 0 : Math.sin(t * 15) * 1.3;

      // Dynamic Ground Shadow (shrinks as bike jumps higher)
      ctx.fillStyle = `rgba(0,0,0,${0.48 - jumpNorm * 0.25})`;
      ctx.beginPath();
      ctx.ellipse(rx, baseY + 14, 18 * (1 - jumpNorm * 0.35), 6 * (1 - jumpNorm * 0.3), 0, 0, Math.PI * 2);
      ctx.fill();

      ctx.save();
      ctx.translate(rx, baseY - jumpLift + slideNorm * 10 + bob);
      ctx.rotate(lean);
      ctx.scale(1, 1 - slideNorm * 0.22);

      // Boost exhaust flame!
      if (isBoost) {
        ctx.fillStyle = "#F59E0B";
        ctx.shadowColor = "#F59E0B";
        ctx.shadowBlur = 12;
        ctx.beginPath();
        ctx.moveTo(-6, 16);
        ctx.lineTo(6, 16);
        ctx.lineTo(0, 32 + Math.sin(t * 30) * 6);
        ctx.closePath();
        ctx.fill();
        ctx.shadowBlur = 0;
      }

      // Rear Tire
      ctx.fillStyle = "#0F172A";
      ctx.beginPath();
      ctx.roundRect(-6, 0, 12, 20, 6);
      ctx.fill();
      // Red Motorcycle Fairing
      ctx.fillStyle = "#DC2626";
      ctx.beginPath();
      ctx.roundRect(-14, -14, 28, 24, 7);
      ctx.fill();
      ctx.fillStyle = "#FCA5A5";
      ctx.fillRect(-5, 6, 10, 3);
      // Blue Legs
      ctx.fillStyle = "#2563EB";
      ctx.fillRect(-12, -9, 6, 15);
      ctx.fillRect(6, -9, 6, 15);
      // Brown Jacket Torso
      ctx.fillStyle = "#B45309";
      ctx.beginPath();
      ctx.roundRect(-10, -30, 20, 22, 5);
      ctx.fill();
      // Head
      ctx.fillStyle = "#FDBA74";
      ctx.beginPath();
      ctx.arc(0, -38, 8, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();

      // Draw barriers that just passed in front of the player (z >= 0.88)
      sorted.filter((b) => b.zNow >= 0.88).forEach(drawBarrier);

      // Top HUD: Score + Active Stunt/Boost Indicator
      ctx.font = "600 11px 'Geist Mono', monospace";
      ctx.textAlign = "left";
      ctx.fillStyle = "#F8FAFC";
      ctx.fillText(`SCORE ${Math.floor(220 + (prefersReduced ? 0 : t * (isBoost ? 48 : 24)))}`, 14, 22);

      const stuntText = isBoost
        ? "2x BOOST ACTIVE"
        : isJumping
        ? "JUMPING BARRIER"
        : isSliding
        ? "SLIDING UNDER GATE"
        : nowSec < manualUntil
        ? "MANUAL PLAY"
        : "AUTO-PILOT · CLICK TO PLAY";
      const stuntCol = isBoost ? "#FACC15" : isJumping ? "#38BDF8" : isSliding ? "#2DD4BF" : "#C084FC";
      ctx.textAlign = "right";
      ctx.fillStyle = stuntCol;
      ctx.font = "600 10px 'Geist Mono', monospace";
      ctx.fillText(stuntText, w - 14, 22);

      // Compact Playable Control Pills at Bottom (←, ↑ JUMP, ↓ SLIDE, →)
      const btns = [
        { lbl: "<-", act: false },
        { lbl: "JUMP", act: isJumping },
        { lbl: "SLIDE", act: isSliding },
        { lbl: "->", act: false },
      ];
      const bw = 58;
      const startX = (w - (bw * 4 + 18)) / 2;
      btns.forEach((b, i) => {
        const bx = startX + i * (bw + 6);
        const by = h - 34;
        ctx.fillStyle = b.act ? "rgba(168,85,247,0.34)" : "rgba(9,14,26,0.82)";
        ctx.strokeStyle = b.act ? "#C084FC" : "rgba(148,163,184,0.3)";
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.roundRect(bx, by, bw, 24, 999);
        ctx.fill();
        ctx.stroke();

        ctx.textAlign = "center";
        ctx.fillStyle = b.act ? "#F8FAFC" : "#CBD5E1";
        ctx.font = "600 9.5px 'Geist Mono', monospace";
        ctx.fillText(b.lbl, bx + bw / 2, by + 15);
      });
    };
  }

  /* =====================================================================
     6. OBSTACLE ROBOT — Interactive Robotics Lab Test Arena + Crisp
        Enlarged Top-Down Model of YOUR Physical Wooden-Chassis Robot
        (Click anywhere in the arena to drop/move a wooden obstacle block!)
     ===================================================================== */
  function createObstacleRobotDemo(canvas) {
    let rx = 0.22;
    let ry = 0.56;
    let angle = -0.18;
    let wheelPhase = 0;
    const trail = [];
    const blocks = [
      { x: 0.48, y: 0.42, w: 46, h: 32, rot: 0.14 },
      { x: 0.74, y: 0.64, w: 44, h: 34, rot: -0.22 },
      { x: 0.34, y: 0.77, w: 42, h: 28, rot: 0.08 },
    ];

    // Click anywhere inside the lab arena to place a new wooden test block (keeps max 5)
    canvas.addEventListener("click", (e) => {
      const r = canvas.getBoundingClientRect();
      const nx = (e.clientX - r.left) / Math.max(1, r.width);
      const ny = (e.clientY - r.top) / Math.max(1, r.height);
      if (nx < 0.08 || nx > 0.92 || ny < 0.18 || ny > 0.88) return;
      if (Math.hypot((nx - rx) * r.width, (ny - ry) * r.height) < 52) return;
      blocks.push({ x: nx, y: ny, w: 42, h: 30, rot: (Math.random() - 0.5) * 0.5 });
      if (blocks.length > 5) blocks.shift();
    });

    function drawLabFloor(ctx, w, h, pad, arenaTop, arenaH, th) {
      // Sleek matte slate lab testing floor (no graph grid!)
      const floorGrad = ctx.createRadialGradient(w * 0.5, arenaTop + arenaH * 0.5, 20, w * 0.5, arenaTop + arenaH * 0.5, w * 0.6);
      if (th.light) {
        floorGrad.addColorStop(0, "#334155");
        floorGrad.addColorStop(1, "#1E293B");
      } else {
        floorGrad.addColorStop(0, "#162033");
        floorGrad.addColorStop(1, "#0B111E");
      }
      ctx.fillStyle = floorGrad;
      ctx.strokeStyle = th.border;
      ctx.lineWidth = 1.4;
      ctx.beginPath();
      ctx.roundRect(pad, arenaTop, w - pad * 2, arenaH, 14);
      ctx.fill();
      ctx.stroke();

      // Subtle robotics lab course markings (inner safety perimeter + center crosshair)
      ctx.save();
      ctx.setLineDash([6, 8]);
      ctx.strokeStyle = "rgba(148,163,184,0.16)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.roundRect(pad + 14, arenaTop + 14, w - pad * 2 - 28, arenaH - 28, 8);
      ctx.stroke();
      ctx.restore();

      // Subtle center calibration target ring
      ctx.strokeStyle = "rgba(16,185,129,0.12)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.arc(w * 0.5, arenaTop + arenaH * 0.5, 36, 0, Math.PI * 2);
      ctx.stroke();
    }

    function drawWoodenBlock(ctx, cx, cy, bw, bh, rot) {
      ctx.save();
      ctx.translate(cx, cy);
      ctx.rotate(rot);
      // Soft drop shadow
      ctx.fillStyle = "rgba(0,0,0,0.42)";
      ctx.beginPath();
      ctx.roundRect(-bw / 2 + 3, -bh / 2 + 5, bw, bh, 5);
      ctx.fill();

      // Realistic warm timber test obstacle block
      const woodGrad = ctx.createLinearGradient(-bw / 2, -bh / 2, bw / 2, bh / 2);
      woodGrad.addColorStop(0, "#9A6B43");
      woodGrad.addColorStop(0.5, "#B07D50");
      woodGrad.addColorStop(1, "#7C5230");
      ctx.fillStyle = woodGrad;
      ctx.strokeStyle = "rgba(253,230,138,0.28)";
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.roundRect(-bw / 2, -bh / 2, bw, bh, 5);
      ctx.fill();
      ctx.stroke();

      // Subtle wood grain & corner hazard stripes
      ctx.strokeStyle = "rgba(69,26,3,0.24)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(-bw / 2 + 5, -5); ctx.lineTo(bw / 2 - 5, -5);
      ctx.moveTo(-bw / 2 + 5, 6);  ctx.lineTo(bw / 2 - 5, 6);
      ctx.stroke();
      ctx.restore();
    }

    function drawPhysicalRobot(ctx, px, py, ang, hitL, hitR, wPhase) {
      ctx.save();
      ctx.translate(px, py);
      ctx.rotate(ang);

      // Ground shadow
      ctx.fillStyle = "rgba(0,0,0,0.48)";
      ctx.beginPath();
      ctx.roundRect(-27, -18, 56, 40, 7);
      ctx.fill();

      // Rear chunky black TT gear tires with bright yellow rims + animated tread ticks
      [-26, 17].forEach((wy) => {
        ctx.fillStyle = "#0F172A";
        ctx.strokeStyle = "#FACC15";
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.roundRect(-25, wy, 20, 9, 3.5);
        ctx.fill();
        ctx.stroke();

        // Moving rubber tire treads
        ctx.strokeStyle = "rgba(255,255,255,0.22)";
        ctx.lineWidth = 1;
        const shift = (wPhase * 4) % 5;
        for (let tx = -22 + shift; tx <= -8; tx += 5) {
          ctx.beginPath();
          ctx.moveTo(tx, wy + 1);
          ctx.lineTo(tx, wy + 8);
          ctx.stroke();
        }
      });

      // Wooden Rectangular Chassis Deck (matches your real plywood build!)
      const deckGrad = ctx.createLinearGradient(-28, -17, 28, 17);
      deckGrad.addColorStop(0, "#8B5A36");
      deckGrad.addColorStop(0.5, "#A87045");
      deckGrad.addColorStop(1, "#7B4E2D");
      ctx.fillStyle = deckGrad;
      ctx.strokeStyle = "#D4A373";
      ctx.lineWidth = 1.3;
      ctx.beginPath();
      ctx.roundRect(-28, -17, 56, 34, 5);
      ctx.fill();
      ctx.stroke();

      // Red L298N Dual H-Bridge + Black Aluminum Heatsink (rear)
      ctx.fillStyle = "#DC2626";
      ctx.beginPath();
      ctx.roundRect(-25, -10, 14, 20, 2);
      ctx.fill();
      ctx.fillStyle = "#0F172A";
      ctx.fillRect(-24, -7, 5, 14);
      ctx.fillStyle = "#3B82F6"; // blue screw terminals
      ctx.fillRect(-14, -8, 3, 6);
      ctx.fillRect(-14, 2, 3, 6);

      // Green/Gold 9V Battery ("NEW LEADER" style, mid-left)
      ctx.fillStyle = "#15803D";
      ctx.beginPath();
      ctx.roundRect(-9, -14, 9, 28, 2);
      ctx.fill();
      ctx.fillStyle = "#FACC15";
      ctx.fillRect(-9, -6, 9, 12);

      // White Mini Breadboard + Black 7404 DIP-14 Hex Inverter IC (front)
      ctx.fillStyle = "#F8FAFC";
      ctx.strokeStyle = "#CBD5E1";
      ctx.lineWidth = 0.8;
      ctx.beginPath();
      ctx.roundRect(3, -13, 20, 26, 2);
      ctx.fill();
      ctx.stroke();
      // 7404 DIP-14 IC Chip with silver pins
      ctx.fillStyle = "#0F172A";
      ctx.fillRect(10, -7, 7, 14);
      ctx.fillStyle = "#94A3B8";
      for (let pyPin = -5; pyPin <= 5; pyPin += 3.2) {
        ctx.fillRect(8.5, pyPin, 1.5, 1.2);
        ctx.fillRect(17, pyPin, 1.5, 1.2);
      }

      // Dual Front Blue LM358 IR Proximity Sensor Modules + Glowing Status LEDs
      [
        { y: -15, hit: hitL },
        { y: 9, hit: hitR },
      ].forEach((s) => {
        ctx.fillStyle = "#1D4ED8";
        ctx.beginPath();
        ctx.roundRect(26, s.y, 10, 6, 1.5);
        ctx.fill();
        // Dual IR emitter/receiver diodes sticking out front
        ctx.fillStyle = "#0F172A";
        ctx.fillRect(36, s.y + 0.8, 3, 2);
        ctx.fillStyle = "#E2E8F0";
        ctx.fillRect(36, s.y + 3.4, 3, 2);
        // Active status LED (flashes crimson on obstacle detection)
        const ledCol = s.hit ? "#F43F5E" : "#10B981";
        ctx.fillStyle = ledCol;
        ctx.shadowColor = ledCol;
        ctx.shadowBlur = 8;
        ctx.beginPath();
        ctx.arc(30.5, s.y + 3, 2, 0, Math.PI * 2);
        ctx.fill();
        ctx.shadowBlur = 0;
      });
      ctx.restore();
    }

    return (t) => {
      const { ctx, w, h } = setupHiDPI(canvas);
      const th = theme();
      ctx.fillStyle = th.bg;
      ctx.fillRect(0, 0, w, h);

      const pad = 14;
      const arenaTop = 46;
      const arenaBottom = h - 14;
      const arenaH = arenaBottom - arenaTop;

      drawLabFloor(ctx, w, h, pad, arenaTop, arenaH, th);

      const px = rx * w;
      const py = ry * h;
      const senseDist = 66;

      const checkRay = (ang) => {
        for (let d = 28; d <= senseDist; d += 12) {
          const sx = px + Math.cos(ang) * d;
          const sy = py + Math.sin(ang) * d;
          if (sx < pad + 20 || sx > w - pad - 20 || sy < arenaTop + 20 || sy > arenaBottom - 20) {
            return true;
          }
          if (
            blocks.some(
              (b) => Math.hypot(sx - b.x * w, sy - b.y * h) < Math.max(b.w, b.h) * 0.56 + 14
            )
          ) {
            return true;
          }
        }
        return false;
      };

      const hitL = checkRay(angle - 0.34);
      const hitR = checkRay(angle + 0.34);

      if (!prefersReduced) {
        if (hitL && !hitR) angle += 0.058;
        else if (hitR && !hitL) angle -= 0.058;
        else if (hitL && hitR) angle += 0.092;
        rx += (Math.cos(angle) * 1.45) / w;
        ry += (Math.sin(angle) * 1.45) / h;
        rx = Math.max((pad + 34) / w, Math.min((w - pad - 34) / w, rx));
        ry = Math.max((arenaTop + 34) / h, Math.min((arenaBottom - 34) / h, ry));
        wheelPhase += 0.4;

        // Record fading kinematic breadcrumb trail (Python 2D simulator nod!)
        if (!trail.length || Math.hypot(px - trail[trail.length - 1].x, py - trail[trail.length - 1].y) > 5) {
          trail.push({ x: px, y: py });
          if (trail.length > 48) trail.shift();
        }
      }

      // Draw fading emerald kinematic trajectory trail
      if (trail.length > 2) {
        for (let i = 1; i < trail.length; i++) {
          const alpha = (i / trail.length) * 0.5;
          ctx.strokeStyle = `rgba(16,185,129,${alpha.toFixed(3)})`;
          ctx.lineWidth = 2.4;
          ctx.lineCap = "round";
          ctx.beginPath();
          ctx.moveTo(trail[i - 1].x, trail[i - 1].y);
          ctx.lineTo(trail[i].x, trail[i].y);
          ctx.stroke();
        }
      }

      // Draw Wooden Lab Obstacle Blocks
      blocks.forEach((b) => drawWoodenBlock(ctx, b.x * w, b.y * h, b.w, b.h, b.rot));

      // Draw Dual LM358 IR Proximity Cones
      const drawCone = (ang, hit) => {
        const col = hit ? "#F43F5E" : "#10B981";
        const grad = ctx.createLinearGradient(
          px, py,
          px + Math.cos(ang) * senseDist,
          py + Math.sin(ang) * senseDist
        );
        grad.addColorStop(0, col + "88");
        grad.addColorStop(1, col + "00");
        ctx.fillStyle = grad;
        ctx.beginPath();
        ctx.moveTo(px + Math.cos(angle) * 26, py + Math.sin(angle) * 26);
        ctx.arc(px + Math.cos(angle) * 26, py + Math.sin(angle) * 26, senseDist - 18, ang - 0.18, ang + 0.18);
        ctx.closePath();
        ctx.fill();
      };
      drawCone(angle - 0.34, hitL);
      drawCone(angle + 0.34, hitR);

      // Draw Crisp Enlarged Model of YOUR Physical Robot
      drawPhysicalRobot(ctx, px, py, angle, hitL, hitR, wheelPhase);

      // Clean Top Header Bar
      ctx.fillStyle = th.surface;
      ctx.strokeStyle = hitL || hitR ? "rgba(244,63,94,0.5)" : "rgba(16,185,129,0.45)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.roundRect(pad, 10, w - pad * 2, 26, 8);
      ctx.fill();
      ctx.stroke();

      ctx.font = "600 9.5px 'Geist Mono', monospace";
      ctx.textAlign = "left";
      ctx.fillStyle = hitL || hitR ? "#F43F5E" : "#10B981";
      ctx.fillText(
        `7404 TTL: IR_L=${hitL ? 1 : 0} IR_R=${hitR ? 1 : 0}  ->  M1=${hitL ? 0 : 1} M2=${hitR ? 0 : 1} (<20ns)`,
        pad + 10,
        26.5
      );
      ctx.textAlign = "right";
      ctx.fillStyle = th.sub;
      ctx.fillText("CLICK ARENA TO DROP BLOCK", w - pad - 10, 26.5);
    };
  }

  /* =====================================================================
     7. UNILEVER R&D STABILITY HARMONIZATION — All-in-One-Frame Top/Down
        Story: TOP (Before · Fragmented 4 Markets) -> Animated Downward
        Harmonization Arrow -> BOTTOM (After · 1 Unified PTAB Standard)
     ===================================================================== */
  function createStabilityLabDemo(canvas) {
    let hoveredRow = -1;
    let rowRects = [];

    canvas.addEventListener("mousemove", (e) => {
      const r = canvas.getBoundingClientRect();
      const mx = e.clientX - r.left;
      const my = e.clientY - r.top;
      hoveredRow = -1;
      for (let i = 0; i < rowRects.length; i++) {
        const b = rowRects[i];
        if (mx >= b.x && mx <= b.x + b.w && my >= b.y && my <= b.y + b.h) {
          hoveredRow = i;
          break;
        }
      }
    });
    canvas.addEventListener("mouseleave", () => {
      hoveredRow = -1;
    });

    function drawMiniCheck(ctx, cx, cy, r, bg, fg) {
      ctx.fillStyle = bg;
      ctx.beginPath();
      ctx.roundRect(cx - r, cy - r, r * 2, r * 2, 7);
      ctx.fill();
      ctx.strokeStyle = fg;
      ctx.lineWidth = 1.8;
      ctx.lineCap = "round";
      ctx.lineJoin = "round";
      ctx.beginPath();
      ctx.moveTo(cx - 4, cy + 0.5);
      ctx.lineTo(cx - 1.2, cy + 3.2);
      ctx.lineTo(cx + 4.5, cy - 2.8);
      ctx.stroke();
    }

    function drawMiniStar(ctx, cx, cy, r, bg, fg) {
      ctx.fillStyle = bg;
      ctx.beginPath();
      ctx.roundRect(cx - r, cy - r, r * 2, r * 2, 7);
      ctx.fill();
      ctx.fillStyle = fg;
      ctx.beginPath();
      for (let i = 0; i < 10; i++) {
        const ang = (Math.PI / 5) * i - Math.PI / 2;
        const rad = i % 2 === 0 ? 5.2 : 2.3;
        const sx = cx + Math.cos(ang) * rad;
        const sy = cy + Math.sin(ang) * rad;
        if (i === 0) ctx.moveTo(sx, sy);
        else ctx.lineTo(sx, sy);
      }
      ctx.closePath();
      ctx.fill();
    }

    return (t) => {
      const { ctx, w, h } = setupHiDPI(canvas);
      const th = theme();
      const pad = 14;

      // Clean background + architectural grid
      ctx.fillStyle = th.bg;
      ctx.fillRect(0, 0, w, h);
      drawGrid(ctx, w, h, th, 26);

      // Vertical layout proportions (all in one balanced frame!)
      const usableH = h - pad * 2;
      const bridgeH = 44;
      const topH = Math.round((usableH - bridgeH) * 0.45);
      const botH = usableH - bridgeH - topH;

      const topY = pad;
      const bridgeY = topY + topH;
      const botY = bridgeY + bridgeH;
      const boxW = w - pad * 2;

      // ================================================================
      // TOP PANEL: BEFORE · FRAGMENTED (4 PTAB MARKETS)
      // ================================================================
      ctx.save();
      ctx.fillStyle = th.light ? "#FFFBF4" : "#121015";
      ctx.strokeStyle = th.light ? "rgba(217, 119, 6, 0.28)" : "rgba(245, 158, 11, 0.28)";
      ctx.lineWidth = 1.1;
      ctx.beginPath();
      ctx.roundRect(pad, topY, boxW, topH, 14);
      ctx.fill();
      ctx.stroke();

      // Top header inside BEFORE panel
      ctx.fillStyle = "#F59E0B";
      ctx.beginPath();
      ctx.arc(pad + 14, topY + 16, 3, 0, Math.PI * 2);
      ctx.fill();
      ctx.font = "600 9px 'Geist Mono', monospace";
      ctx.fillStyle = th.light ? "#B45309" : "#FCD34D";
      ctx.textAlign = "left";
      ctx.fillText("BEFORE · FRAGMENTED (4 MARKETS)", pad + 22, topY + 19);

      if (boxW > 360) {
        ctx.textAlign = "right";
        ctx.fillStyle = th.light ? "#92400E" : "#FDE68A";
        ctx.fillText("⚠ Duplicate 4°C/5°C · Unaligned", pad + boxW - 12, topY + 19);
      }

      // 2x2 slightly tilted country cards showing fragmented rules
      const markets = [
        { code: "PK", name: "Pakistan", temp: "4°C Cold · 45°C", col: "#3B82F6", rot: -0.022 },
        { code: "TR", name: "Turkey", temp: "5°C Cold · 40°C / 75%", col: "#8B5CF6", rot: 0.018 },
        { code: "AR", name: "Arabia", temp: "4°C Cold · 50°C Heat", col: "#F59E0B", rot: 0.016 },
        { code: "BD", name: "Bangladesh", temp: "5°C Cold · 45°C Humid", col: "#14B8A6", rot: -0.02 },
      ];

      const innerPad = 10;
      const gTop = topY + 29;
      const gH = topH - 38;
      const cGapX = 10;
      const cGapY = 8;
      const cW = (boxW - innerPad * 2 - cGapX) / 2;
      const cH = (gH - cGapY) / 2;

      markets.forEach((m, i) => {
        const col = i % 2;
        const row = Math.floor(i / 2);
        const cx = pad + innerPad + col * (cW + cGapX) + cW / 2;
        const cy = gTop + row * (cH + cGapY) + cH / 2;
        const bob = prefersReduced ? 0 : Math.sin(t * 1.5 + i * 1.4) * 1.2;

        ctx.save();
        ctx.translate(cx, cy + bob);
        ctx.rotate(m.rot);
        ctx.shadowColor = th.light ? "rgba(15, 23, 42, 0.06)" : "rgba(0, 0, 0, 0.3)";
        ctx.shadowBlur = 8;
        ctx.shadowOffsetY = 2;

        ctx.fillStyle = th.surface;
        ctx.strokeStyle = th.border;
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.roundRect(-cW / 2, -cH / 2, cW, cH, 9);
        ctx.fill();
        ctx.stroke();
        ctx.shadowColor = "transparent";

        // Country code badge
        const bw = 24;
        const bh = Math.min(22, cH - 10);
        ctx.fillStyle = m.col + (th.light ? "18" : "24");
        ctx.beginPath();
        ctx.roundRect(-cW / 2 + 8, -bh / 2, bw, bh, 6);
        ctx.fill();
        ctx.font = "700 9px 'Geist Mono', monospace";
        ctx.fillStyle = m.col;
        ctx.textAlign = "center";
        ctx.fillText(m.code, -cW / 2 + 8 + bw / 2, 3.2);

        // Name & temp rule
        ctx.textAlign = "left";
        ctx.font = "600 11.5px 'Geist', sans-serif";
        ctx.fillStyle = th.text;
        ctx.fillText(m.name, -cW / 2 + 39, -2.5);

        ctx.font = "500 8.5px 'Geist Mono', monospace";
        ctx.fillStyle = th.sub;
        ctx.fillText(m.temp, -cW / 2 + 39, 10);

        ctx.restore();
      });
      ctx.restore();

      // ================================================================
      // CENTER BRIDGE: CONVERGING FLOW + ANIMATED DOWNWARD ARROW
      // ================================================================
      const midX = Math.round(w / 2);
      const midY = Math.round(bridgeY + bridgeH / 2);

      // Subtle converging curves from 4 markets into center arrow
      const anchorXs = [pad + boxW * 0.2, pad + boxW * 0.4, pad + boxW * 0.6, pad + boxW * 0.8];
      anchorXs.forEach((ax, i) => {
        ctx.strokeStyle = th.light ? "rgba(37, 99, 235, 0.22)" : "rgba(59, 130, 246, 0.28)";
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(ax, topY + topH);
        ctx.quadraticCurveTo(ax, midY, midX, botY);
        ctx.stroke();

        // Flowing pulse droplets traveling down into the unified standard
        if (!prefersReduced) {
          const u = (t * 0.55 + i * 0.23) % 1;
          const m = 1 - u;
          const px = m * m * ax + 2 * m * u * ax + u * u * midX;
          const py = m * m * (topY + topH) + 2 * m * u * midY + u * u * botY;
          ctx.fillStyle = "#2563EB";
          ctx.globalAlpha = Math.sin(u * Math.PI);
          ctx.beginPath();
          ctx.arc(px, py, 2.8, 0, Math.PI * 2);
          ctx.fill();
          ctx.globalAlpha = 1;
        }
      });

      // Center pill with animated bouncing downward chevron arrow
      const pillTxt = "ICH Q1A(R2) · HARMONIZED";
      ctx.font = "600 9px 'Geist Mono', monospace";
      const pillW = ctx.measureText(pillTxt).width + 42;
      const pillH = 26;

      ctx.save();
      ctx.shadowColor = "rgba(37, 99, 235, 0.28)";
      ctx.shadowBlur = 12;
      ctx.fillStyle = th.light ? "#0F172A" : "#111C36";
      ctx.strokeStyle = "#3B82F6";
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.roundRect(midX - pillW / 2, midY - pillH / 2, pillW, pillH, 999);
      ctx.fill();
      ctx.stroke();
      ctx.restore();

      // Animated downward arrow inside left of pill
      const arrowBounce = prefersReduced ? 0 : Math.sin(t * 4.5) * 2.2;
      const arrowX = midX - pillW / 2 + 16;
      const arrowY = midY + arrowBounce;
      ctx.strokeStyle = "#60A5FA";
      ctx.lineWidth = 1.8;
      ctx.lineCap = "round";
      ctx.lineJoin = "round";
      ctx.beginPath();
      ctx.moveTo(arrowX, arrowY - 4.5);
      ctx.lineTo(arrowX, arrowY + 3.5);
      ctx.moveTo(arrowX - 3.5, arrowY + 0.5);
      ctx.lineTo(arrowX, arrowY + 4);
      ctx.lineTo(arrowX + 3.5, arrowY + 0.5);
      ctx.stroke();

      ctx.font = "600 9px 'Geist Mono', monospace";
      ctx.fillStyle = "#F8FAFC";
      ctx.textAlign = "left";
      ctx.fillText(pillTxt, midX - pillW / 2 + 28, midY + 3.2);

      // ================================================================
      // BOTTOM PANEL: AFTER · 1 UNIFIED PTAB STANDARD
      // ================================================================
      ctx.save();
      const afterGrad = ctx.createLinearGradient(pad, botY, pad + boxW, botY + botH);
      afterGrad.addColorStop(0, th.light ? "#F0F9FF" : "#0A1326");
      afterGrad.addColorStop(1, th.light ? "#ECFDF5" : "#081A1C");
      ctx.fillStyle = afterGrad;
      ctx.strokeStyle = th.light ? "rgba(37, 99, 235, 0.30)" : "rgba(59, 130, 246, 0.35)";
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.roundRect(pad, botY, boxW, botH, 14);
      ctx.fill();
      ctx.stroke();

      // Bottom panel header
      ctx.fillStyle = "#10B981";
      ctx.beginPath();
      ctx.arc(pad + 14, botY + 16, 3, 0, Math.PI * 2);
      ctx.fill();
      ctx.font = "600 9px 'Geist Mono', monospace";
      ctx.fillStyle = th.light ? "#047857" : "#6EE7B7";
      ctx.textAlign = "left";
      ctx.fillText("AFTER · 1 UNIFIED PTAB STANDARD", pad + 22, botY + 19);

      if (boxW > 360) {
        ctx.textAlign = "right";
        ctx.fillStyle = "#2563EB";
        ctx.fillText("10 Parameters · 3 Categories", pad + boxW - 12, botY + 19);
      }

      // 3 Sleek Aligned Outcome Rows
      const specs = [
        {
          kind: "check",
          accent: "#2563EB",
          title: "5°C (±1°C) · Unified Cold Storage",
          pill: "4°+5° MERGED",
        },
        {
          kind: "star",
          accent: "#EF4444",
          title: "45°C ★ · Universal Heat Baseline",
          pill: "100% SCOPE",
        },
        {
          kind: "check",
          accent: "#10B981",
          title: "8-Wk Fast / 12-Wk Standard Gates",
          pill: "4-TIER GATE",
        },
      ];

      const activeIdx =
        hoveredRow >= 0 ? hoveredRow : (prefersReduced ? 0 : Math.floor(t / 2.6) % specs.length);

      const sTop = botY + 28;
      const sH = botH - 36;
      const rGap = 6;
      const rH = (sH - rGap * 2) / 3;
      rowRects = [];

      specs.forEach((sp, i) => {
        const ry = sTop + i * (rH + rGap);
        const rx = pad + innerPad;
        const rw = boxW - innerPad * 2;
        const isLit = i === activeIdx;
        rowRects.push({ x: rx, y: ry, w: rw, h: rH });

        ctx.fillStyle = th.surface;
        ctx.strokeStyle = isLit ? sp.accent : th.border;
        ctx.lineWidth = isLit ? 1.4 : 1;
        ctx.beginPath();
        ctx.roundRect(rx, ry, rw, rH, 9);
        ctx.fill();
        ctx.stroke();

        // Icon badge
        const iconR = Math.min(11, (rH - 8) / 2);
        const iconX = rx + 18;
        const iconY = ry + rH / 2;
        const iconBg = sp.accent + (th.light ? "1A" : "28");
        if (sp.kind === "star") {
          drawMiniStar(ctx, iconX, iconY, iconR, iconBg, sp.accent);
        } else {
          drawMiniCheck(ctx, iconX, iconY, iconR, iconBg, sp.accent);
        }

        // Right badge pill
        ctx.font = "600 8.5px 'Geist Mono', monospace";
        const pw = ctx.measureText(sp.pill).width + 14;
        if (rw > 300) {
          ctx.fillStyle = sp.accent + (th.light ? "14" : "24");
          ctx.strokeStyle = sp.accent + "55";
          ctx.lineWidth = 1;
          ctx.beginPath();
          ctx.roundRect(rx + rw - pw - 8, ry + (rH - 18) / 2, pw, 18, 999);
          ctx.fill();
          ctx.stroke();

          ctx.fillStyle = sp.accent;
          ctx.textAlign = "center";
          ctx.fillText(sp.pill, rx + rw - pw / 2 - 8, ry + rH / 2 + 3);
        }

        // Crisp readable title
        ctx.textAlign = "left";
        ctx.font = "600 12px 'Geist', sans-serif";
        ctx.fillStyle = th.text;
        ctx.fillText(sp.title, rx + 36, ry + rH / 2 + 4);
      });

      ctx.restore();
    };
  }

  /* --------------------------------------------------------------------------
     11. CAREHUB — Storefront, Tamper-Proof Checkout & Admin KPI Live Simulation
     -------------------------------------------------------------------------- */
  function createCareHubDemo(canvas) {
    const categories = [
      {
        id: "hygiene",
        label: "Hygiene",
        accent: "#10B981",
        items: [
          { name: "Antiseptic Hand Wash", meta: "500ml · Family Pack", price: "৳280", rating: "4.9" },
          { name: "Baby Care Hygiene Kit", meta: "Hypoallergenic · 6 pcs", price: "৳650", rating: "4.8" },
          { name: "Surface Disinfectant", meta: "1L · Citrus Shield", price: "৳340", rating: "4.9" },
        ],
        pay: "bKash",
        payColor: "#E2136E",
        orderId: "#CH-1042",
        total: "৳930",
      },
      {
        id: "sitter",
        label: "Baby Sitter",
        accent: "#38BDF8",
        items: [
          { name: "Certified Infant Care", meta: "NID Verified · Dhaka", price: "৳450/hr", rating: "5.0" },
          { name: "Evening Childcare Pro", meta: "First-Aid Trained", price: "৳520/hr", rating: "4.9" },
          { name: "Weekend Nanny Plan", meta: "Full Day · 8 Hours", price: "৳2,400", rating: "4.9" },
        ],
        pay: "Nagad",
        payColor: "#F97316",
        orderId: "#CH-1043",
        total: "৳1,350",
      },
      {
        id: "tutor",
        label: "Home Tutor",
        accent: "#8B5CF6",
        items: [
          { name: "Math & Physics Tutor", meta: "BRACU / BUET Verified", price: "৳600/hr", rating: "4.9" },
          { name: "English & IELTS Prep", meta: "1-on-1 Home Session", price: "৳550/hr", rating: "4.8" },
          { name: "Coding for Teens", meta: "Python & Logic Basics", price: "৳650/hr", rating: "5.0" },
        ],
        pay: "Card",
        payColor: "#38BDF8",
        orderId: "#CH-1044",
        total: "৳1,800",
      },
    ];

    let activeCat = 0;
    let manualUntil = 0;
    let tabRects = [];

    canvas.addEventListener("click", (e) => {
      const rect = canvas.getBoundingClientRect();
      const mx = e.clientX - rect.left;
      const my = e.clientY - rect.top;
      let hit = false;
      tabRects.forEach((r, idx) => {
        if (mx >= r.x && mx <= r.x + r.w && my >= r.y && my <= r.y + r.h) {
          activeCat = idx;
          manualUntil = performance.now() * 0.001 + 10;
          hit = true;
        }
      });
      if (!hit) {
        activeCat = (activeCat + 1) % categories.length;
        manualUntil = performance.now() * 0.001 + 8;
      }
    });

    return function draw(t) {
      const { ctx, w, h } = setupHiDPI(canvas);
      const th = theme();

      if (t > manualUntil) {
        activeCat = Math.floor(t / 4.8) % categories.length;
      }
      const cycle = (t % 4.8) / 4.8;
      const cat = categories[activeCat];
      const selectedIdx = Math.min(2, Math.floor(cycle * 3));
      const orderDone = cycle > 0.56;

      ctx.save();
      ctx.fillStyle = th.bg;
      ctx.fillRect(0, 0, w, h);

      const pad = 14;

      // Top Category Pills + Live Badge
      tabRects = [];
      let tx = pad;
      categories.forEach((c, idx) => {
        const isAct = idx === activeCat;
        ctx.font = "600 9.5px 'Geist Mono', monospace";
        const tw = ctx.measureText(c.label).width + 20;
        tabRects.push({ x: tx, y: 10, w: tw, h: 22 });

        ctx.fillStyle = isAct ? c.accent + "24" : th.surface;
        ctx.strokeStyle = isAct ? c.accent : th.border;
        ctx.lineWidth = isAct ? 1.3 : 1;
        ctx.beginPath();
        ctx.roundRect(tx, 10, tw, 22, 999);
        ctx.fill();
        ctx.stroke();

        ctx.fillStyle = isAct ? c.accent : th.sub;
        ctx.textAlign = "center";
        ctx.fillText(c.label, tx + tw / 2, 24);
        tx += tw + 7;
      });

      // Top-Right Live Platform Badge
      ctx.textAlign = "right";
      ctx.font = "600 9px 'Geist Mono', monospace";
      ctx.fillStyle = "#10B981";
      ctx.fillText("FAMILY CARE · ALL-IN-ONE", w - pad, 24);

      // Layout: Left Storefront Catalog (56%) + Right Server-Verified Checkout (44%)
      const topY = 44;
      const bottomBarH = 44;
      const bodyH = h - topY - bottomBarH - 12;
      const gap = 10;
      const leftW = (w - pad * 2 - gap) * 0.56;
      const rightX = pad + leftW + gap;
      const rightW = w - pad - rightX;

      // Left Storefront Container
      ctx.fillStyle = th.surface;
      ctx.strokeStyle = th.border;
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.roundRect(pad, topY, leftW, bodyH, 12);
      ctx.fill();
      ctx.stroke();

      ctx.textAlign = "left";
      ctx.font = "600 8.5px 'Geist Mono', monospace";
      ctx.fillStyle = cat.accent;
      ctx.fillText(`CATALOG · ${cat.label.toUpperCase()}`, pad + 12, topY + 18);

      const rowGap = 7;
      const rowAreaH = bodyH - 34;
      const rowH = Math.max(38, (rowAreaH - rowGap * 2) / 3);

      cat.items.forEach((item, idx) => {
        const ry = topY + 26 + idx * (rowH + rowGap);
        const isSel = idx === selectedIdx;

        ctx.fillStyle = isSel ? cat.accent + (th.light ? "16" : "1E") : (th.light ? "rgba(15,23,42,0.03)" : "rgba(255,255,255,0.025)");
        ctx.strokeStyle = isSel ? cat.accent + "AA" : th.border;
        ctx.lineWidth = isSel ? 1.2 : 0.9;
        ctx.beginPath();
        ctx.roundRect(pad + 10, ry, leftW - 20, rowH, 9);
        ctx.fill();
        ctx.stroke();

        ctx.textAlign = "left";
        ctx.font = "600 11px 'Geist', sans-serif";
        ctx.fillStyle = th.text;
        ctx.fillText(item.name, pad + 20, ry + rowH * 0.42);

        ctx.font = "500 9px 'Geist Mono', monospace";
        ctx.fillStyle = th.sub;
        ctx.fillText(`${item.meta}  ·  ★ ${item.rating}`, pad + 20, ry + rowH * 0.76);

        ctx.textAlign = "right";
        ctx.font = "700 10.5px 'Geist Mono', monospace";
        ctx.fillStyle = isSel ? cat.accent : th.text;
        ctx.fillText(item.price, pad + leftW - 20, ry + rowH * 0.44);

        // Micro "+ Cart" or "Added ✓" indicator
        ctx.font = "600 8.5px 'Geist Mono', monospace";
        ctx.fillStyle = isSel ? "#10B981" : th.sub;
        ctx.fillText(isSel ? "IN CART ✓" : "+ ADD", pad + leftW - 20, ry + rowH * 0.78);
      });

      // Right Checkout & PRG Receipt Container
      ctx.fillStyle = th.surface;
      ctx.strokeStyle = orderDone ? "#10B981AA" : th.border;
      ctx.lineWidth = orderDone ? 1.3 : 1;
      ctx.beginPath();
      ctx.roundRect(rightX, topY, rightW, bodyH, 12);
      ctx.fill();
      ctx.stroke();

      ctx.textAlign = "left";
      ctx.font = "600 8.5px 'Geist Mono', monospace";
      ctx.fillStyle = th.sub;
      ctx.fillText("QUICK CHECKOUT & RECEIPT", rightX + 12, topY + 18);

      // Verification Check Rows
      const checks = [
        { k: "Item Availability", v: "IN STOCK ✓", ok: cycle > 0.14 },
        { k: "Delivery Address", v: "DHAKA ✓", ok: cycle > 0.28 },
        { k: "Payment Method", v: cat.pay.toUpperCase(), ok: cycle > 0.42, col: cat.payColor },
      ];
      checks.forEach((ck, i) => {
        const cy = topY + 42 + i * 26;
        ctx.textAlign = "left";
        ctx.font = "500 10px 'Geist', sans-serif";
        ctx.fillStyle = th.sub;
        ctx.fillText(ck.k, rightX + 12, cy);

        ctx.textAlign = "right";
        ctx.font = "700 9.5px 'Geist Mono', monospace";
        ctx.fillStyle = ck.ok ? (ck.col || "#10B981") : th.sub;
        ctx.fillText(ck.ok ? ck.v : "VERIFYING...", rightX + rightW - 12, cy);

        ctx.strokeStyle = th.border;
        ctx.lineWidth = 0.7;
        ctx.beginPath();
        ctx.moveTo(rightX + 12, cy + 8);
        ctx.lineTo(rightX + rightW - 12, cy + 8);
        ctx.stroke();
      });

      // Order Total Row
      const totY = topY + 124;
      ctx.textAlign = "left";
      ctx.font = "600 10px 'Geist', sans-serif";
      ctx.fillStyle = th.text;
      ctx.fillText("Order Total", rightX + 12, totY);
      ctx.textAlign = "right";
      ctx.font = "700 13px 'Geist Mono', monospace";
      ctx.fillStyle = th.text;
      ctx.fillText(cat.total, rightX + rightW - 12, totY);

      // Receipt Banner
      const recY = topY + bodyH - 54;
      const recH = 42;
      ctx.fillStyle = orderDone
        ? (th.light ? "rgba(16, 185, 129, 0.14)" : "rgba(16, 185, 129, 0.16)")
        : (th.light ? "rgba(15, 23, 42, 0.04)" : "rgba(255, 255, 255, 0.03)");
      ctx.strokeStyle = orderDone ? "#10B981" : th.border;
      ctx.lineWidth = 1.1;
      ctx.beginPath();
      ctx.roundRect(rightX + 10, recY, rightW - 20, recH, 10);
      ctx.fill();
      ctx.stroke();

      ctx.textAlign = "center";
      ctx.font = "700 10px 'Geist Mono', monospace";
      ctx.fillStyle = orderDone ? "#10B981" : th.sub;
      ctx.fillText(
        orderDone ? `ORDER ${cat.orderId} CONFIRMED ✓` : "PLACING ORDER...",
        rightX + rightW / 2,
        recY + 18
      );
      ctx.font = "500 8.5px 'Geist', sans-serif";
      ctx.fillStyle = th.sub;
      ctx.fillText(
        orderDone ? "Receipt saved · Live in store dashboard" : "Confirming items & local payment",
        rightX + rightW / 2,
        recY + 32
      );

      // Bottom Store Dashboard Bar
      const barY = h - bottomBarH;
      ctx.fillStyle = th.surface;
      ctx.strokeStyle = th.border;
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.roundRect(pad, barY, w - pad * 2, 34, 10);
      ctx.fill();
      ctx.stroke();

      // Pulsing green status dot
      const pulse = 0.55 + 0.45 * Math.sin(t * 4);
      ctx.fillStyle = `rgba(16, 185, 129, ${pulse.toFixed(2)})`;
      ctx.beginPath();
      ctx.arc(pad + 14, barY + 17, 3.5, 0, Math.PI * 2);
      ctx.fill();

      ctx.textAlign = "left";
      ctx.font = "600 9.5px 'Geist Mono', monospace";
      ctx.fillStyle = th.text;
      const revVal = orderDone ? "৳49,850" : "৳48,920";
      const ordVal = orderDone ? "143" : "142";
      ctx.fillText(`STORE DASHBOARD  ·  SALES ${revVal}  ·  ORDERS ${ordVal}  ·  ★ 4.9`, pad + 25, barY + 20);

      ctx.textAlign = "right";
      ctx.fillStyle = "#10B981";
      ctx.fillText("LIVE ON RENDER", w - pad - 12, barY + 20);

      ctx.restore();
    };
  }

  const builders = {
    wasterefine: createWasteRefineDemo,
    stockwatch: createStockWatchDemo,
    "student-performance": createStudentPerfDemo,
    "smart-car-rental": createSmartCarDemo,
    "highway-surfer": createHighwaySurferDemo,
    "obstacle-robot": createObstacleRobotDemo,
    "unilever-stability-harmonization": createStabilityLabDemo,
    carehub: createCareHubDemo,
  };

  function bootProjectDemos() {
    document.querySelectorAll("[data-stage-wrap]").forEach((wrap) => {
      if (wrap.dataset.stageReady === "1") return;
      wrap.dataset.stageReady = "1";

      const modeBtns = Array.from(wrap.querySelectorAll("[data-stage-mode]"));
      const demoPane = wrap.querySelector('[data-stage-pane="demo"]');
      const thumbPane = wrap.querySelector('[data-stage-pane="preview"]');

      modeBtns.forEach((btn) => {
        btn.addEventListener("click", () => {
          const mode = btn.getAttribute("data-stage-mode");
          modeBtns.forEach((b) =>
            b.classList.toggle("is-active", b.getAttribute("data-stage-mode") === mode)
          );
          if (demoPane) demoPane.style.display = mode === "demo" ? "block" : "none";
          if (thumbPane) thumbPane.style.display = mode === "preview" ? "flex" : "none";
        });
      });
    });

    document.querySelectorAll("[data-demo-canvas]").forEach((canvas) => {
      if (canvas.dataset.demoReady === "1") return;
      canvas.dataset.demoReady = "1";

      const id = canvas.getAttribute("data-demo-canvas");
      const builder = builders[id];
      if (!builder) return;

      const draw = builder(canvas);
      let visible = false;
      let raf = null;

      const loop = (now) => {
        if (!visible) {
          raf = null;
          return;
        }
        draw(now * 0.001);
        if (!prefersReduced) {
          raf = window.requestAnimationFrame(loop);
        }
      };

      const io = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            visible = entry.isIntersecting;
            if (visible && raf === null) {
              raf = window.requestAnimationFrame(loop);
            }
          });
        },
        { threshold: 0.05 }
      );
      io.observe(canvas);
    });

    // Auto-play looping demo videos ONLY while visible in viewport (saves CPU & battery)
    document.querySelectorAll('[data-demo-video="1"]').forEach((video) => {
      if (video.dataset.vidReady === "1") return;
      video.dataset.vidReady = "1";
      video.muted = true;

      if (prefersReduced) {
        video.pause();
        return;
      }

      const vio = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (entry.isIntersecting) {
              const p = video.play();
              if (p && typeof p.catch === "function") p.catch(() => {});
            } else {
              video.pause();
            }
          });
        },
        { threshold: 0.15 }
      );
      vio.observe(video);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", bootProjectDemos);
  } else {
    bootProjectDemos();
  }

  const obs = new MutationObserver(() => bootProjectDemos());
  obs.observe(document.documentElement, { childList: true, subtree: true });
})();
