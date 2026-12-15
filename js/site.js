(() => {
  const WHATSAPP_NUMBER = "94741474451";
  const STORE_KEY = "yarl-ticket";
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const motion = typeof window.gsap !== "undefined" && typeof window.ScrollTrigger !== "undefined" && !reduceMotion;
  if (motion) gsap.registerPlugin(ScrollTrigger);

  // dish id -> { name, price, qty }. Names and prices come from the dish markup,
  // so the order survives moving between pages.
  let ticket = loadTicket();

  function loadTicket() {
    try {
      return JSON.parse(sessionStorage.getItem(STORE_KEY)) || {};
    } catch {
      return {};
    }
  }

  function saveTicket() {
    try {
      sessionStorage.setItem(STORE_KEY, JSON.stringify(ticket));
    } catch {
      // private mode or storage off: the order still works for this page view
    }
  }

  const lkr = (n) => "LKR " + n.toLocaleString("en-LK");

  function ticketTotals() {
    let count = 0;
    let total = 0;
    for (const line of Object.values(ticket)) {
      count += line.qty;
      total += line.qty * line.price;
    }
    return { count, total };
  }

  function orderMessage(note) {
    const lines = Object.values(ticket).map((l) => `${l.qty} x ${l.name} (${lkr(l.qty * l.price)})`);
    const { total } = ticketTotals();
    let text = `Hi Yarl Eat House, I'd like to order:\n${lines.join("\n")}\nTotal: ${lkr(total)}`;
    if (note) text += `\nNote: ${note}`;
    return text;
  }

  function whatsappHref(note) {
    return `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(orderMessage(note))}`;
  }

  // ---------- order button + sheet ----------
  const orderButton = document.querySelector(".rail__order");
  const orderLabel = document.querySelector("[data-ticket-label]");
  const sheet = document.querySelector("[data-ticket-sheet]");
  const sheetLines = document.querySelector("[data-ticket-lines]");
  const sheetTotal = document.querySelector("[data-sheet-total]");
  const sheetSend = document.querySelector("[data-sheet-send]");
  const noteField = document.querySelector("#ticket-note");
  const liveMessage = document.querySelector("[data-live-message]");
  let lastLabel = null;
  let sheetOpener = null;

  function rollLabel(text) {
    if (text === lastLabel) return;
    const firstPaint = lastLabel === null;
    lastLabel = text;
    if (!motion || firstPaint) {
      orderLabel.textContent = text;
      return;
    }
    // the figure flips over like a counter: old one drops out, new one snaps in
    gsap.killTweensOf(orderLabel);
    gsap.to(orderLabel, {
      yPercent: -100,
      opacity: 0,
      duration: 0.15,
      ease: "power2.in",
      onComplete: () => {
        orderLabel.textContent = text;
        gsap.fromTo(orderLabel, { yPercent: 100, opacity: 0 }, { yPercent: 0, opacity: 1, duration: 0.45, ease: "back.out(2.4)" });
      },
    });
  }

  function renderTicket() {
    const { count, total } = ticketTotals();
    const note = noteField.value.trim();
    rollLabel(count ? lkr(total) : "Order");
    orderButton.setAttribute(
      "aria-label",
      count ? `Your order, ${count} ${count === 1 ? "dish" : "dishes"}, ${lkr(total)}` : "Your order, empty"
    );
    if (liveMessage) {
      liveMessage.textContent = count ? orderMessage(note) : "Hi Yarl Eat House, I'd like to order:\n(tap + on a dish)";
    }

    sheetLines.replaceChildren();
    if (count === 0) {
      const empty = document.createElement("li");
      empty.className = "ticket__empty";
      empty.textContent = "Nothing added yet. Tap + on a dish in the menu.";
      sheetLines.append(empty);
    } else {
      for (const line of Object.values(ticket)) {
        const li = document.createElement("li");
        li.innerHTML = `<span class="q"></span><span class="n"></span><span class="p"></span>`;
        li.querySelector(".q").textContent = `${line.qty} x`;
        li.querySelector(".n").textContent = line.name;
        li.querySelector(".p").textContent = lkr(line.qty * line.price);
        sheetLines.append(li);
      }
    }
    sheetTotal.textContent = lkr(total);
    sheetSend.href = whatsappHref(note);
    sheetSend.setAttribute("aria-disabled", String(count === 0));
  }

  function openSheet() {
    sheetOpener = document.activeElement;
    sheet.hidden = false;
    document.body.style.overflow = "hidden";
    sheet.querySelector("[data-sheet-close]").focus();
    if (motion) gsap.fromTo(".ticket", { yPercent: 40, opacity: 0 }, { yPercent: 0, opacity: 1, duration: 0.5, ease: "expo.out" });
  }

  function closeSheet() {
    sheet.hidden = true;
    document.body.style.overflow = "";
    sheetOpener?.focus();
  }

  document.querySelectorAll("[data-ticket-open]").forEach((b) => b.addEventListener("click", openSheet));
  sheet.querySelector("[data-sheet-close]").addEventListener("click", closeSheet);
  sheet.addEventListener("click", (e) => {
    if (e.target === sheet) closeSheet();
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !sheet.hidden) closeSheet();
  });
  noteField.addEventListener("input", renderTicket);

  // ---------- dishes ----------
  function setQty(dish, qty) {
    const { id, name } = dish.dataset;
    const price = Number(dish.dataset.price);
    if (qty <= 0) delete ticket[id];
    else ticket[id] = { name, price, qty };
    saveTicket();
    document.querySelectorAll(`.dish[data-id="${id}"]`).forEach(paintDish);
    renderTicket();
  }

  function paintDish(dish) {
    const qty = ticket[dish.dataset.id]?.qty || 0;
    const qtyEl = dish.querySelector(".qty");
    dish.querySelector(".minus").hidden = qty === 0;
    qtyEl.hidden = qty === 0;
    qtyEl.textContent = qty;
    dish.classList.toggle("is-on", qty > 0);
  }

  // an amber dot flies from the + button into the order button
  function flyToOrder(fromEl) {
    const a = fromEl.getBoundingClientRect();
    const b = orderButton.getBoundingClientRect();
    const dot = document.createElement("span");
    dot.className = "pulli";
    dot.style.left = a.left + a.width / 2 + "px";
    dot.style.top = a.top + a.height / 2 + "px";
    document.body.append(dot);
    gsap.to(dot, { x: b.left + b.width / 2 - (a.left + a.width / 2), duration: 0.55, ease: "power1.inOut" });
    gsap.to(dot, {
      y: b.top + b.height / 2 - (a.top + a.height / 2),
      duration: 0.55,
      ease: "back.in(1.6)",
      onComplete: () => {
        dot.remove();
        gsap.fromTo(orderButton, { scale: 1.12 }, { scale: 1, duration: 0.45, ease: "back.out(3)" });
      },
    });
  }

  document.querySelectorAll(".dish").forEach((dish) => {
    paintDish(dish);
    const plus = dish.querySelector(".plus");
    plus.addEventListener("click", () => {
      setQty(dish, (ticket[dish.dataset.id]?.qty || 0) + 1);
      if (!motion) return;
      gsap.fromTo(dish.querySelector(".qty"), { scale: 1.6 }, { scale: 1, duration: 0.4, ease: "back.out(3)" });
      flyToOrder(plus);
    });
    dish.querySelector(".minus").addEventListener("click", () => {
      setQty(dish, (ticket[dish.dataset.id]?.qty || 0) - 1);
    });
  });

  // menu section links follow you down the page
  const jumps = [...document.querySelectorAll(".jumps a")];
  if (jumps.length && "IntersectionObserver" in window) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          jumps.forEach((a) => a.classList.toggle("is-here", a.hash === "#" + entry.target.id));
        });
      },
      { rootMargin: "-35% 0px -60% 0px" }
    );
    document.querySelectorAll(".course").forEach((s) => io.observe(s));
  }

  // ---------- home: plates on the table ----------
  const hero = document.querySelector("[data-hero]");
  if (hero) {
    const picks = [...hero.querySelectorAll("[data-pick]")];
    const word = hero.querySelector("[data-hero-word]");
    const ta = hero.querySelector("[data-hero-ta]");
    const line = hero.querySelector("[data-hero-line]");
    const go = hero.querySelector("[data-hero-go]");
    let current = 0;

    picks.forEach((btn, i) => {
      btn.addEventListener("click", () => {
        if (i === current) return;
        const dir = i > current ? 1 : -1;
        current = i;
        const id = btn.dataset.pick;
        const next = hero.querySelector(`[data-serve="${id}"]`);
        const leaving = [...hero.querySelectorAll(".serve.is-on")].filter((s) => s !== next);

        picks.forEach((p) => p.setAttribute("aria-pressed", String(p === btn)));
        hero.className = hero.className.replace(/tone-\w+/, "tone-" + btn.dataset.tone);
        word.textContent = btn.dataset.word;
        ta.textContent = btn.dataset.ta;
        line.textContent = btn.dataset.line;
        go.href = `menu.html#dish-${id}`;
        next.classList.add("is-on");

        if (!motion) {
          leaving.forEach((s) => s.classList.remove("is-on"));
          return;
        }
        // the old plate rolls off the table, the new one rolls in from the other side
        gsap.killTweensOf([next, ...leaving]);
        gsap.to(leaving, {
          xPercent: -80 * dir,
          rotate: -100 * dir,
          opacity: 0,
          duration: 0.55,
          ease: "power3.in",
          onComplete: () => leaving.forEach((s) => {
            s.classList.remove("is-on");
            gsap.set(s, { clearProps: "transform,opacity" });
          }),
        });
        gsap.fromTo(next, { xPercent: 90 * dir, rotate: 140 * dir, opacity: 1 }, { xPercent: 0, rotate: 0, duration: 1.1, ease: "expo.out", delay: 0.12 });
        gsap.fromTo([ta, word, line], { yPercent: 40, opacity: 0 }, { yPercent: 0, opacity: 1, duration: 0.7, ease: "expo.out", stagger: 0.05 });
      });
    });

    if (motion) {
      const first = hero.querySelector(".serve.is-on");
      gsap.timeline({ defaults: { ease: "expo.out" } })
        .from(first, { xPercent: 70, rotate: 120, duration: 1.4 })
        .from([ta, word, line, go], { yPercent: 50, opacity: 0, duration: 0.8, stagger: 0.06 }, 0.2)
        .from(picks, { scale: 0, duration: 0.6, ease: "back.out(2)", stagger: 0.05 }, 0.5);
      // the food turns on its plate as you scroll away from the hero
      gsap.to(hero.querySelectorAll(".serve img"), {
        rotate: 50,
        ease: "none",
        scrollTrigger: { trigger: hero, start: "top top", end: "bottom top", scrub: true },
      });
    }
  }

  // ---------- home: the leaf pulls back from the curry to the whole meal ----------
  const leaf = document.querySelector("[data-leaf]");
  if (leaf && motion) {
    leaf.classList.add("is-scrub");
    const tl = gsap.timeline({ scrollTrigger: { trigger: leaf, start: "top top", end: "bottom bottom", scrub: 0.6 } });
    tl.fromTo(leaf.querySelector("[data-leaf-photo] img"), { scale: 2.6 }, { scale: 1, ease: "power2.inOut", duration: 1 })
      .from(leaf.querySelectorAll("[data-leaf-tags] li"), { scale: 0, opacity: 0, duration: 0.25, stagger: 0.05, ease: "back.out(2)" }, ">-0.1");
  }

  if (motion) {
    document.querySelectorAll(".band").forEach((band) => {
      gsap.fromTo(band.querySelector(".plate img"), { rotate: -35 }, {
        rotate: 20,
        ease: "none",
        scrollTrigger: { trigger: band, start: "top bottom", end: "bottom top", scrub: true },
      });
    });

    // menu plates below the fold are set down as you reach them
    const rows = [...document.querySelectorAll(".course .dish")].filter((r) => r.getBoundingClientRect().top > window.innerHeight);
    if (rows.length) {
      gsap.set(rows, { y: 28, opacity: 0 });
      ScrollTrigger.batch(rows, {
        start: "top 92%",
        once: true,
        onEnter: (batch) => gsap.to(batch, { y: 0, opacity: 1, duration: 0.7, ease: "expo.out", stagger: 0.07 }),
      });
    }
  }

  // ---------- visit: open now, in Colombo time (UTC+5:30, no daylight saving) ----------
  const openNow = document.querySelector("[data-open]");
  if (openNow) {
    const hour = new Date(Date.now() + 330 * 60000).getUTCHours();
    const isOpen = hour >= 11 && hour < 23;
    openNow.textContent = isOpen ? "Open now, until 11pm" : "Closed now, opens at 11am";
    openNow.classList.toggle("is-open", isOpen);
  }

  // remember where a page link was tapped, so the next page can open from there (see reveal.js)
  document.addEventListener("click", (e) => {
    const a = e.target.closest("a[href]");
    if (!a || a.target || a.origin !== location.origin || a.pathname === location.pathname) return;
    const r = a.getBoundingClientRect();
    const x = e.clientX || r.left + r.width / 2;
    const y = e.clientY || r.top + r.height / 2;
    try {
      sessionStorage.setItem("yarl-tap", `${Math.round(x)},${Math.round(y)}`);
    } catch {
      // storage off: the next page opens from the centre
    }
  });

  renderTicket();
})();
