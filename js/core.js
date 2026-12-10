/* แกนกลาง: ฟังก์ชันแปลข้อความ, จัดรูปแบบราคา, สร้างแท็กรูปภาพ (สลับภาพจริง/ภาพชั่วคราวอัตโนมัติ), ป้ายกำกับ */
(function () {
  "use strict";
  var LANG = "th";                                   // เพิ่มภาษาอื่นภายหลัง: อ่านจาก localStorage/URL แล้วเปลี่ยนค่านี้
  var DICT = (window.LANGS && window.LANGS[LANG]) || {};

  window.LANG = LANG;
  window.t = function (key) { return DICT[key] !== undefined ? DICT[key] : key; };
  // L({th:"..",en:".."}) → ข้อความตามภาษาปัจจุบัน (ถ้าไม่มีใช้ภาษาไทย)
  window.L = function (o) { return o == null ? "" : typeof o === "string" ? o : (o[LANG] || o.th || ""); };
  window.esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };
  window.money = function (n) { return '<span class="price"><span class="price__cur">' + esc(SHOP.currency) + "</span>" + n + "</span>"; };
  window.moneyText = function (n) { return SHOP.currency + n; };
  window.catOf = function (id) { return CATEGORIES.filter(function (c) { return c.id === id; })[0]; };
  window.itemOf = function (id) { return MENU.filter(function (m) { return m.id === id; })[0]; };

  // แปลงข้อความในหน้า: <span data-i18n="key">  /  placeholder: data-i18n-ph  /  aria-label: data-i18n-aria
  window.applyI18n = function (root) {
    (root || document).querySelectorAll("[data-i18n]").forEach(function (el) { el.textContent = t(el.getAttribute("data-i18n")); });
    (root || document).querySelectorAll("[data-i18n-ph]").forEach(function (el) { el.setAttribute("placeholder", t(el.getAttribute("data-i18n-ph"))); });
    (root || document).querySelectorAll("[data-i18n-aria]").forEach(function (el) { el.setAttribute("aria-label", t(el.getAttribute("data-i18n-aria"))); });
  };

  /* ---------- รูปภาพ ----------
     base = เส้นทางไฟล์ไม่มีนามสกุล เช่น "menu/latte"
     ถ้า data/photos.js ลงทะเบียนภาพจริงไว้ → ใช้ assets/images/menu/latte.webp
     ถ้าไม่มี → ใช้ภาพวาดชั่วคราว assets/images/menu/latte.svg (และถ้าภาพจริงโหลดไม่ได้ ก็ถอยกลับมาใช้ .svg เอง) */
  window.photoInfo = function (base) {
    var p = (window.PHOTOS || {})[base];
    return p ? { src: "assets/images/" + base + "." + p.ext, real: true, w: p.w, h: p.h }
             : { src: "assets/images/" + base + ".svg", real: false };
  };
  window.img = function (base, alt, o) {
    o = o || {};
    var i = photoInfo(base), w = o.w || i.w || 800, h = o.h || i.h || 1000;
    var fb = "assets/images/" + base + ".svg";
    return '<img src="' + i.src + '" alt="' + esc(alt || "") + '" width="' + w + '" height="' + h + '" decoding="async"' +
      (o.eager ? ' fetchpriority="high"' : ' loading="lazy"') +
      ' data-photo="' + esc(base) + '" onerror="if(this.src.indexOf(\'.svg\')<0){this.onerror=null;this.src=\'' + fb + '\';}">';
  };
  window.isPlaceholder = function (base) { return !photoInfo(base).real; };
  window.sampleTag = function (base) { return isPlaceholder(base) ? '<span class="media__tag">' + esc(t("label.photo")) + "</span>" : ""; };

  /* รูปที่ฝังใน HTML (hero, about-main): ถ้าลงทะเบียนภาพจริงใน data/photos.js ให้สลับเป็นภาพจริงและซ่อนป้าย "ภาพประกอบตัวอย่าง" */
  function swapStatic() {
    var list = document.querySelectorAll("img[data-swap]");
    for (var k = 0; k < list.length; k++) {
      (function (el) {
        var i = photoInfo(el.getAttribute("data-swap")); if (!i.real) return;
        var tag = el.parentNode.querySelector(".media__tag"), fb = el.getAttribute("src");
        el.onerror = function () { el.onerror = null; el.src = fb; if (tag) tag.hidden = false; };
        el.src = i.src; if (tag) tag.hidden = true;
      })(list[k]);
    }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", swapStatic); else swapStatic();

  /* ---------- ป้ายกำกับ ----------
     "ขายดี" มาจาก data/popularity.js เท่านั้น (ข้อมูลยอดสั่งจริง) ไม่เขียนมือ
     ถ้ายังไม่มีข้อมูล ใช้ป้ายที่ตั้งเองในเมนู: ซิกเนเจอร์ / เมนูใหม่ / แนะนำ */
  window.labelsFor = function (item) {
    var out = [], pop = (window.POPULARITY || {})[item.id];
    if (pop && (pop.categoryRank === 1 || pop.overallRank <= 3)) out.push({ cls: "bestseller", text: t("label.bestseller") });
    (item.labels || []).forEach(function (k) { out.push({ cls: k, text: t("label." + k) }); });
    return out.slice(0, 2);
  };
  window.badgesHTML = function (item) {
    var l = labelsFor(item);
    return l.length ? '<div class="badges">' + l.map(function (b) { return '<span class="badge badge--' + b.cls + '">' + esc(b.text) + "</span>"; }).join("") + "</div>" : "";
  };

  /* ---------- เวลาเปิด-ปิด ---------- */
  function nowInShop() {
    try {
      var p = new Intl.DateTimeFormat("en-GB", { timeZone: SHOP.timezone, weekday: "short", hour: "2-digit", minute: "2-digit", hour12: false }).formatToParts(new Date());
      var g = function (t) { return p.filter(function (x) { return x.type === t; })[0].value; };
      var map = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 };
      return { day: map[g("weekday")], min: (+g("hour") % 24) * 60 + (+g("minute")) };
    } catch (e) { var d = new Date(); return { day: d.getDay(), min: d.getHours() * 60 + d.getMinutes() }; }
  }
  function toMin(s) { var a = s.split(":"); return +a[0] * 60 + +a[1]; }
  window.hoursToday = function () {
    var n = nowInShop();
    var row = SHOP.hours.filter(function (h) { return h.days.indexOf(n.day) >= 0; })[0];
    return { row: row, open: !!row && n.min >= toMin(row.open) && n.min < toMin(row.close), day: n.day };
  };
  window.hoursHTML = function () {
    var h = hoursToday();
    var rows = SHOP.hours.map(function (r) {
      var today = r === h.row;
      return '<li class="hours__row' + (today ? " is-today" : "") + '"><span>' + esc(L(r.label)) + (today ? ' <em class="hours__today">' + esc(t("hours.today")) + "</em>" : "") + "</span><span>" + r.open + " – " + r.close + "</span></li>";
    }).join("");
    return '<p class="hours__status ' + (h.open ? "is-open" : "is-closed") + '"><span class="dot" aria-hidden="true"></span>' + esc(t(h.open ? "hours.open" : "hours.closed")) + '</p><ul class="hours">' + rows + "</ul>";
  };

  /* ---------- เมนูหน้าตา การ์ด ---------- */
  window.cardHTML = function (m) {
    var c = catOf(m.category), name = L(m.name);
    return '<a class="card" href="item.html?id=' + encodeURIComponent(m.id) + '" aria-label="' + esc(name + " " + moneyText(m.price)) + '">' +
      '<div class="media media--4x5">' + img("menu/" + m.id, name, { w: 800, h: 1000 }) + badgesHTML(m) + "</div>" +
      '<div class="card__body"><span class="card__cat" lang="en">' + esc(c ? c.en : "") + '</span><h3 class="card__name">' + esc(name) + "</h3>" +
      '<p class="card__desc">' + esc(L(m.description)) + "</p>" +
      '<div class="card__foot">' + money(m.price) + '<span class="card__go" aria-hidden="true">' + esc(t("detail.about")) + " →</span></div></div></a>";
  };
})();
