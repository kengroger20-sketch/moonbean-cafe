// ระบบสลับภาษา
(function () {
  const DEFAULT_LANG = "th";
  const HTML_LANG = { th: "th", my: "my", zh: "zh-CN", en: "en" };
  const STORAGE_KEY = "moonbean-lang";

  const isSupported = (lang) => Object.keys(HTML_LANG).includes(lang);

  // ลำดับการเลือก: ลิงก์ (?lang=) > ที่เคยเลือกไว้ > ภาษาไทย
  function getStartLang() {
    const fromUrl = new URLSearchParams(location.search).get("lang");
    if (isSupported(fromUrl)) return fromUrl;
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (isSupported(saved)) return saved;
    } catch (e) { /* บางเบราว์เซอร์ปิดการจำค่าไว้ */ }
    return DEFAULT_LANG;
  }

  function setLang(lang) {
    const text = window.LANGS[lang];
    document.documentElement.lang = HTML_LANG[lang];

    // เปลี่ยนข้อความทุกจุดที่มีป้าย data-i18n
    document.querySelectorAll("[data-i18n]").forEach((element) => {
      const value = text[element.dataset.i18n];
      if (value) element.textContent = value;
    });

    // ย้ายสีดำไปที่ปุ่มภาษาปัจจุบัน
    document.querySelectorAll("[data-lang]").forEach((button) => {
      button.setAttribute("aria-pressed", String(button.dataset.lang === lang));
    });

    // แจ้งให้ render.js วาดเมนูและแกลเลอรีใหม่
    document.dispatchEvent(new CustomEvent("langchange", { detail: { lang, text } }));
  }

  function chooseLang(lang) {
    setLang(lang);
    try { localStorage.setItem(STORAGE_KEY, lang); } catch (e) {}
    const url = new URL(location.href);
    url.searchParams.set("lang", lang);
    try { history.replaceState(null, "", url); } catch (e) {}
  }

  document.querySelectorAll("[data-lang]").forEach((button) => {
    button.addEventListener("click", () => chooseLang(button.dataset.lang));
  });

  setLang(getStartLang());
})();
