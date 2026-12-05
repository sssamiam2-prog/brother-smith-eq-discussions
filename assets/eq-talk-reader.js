(function () {
  const ALLOWED = /^https:\/\/([\w.-]+\.)?churchofjesuschrist\.org\//i;

  function ensureUi() {
    if (document.getElementById("talk-reader")) return;
    const style = document.createElement("style");
    style.textContent = `
      .talk-reader{position:fixed;inset:0;z-index:80;display:none;flex-direction:column;background:#f7f5ed;color:#173c34}
      .talk-reader.open{display:flex}
      .talk-reader-bar{display:flex;align-items:center;gap:12px;padding:12px 16px;border-bottom:1px solid #173c3420;background:#f7f5ed;flex-shrink:0}
      .talk-reader-bar button,.talk-reader-bar a{font:inherit;min-height:44px;border-radius:8px;padding:8px 12px;text-decoration:none}
      .talk-reader-bar button{border:1px solid #173c3435;background:#fff;color:#173c34;cursor:pointer}
      .talk-reader-bar .talk-title{flex:1;font-size:.9rem;line-height:1.3;font-weight:600;min-width:0}
      .talk-reader-bar .talk-ext{font-size:.8rem;color:#53675e;text-underline-offset:3px;text-decoration:underline;border:0;background:transparent;padding:8px 4px}
      .talk-frame-wrap{flex:1;position:relative;min-height:0;background:#fff}
      .talk-frame-wrap iframe{position:absolute;inset:0;width:100%;height:100%;border:0;background:#fff}
      .talk-fallback{display:none;position:absolute;inset:0;padding:28px 22px;background:#f7f5ed;overflow:auto}
      .talk-fallback.show{display:block}
      .talk-fallback h2{font:400 1.8rem/1.15 Georgia,serif;margin:0 0 12px}
      .talk-fallback p{line-height:1.6;color:#53675e;max-width:36rem}
      .talk-fallback a.cta{display:inline-flex;margin-top:18px;min-height:48px;align-items:center;padding:12px 18px;border-radius:8px;background:#173c34;color:#fff;text-decoration:none;font-weight:600}
      body.talk-open{overflow:hidden}
    `;
    document.head.appendChild(style);

    const root = document.createElement("div");
    root.id = "talk-reader";
    root.className = "talk-reader";
    root.setAttribute("role", "dialog");
    root.setAttribute("aria-modal", "true");
    root.innerHTML =
      `<div class="talk-reader-bar">` +
      `<button type="button" id="talk-back">← Back</button>` +
      `<div class="talk-title" id="talk-title">Talk</div>` +
      `<a class="talk-ext" id="talk-ext" href="#" target="_blank" rel="noopener">Open on Church site ↗</a>` +
      `</div>` +
      `<div class="talk-frame-wrap">` +
      `<iframe id="talk-frame" title="General conference talk" referrerpolicy="no-referrer-when-downgrade"></iframe>` +
      `<div class="talk-fallback" id="talk-fallback">` +
      `<h2>Read the talk</h2>` +
      `<p>The Church site couldn’t be shown inside the app on this device. You can still open the official talk without losing your place—use the button below, then return here with Back.</p>` +
      `<a class="cta" id="talk-fallback-link" href="#" target="_blank" rel="noopener">Open official talk</a>` +
      `</div>` +
      `</div>`;
    document.body.appendChild(root);

    document.getElementById("talk-back").addEventListener("click", closeTalk);
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && root.classList.contains("open")) closeTalk();
    });
  }

  function closeTalk() {
    const root = document.getElementById("talk-reader");
    const frame = document.getElementById("talk-frame");
    if (!root) return;
    root.classList.remove("open");
    document.body.classList.remove("talk-open");
    if (frame) frame.src = "about:blank";
    if (location.hash === "#talk") {
      history.replaceState(null, "", location.pathname + location.search);
    }
  }

  window.closeTalk = closeTalk;

  window.openTalk = function (url, title) {
    const talkUrl =
      url ||
      (window.EQ_LESSON && window.EQ_LESSON.talkUrl) ||
      "";
    const talkTitle =
      title ||
      (window.EQ_LESSON &&
        `${window.EQ_LESSON.talk} — ${window.EQ_LESSON.speaker}`) ||
      "General conference talk";

    if (!talkUrl || !ALLOWED.test(talkUrl)) {
      window.alert("Talk link is unavailable.");
      return;
    }

    ensureUi();
    const root = document.getElementById("talk-reader");
    const frame = document.getElementById("talk-frame");
    const fallback = document.getElementById("talk-fallback");
    const titleEl = document.getElementById("talk-title");
    const ext = document.getElementById("talk-ext");
    const fallbackLink = document.getElementById("talk-fallback-link");

    titleEl.textContent = talkTitle;
    ext.href = talkUrl;
    fallbackLink.href = talkUrl;
    fallback.classList.remove("show");
    frame.src = talkUrl;
    root.classList.add("open");
    document.body.classList.add("talk-open");

    // If the embed is blocked, reveal fallback after a short wait with no usable frame.
    let settled = false;
    const timer = setTimeout(() => {
      if (settled) return;
      try {
        // Cross-origin frames throw on href access; that usually means the frame loaded.
        void frame.contentWindow.location.href;
      } catch (_) {
        settled = true;
        return;
      }
      // Same-origin about:blank still, or empty — show fallback.
      fallback.classList.add("show");
    }, 2500);

    frame.addEventListener(
      "load",
      () => {
        settled = true;
        clearTimeout(timer);
        try {
          const href = frame.contentWindow.location.href;
          if (!href || href === "about:blank") fallback.classList.add("show");
        } catch (_) {
          // Cross-origin load succeeded — keep iframe visible.
          fallback.classList.remove("show");
        }
      },
      { once: true }
    );
  };
})();
