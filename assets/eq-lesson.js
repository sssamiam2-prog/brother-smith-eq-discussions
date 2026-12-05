(function () {
  const lesson = window.EQ_LESSON;
  if (!lesson || !Array.isArray(lesson.slides) || !lesson.slides.length) {
    document.getElementById("content").innerHTML =
      "<p class='lead'>Lesson content is missing.</p>";
    return;
  }

  const content = document.getElementById("content");
  const prev = document.getElementById("prev");
  const next = document.getElementById("next");
  const share = document.getElementById("share");
  let current = 0;

  function fromHash() {
    const n = Number(location.hash.slice(1));
    return Number.isInteger(n) && n >= 1 && n <= lesson.slides.length ? n - 1 : 0;
  }

  function render() {
    const s = lesson.slides[current];
    const heading = current === 0 ? "1" : "2";
    content.innerHTML =
      `<article class="slide"><p class="eyebrow">${s.label}</p><div class="line"></div>` +
      `<h${heading}>${s.title}</h${heading}>${s.body}</article>`;
    prev.disabled = current === 0;
    next.disabled = current === lesson.slides.length - 1;
    document.getElementById("counter").textContent =
      `${current + 1} / ${lesson.slides.length}`;
    document.getElementById("bar").style.width =
      ((current + 1) / lesson.slides.length) * 100 + "%";
    const plain = s.title.replace(/<br\s*\/?>/gi, " ");
    document.title = `${plain} · ${lesson.shortTitle || lesson.title}`;
  }

  window.go = function (n) {
    current = Math.min(lesson.slides.length - 1, Math.max(0, n));
    history.replaceState(null, "", "#" + (current + 1));
    render();
    window.scrollTo({ top: 0, behavior: "instant" });
    content.focus({ preventScroll: true });
  };

  window.showShare = function () {
    if (share) share.showModal();
  };

  prev.onclick = () => window.go(current - 1);
  next.onclick = () => window.go(current + 1);
  window.addEventListener("hashchange", () => {
    current = fromHash();
    render();
  });
  document.addEventListener("keydown", (e) => {
    if (share && share.open) return;
    if (e.key === "ArrowRight") {
      e.preventDefault();
      window.go(current + 1);
    }
    if (e.key === "ArrowLeft") {
      e.preventDefault();
      window.go(current - 1);
    }
  });

  let startX = 0;
  let startY = 0;
  content.addEventListener(
    "touchstart",
    (e) => {
      startX = e.changedTouches[0].clientX;
      startY = e.changedTouches[0].clientY;
    },
    { passive: true }
  );
  content.addEventListener(
    "touchend",
    (e) => {
      const dx = e.changedTouches[0].clientX - startX;
      const dy = e.changedTouches[0].clientY - startY;
      if (Math.abs(dx) > 65 && Math.abs(dx) > Math.abs(dy) * 1.6) {
        window.go(current + (dx < 0 ? 1 : -1));
      }
    },
    { passive: true }
  );

  const closeBtn = document.getElementById("close");
  if (closeBtn && share) closeBtn.onclick = () => share.close();

  current = fromHash();
  render();
})();
