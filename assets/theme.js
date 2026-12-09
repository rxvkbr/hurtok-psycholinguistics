// Тема сайту: світла або темна. Спершу береться вибір людини, потім налаштування системи.
(function () {
  var K = "hurtok-theme", root = document.documentElement;
  function sys() { return matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark"; }
  function get() { try { return localStorage.getItem(K) || sys(); } catch (e) { return sys(); } }
  function set(t) { root.dataset.theme = t; try { localStorage.setItem(K, t); } catch (e) {} label(); }
  function label() {
    document.querySelectorAll("[data-theme-toggle]").forEach(function (b) {
      var light = root.dataset.theme === "light", en = (root.lang || "").indexOf("en") === 0;
      b.textContent = light ? (en ? "☾ Dark" : "☾ Темна") : (en ? "☀ Light" : "☀ Світла");
      b.setAttribute("aria-label", light ? (en ? "Switch to dark theme" : "Увімкнути темну тему") : (en ? "Switch to light theme" : "Увімкнути світлу тему"));
    });
  }
  root.dataset.theme = get();
  document.addEventListener("DOMContentLoaded", function () {
    label();
    document.querySelectorAll("[data-theme-toggle]").forEach(function (b) {
      b.addEventListener("click", function () { set(root.dataset.theme === "light" ? "dark" : "light"); });
    });
  });
})();
