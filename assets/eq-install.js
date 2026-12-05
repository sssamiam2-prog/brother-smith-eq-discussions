(function () {
  const APP_NAME = "Brother Smith's Elders Quorum Discussions";
  let deferredPrompt = null;

  function isStandalone() {
    return (
      window.matchMedia("(display-mode: standalone)").matches ||
      window.navigator.standalone === true
    );
  }

  function isIos() {
    return /iphone|ipad|ipod/i.test(navigator.userAgent);
  }

  function isAndroid() {
    return /android/i.test(navigator.userAgent);
  }

  function ensureStyles() {
    if (document.getElementById("eq-install-styles")) return;
    const style = document.createElement("style");
    style.id = "eq-install-styles";
    style.textContent = `
      .install-panel{margin:22px 0 8px;padding:18px 18px 16px;border:1px solid #173c3428;border-radius:14px;background:#fffdf8}
      .install-panel h2{font:400 1.55rem/1.2 Georgia,"Times New Roman",serif;letter-spacing:-.03em;margin:0 0 8px}
      .install-panel p{margin:0 0 14px;color:#53675e;line-height:1.55;font-size:.95rem}
      .install-actions{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
      .install-btn{min-height:48px;padding:12px 18px;border:0;border-radius:8px;background:#173c34;color:#fff;font:600 .95rem/1.2 inherit;cursor:pointer}
      .install-btn.secondary{background:transparent;color:#173c34;border:1px solid #173c3435}
      .install-btn:disabled{opacity:.45;cursor:default}
      .install-steps{margin:12px 0 0;padding-left:1.15rem;color:#53675e;line-height:1.55;font-size:.9rem}
      .install-steps li{margin:0 0 6px}
      .install-note{font-size:.82rem;color:#53675e;margin-top:10px}
      .install-toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:#173c34;color:#fff;padding:12px 16px;border-radius:8px;font-size:.9rem;z-index:40;box-shadow:0 8px 24px #0004}
      dialog.install-help{border:1px solid #173c3430;border-radius:12px;background:#f7f5ed;color:#173c34;max-width:420px;width:90%;padding:28px}
      dialog.install-help::backdrop{background:#071d19aa}
      dialog.install-help h2{font:400 1.8rem/1.15 Georgia,serif;margin:0 0 12px}
      dialog.install-help button{margin-top:16px;background:#173c34;color:#fff;border:0;padding:12px 18px;border-radius:6px;min-height:44px;font:inherit;cursor:pointer}
    `;
    document.head.appendChild(style);
  }

  function toast(message) {
    const el = document.createElement("div");
    el.className = "install-toast";
    el.textContent = message;
    document.body.appendChild(el);
    setTimeout(() => el.remove(), 3200);
  }

  function mountPanel(host) {
    if (!host || document.getElementById("install-panel")) return;
    ensureStyles();

    if (isStandalone()) {
      host.insertAdjacentHTML(
        "beforeend",
        `<div class="install-panel" id="install-panel">
          <h2>On your home screen</h2>
          <p>${APP_NAME} is already installed as an app shortcut on this device.</p>
        </div>`
      );
      return;
    }

    host.insertAdjacentHTML(
      "beforeend",
      `<div class="install-panel" id="install-panel">
        <h2>Add to your phone</h2>
        <p>Save <strong>${APP_NAME}</strong> as a home-screen icon so the quorum link is always one tap away.</p>
        <div class="install-actions">
          <button type="button" class="install-btn" id="install-btn">Add shortcut / home screen icon</button>
          <button type="button" class="install-btn secondary" id="install-help-btn">How to install</button>
        </div>
        <p class="install-note" id="install-status"></p>
      </div>
      <dialog class="install-help" id="install-help">
        <h2>Add to Home Screen</h2>
        <div id="install-help-body"></div>
        <button type="button" id="install-help-close">Close</button>
      </dialog>`
    );

    const btn = document.getElementById("install-btn");
    const helpBtn = document.getElementById("install-help-btn");
    const help = document.getElementById("install-help");
    const helpBody = document.getElementById("install-help-body");
    const status = document.getElementById("install-status");
    const close = document.getElementById("install-help-close");

    function iosSteps() {
      return `<ol class="install-steps">
        <li>Tap the <strong>Share</strong> button in Safari (square with an arrow).</li>
        <li>Scroll and tap <strong>Add to Home Screen</strong>.</li>
        <li>Confirm the name <strong>${APP_NAME}</strong>, then tap <strong>Add</strong>.</li>
      </ol>`;
    }

    function androidSteps() {
      return `<ol class="install-steps">
        <li>Tap <strong>Add shortcut / home screen icon</strong> above if the prompt appears.</li>
        <li>Or open the browser menu (⋮) and choose <strong>Install app</strong> or <strong>Add to Home screen</strong>.</li>
        <li>Confirm to place <strong>${APP_NAME}</strong> on your home screen.</li>
      </ol>`;
    }

    function desktopSteps() {
      return `<ol class="install-steps">
        <li>In Chrome or Edge, open the browser menu and choose <strong>Install Brother Smith's Elders Quorum Discussions</strong> / <strong>Install app</strong>.</li>
        <li>Or click the install icon in the address bar if it appears.</li>
        <li>On a phone, open this same link in Safari or Chrome and use Add to Home Screen.</li>
      </ol>`;
    }

    function showHelp() {
      if (isIos()) helpBody.innerHTML = iosSteps();
      else if (isAndroid()) helpBody.innerHTML = androidSteps();
      else helpBody.innerHTML = desktopSteps();
      help.showModal();
    }

    helpBtn.addEventListener("click", showHelp);
    close.addEventListener("click", () => help.close());

    btn.addEventListener("click", async () => {
      if (deferredPrompt) {
        deferredPrompt.prompt();
        const choice = await deferredPrompt.userChoice;
        deferredPrompt = null;
        if (choice.outcome === "accepted") {
          status.textContent = "Added to your home screen.";
          toast("Shortcut added");
          btn.disabled = true;
        } else {
          status.textContent = "Install dismissed. You can try again anytime.";
        }
        return;
      }

      if (isIos()) {
        showHelp();
        status.textContent = "On iPhone/iPad, use Share → Add to Home Screen.";
        return;
      }

      showHelp();
      status.textContent =
        "If a one-tap install isn’t available yet, use the steps above. After you visit once over HTTPS, many phones will offer Install app.";
    });

    if (isIos()) {
      status.textContent = "iPhone tip: use Safari → Share → Add to Home Screen.";
    }
  }

  window.addEventListener("beforeinstallprompt", (e) => {
    e.preventDefault();
    deferredPrompt = e;
    const status = document.getElementById("install-status");
    if (status) status.textContent = "Ready to add a home-screen shortcut.";
  });

  window.addEventListener("appinstalled", () => {
    deferredPrompt = null;
    const status = document.getElementById("install-status");
    if (status) status.textContent = `${APP_NAME} is on your home screen.`;
    toast("App shortcut installed");
  });

  function registerSw() {
    if (!("serviceWorker" in navigator)) return;
    const swUrl = new URL("sw.js", document.baseURI || location.href);
    navigator.serviceWorker.register(swUrl).catch(() => {});
  }

  function boot() {
    const host = document.getElementById("install-host");
    if (host) mountPanel(host);
    registerSw();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
