/* หน้าเมนู: กรองตามหมวด + ค้นหา + จำสถานะไว้ใน URL (?cat=coffee&q=ลาเต้) */
(function () {
  "use strict";
  var qs = new URLSearchParams(location.search);
  var state = { cat: CATEGORIES.some(function (c) { return c.id === qs.get("cat"); }) ? qs.get("cat") : "all", q: qs.get("q") || "" };
  var chips = document.getElementById("chips"), list = document.getElementById("menu-list"), input = document.getElementById("q"), clear = document.getElementById("q-clear"), count = document.getElementById("count");
  var norm = function (s) { return String(s).toLowerCase().replace(/\s+/g, ""); };

  function match(m) {
    if (state.cat !== "all" && m.category !== state.cat) return false;
    if (!state.q.trim()) return true;
    var c = catOf(m.category), hay = norm(L(m.name) + (c ? c.en + L(c.name) : "") + L(m.description) + m.id);
    return hay.indexOf(norm(state.q)) >= 0;
  }
  function chipsHTML() {
    var all = [{ id: "all", label: t("menu.all"), n: MENU.length }].concat(CATEGORIES.map(function (c) { return { id: c.id, label: L(c.name), n: MENU.filter(function (m) { return m.category === c.id; }).length }; }));
    chips.innerHTML = all.map(function (c) {
      return '<button type="button" class="chip" data-cat="' + c.id + '" aria-pressed="' + (state.cat === c.id) + '">' + esc(c.label) + ' <span class="chip__n">' + c.n + "</span></button>";
    }).join("");
  }
  function render() {
    var items = MENU.filter(match), html = "";
    if (!items.length) html = '<div class="empty"><p>' + esc(t("menu.empty")) + "</p></div>";
    else if (state.cat === "all" && !state.q.trim()) {
      html = CATEGORIES.map(function (c) {
        var g = items.filter(function (m) { return m.category === c.id; });
        return g.length ? '<section class="menu-group" aria-labelledby="g-' + c.id + '"><div class="menu-group__head"><h2 id="g-' + c.id + '">' + esc(L(c.name)) + '<span lang="en">' + esc(c.en) + "</span></h2><p>" + esc(L(c.blurb)) + '</p></div><div class="grid-cards">' + g.map(cardHTML).join("") + "</div></section>" : "";
      }).join("");
    } else html = '<div class="grid-cards">' + items.map(cardHTML).join("") + "</div>";
    list.innerHTML = html;
    count.textContent = items.length + " " + t("menu.count");
    clear.hidden = !state.q;
    chips.querySelectorAll(".chip").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.cat === state.cat)); });
    var p = new URLSearchParams(); if (state.cat !== "all") p.set("cat", state.cat); if (state.q.trim()) p.set("q", state.q.trim());
    history.replaceState(null, "", location.pathname + (p.toString() ? "?" + p : ""));
  }
  chipsHTML(); input.value = state.q;
  chips.addEventListener("click", function (e) { var b = e.target.closest(".chip"); if (!b) return; state.cat = b.dataset.cat; render(); });
  input.addEventListener("input", function () { state.q = input.value; render(); });
  clear.addEventListener("click", function () { state.q = ""; input.value = ""; render(); input.focus(); });
  render();
})();
