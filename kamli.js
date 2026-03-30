(function () {
  function getStoredTheme() {
    return localStorage.getItem("kamliTheme");
  }

  function applyTheme(theme) {
    const t = theme === "dark" ? "dark" : "light";
    document.documentElement.setAttribute("data-theme", t);
    localStorage.setItem("kamliTheme", t);
    const btn = document.getElementById("kamliThemeBtn");
    if (btn) {
      btn.setAttribute("aria-pressed", t === "dark");
      btn.textContent = t === "dark" ? "وضع فاتح" : "وضع داكن";
    }
  }

  function init() {
    const saved = getStoredTheme();
    if (saved === "dark" || saved === "light") {
      applyTheme(saved);
    } else if (
      window.matchMedia &&
      window.matchMedia("(prefers-color-scheme: dark)").matches
    ) {
      applyTheme("dark");
    } else {
      applyTheme("light");
    }

    const btn = document.getElementById("kamliThemeBtn");
    if (btn) {
      btn.addEventListener("click", () => {
        const cur = document.documentElement.getAttribute("data-theme");
        applyTheme(cur === "dark" ? "light" : "dark");
      });
    }
  }

  document.addEventListener("DOMContentLoaded", init);
})();
