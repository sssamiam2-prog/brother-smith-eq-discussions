(function () {
  const listEl = document.getElementById("lesson-list");
  const featuredEl = document.getElementById("featured");
  const tz = "America/Denver";

  function ymdInTz(date) {
    return new Intl.DateTimeFormat("en-CA", {
      timeZone: tz,
      year: "numeric",
      month: "2-digit",
      day: "2-digit",
    }).format(date);
  }

  function parseYmd(ymd) {
    const [y, m, d] = ymd.split("-").map(Number);
    return new Date(Date.UTC(y, m - 1, d));
  }

  function addDays(ymd, days) {
    const dt = parseYmd(ymd);
    dt.setUTCDate(dt.getUTCDate() + days);
    return dt.toISOString().slice(0, 10);
  }

  function formatLong(ymd) {
    return new Intl.DateTimeFormat("en-US", {
      timeZone: "UTC",
      weekday: "long",
      month: "long",
      day: "numeric",
      year: "numeric",
    }).format(parseYmd(ymd));
  }

  function pickActive(lessons, today) {
    // Sunday = that day's lesson. Saturday before = tomorrow's lesson.
    // Monday after (and later) = next upcoming lesson moves to the top.
    const byDate = Object.fromEntries(lessons.map((l) => [l.date, l]));
    if (byDate[today]) return byDate[today];
    const tomorrow = addDays(today, 1);
    if (byDate[tomorrow]) return byDate[tomorrow];
    return (
      lessons.find((l) => l.date > today) || lessons[lessons.length - 1] || null
    );
  }

  function card(lesson, { active = false, badge = "" } = {}) {
    return (
      `<a class="hub-card${active ? " active" : ""}" href="${lesson.path}">` +
      `<p class="meta">${formatLong(lesson.date)} · ${lesson.teacher}</p>` +
      `<h3>${lesson.topic}</h3>` +
      `<p>${lesson.talk} — ${lesson.speaker}</p>` +
      (badge ? `<span class="badge">${badge}</span>` : "") +
      `</a>`
    );
  }

  fetch(new URL("lessons.json", location.href))
    .then((r) => r.json())
    .then((lessons) => {
      const today = ymdInTz(new Date());
      const active = pickActive(lessons, today);
      // Live only Sat–Sun of the lesson weekend; Monday flips to the next lesson.
      const isLive =
        active &&
        (active.date === today || active.date === addDays(today, 1));

      if (featuredEl && active) {
        featuredEl.innerHTML =
          `<div class="cta-row">` +
          `<a class="cta" href="${active.path}">${
            isLive ? "Open today’s follow-along →" : "Open next lesson →"
          }</a>` +
          `<a class="cta secondary" href="qr-card.html">QR / share card</a>` +
          `</div>` +
          card(active, {
            active: true,
            badge: isLive ? "Follow along now" : "Up next",
          });
      }

      if (listEl) {
        listEl.innerHTML = lessons
          .map((l) =>
            card(l, {
              active: active && l.id === active.id,
              badge: active && l.id === active.id ? (isLive ? "Today" : "Next") : "",
            })
          )
          .join("");
      }

      // Auto-open live lesson when arriving via the single QR URL with ?go=1 or hash #go
      const params = new URLSearchParams(location.search);
      if ((params.get("go") === "1" || location.hash === "#go") && active && isLive) {
        location.replace(active.path);
      }
    })
    .catch(() => {
      if (listEl) {
        listEl.innerHTML =
          "<p class='lead'>Could not load the lesson list. Check lessons.json.</p>";
      }
    });
})();
