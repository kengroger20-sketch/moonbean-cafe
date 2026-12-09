/* หน้ารายละเอียดเมนู: item.html?id=latte */
(function () {
  "use strict";
  var root = document.getElementById("item-root");
  var params = new URLSearchParams(location.search), m = itemOf(params.get("id"));
  if (!m) {
    document.title = t("detail.notfound") + " | " + SHOP.name;
    root.innerHTML = '<div class="empty empty--page"><h1>' + esc(t("detail.notfound")) + "</h1><p>" + esc(t("detail.notfound.sub")) + '</p><a class="btn" href="menu.html">' + esc(t("detail.back")) + "</a></div>";
    return;
  }
  var c = catOf(m.category), name = L(m.name), sel = selFromString(m, params.get("o"));
  document.title = name + " " + moneyText(m.price) + " | " + SHOP.name;
  var md = document.querySelector('meta[name="description"]'); if (md) md.content = name + " – " + L(m.description);
  var og = function (p, v) { var e = document.querySelector('meta[property="' + p + '"]'); if (e) e.content = v; };
  og("og:title", name + " | " + SHOP.name); og("og:description", L(m.description));

  var optHTML = (m.options || []).map(function (g) {
    var single = g.choices.length === 1;
    return '<fieldset class="opt"><legend>' + esc(L(g.label)) + '</legend><div class="opt__row">' + g.choices.map(function (ch) {
      var id = "o-" + g.id + "-" + ch.id;
      return '<span><input type="radio" name="' + g.id + '" id="' + id + '" value="' + ch.id + '"' + (sel[g.id] === ch.id ? " checked" : "") + (single ? " disabled" : "") + '><label for="' + id + '">' + esc(L(ch.label)) + (ch.delta ? ' <span class="opt__delta">+' + ch.delta + "</span>" : "") + "</label></span>";
    }).join("") + "</div></fieldset>";
  }).join("");

  var ing = (L(m.ingredients) || []);
  var cont = m.contains && m.contains.length ? '<p class="detail__contains"><strong>' + esc(t("detail.contains")) + ":</strong> " + esc(m.contains.join(", ")) + "</p>" : "";

  root.innerHTML =
    '<nav class="crumbs" aria-label="breadcrumb"><a href="menu.html">← ' + esc(t("detail.back")) + '</a></nav>' +
    '<article class="detail"><div class="detail__media"><div class="media media--4x5">' + img("menu/" + m.id, name, { w: 1200, h: 1500, eager: true }) + badgesHTML(m) + sampleTag("menu/" + m.id) + "</div></div>" +
    '<div class="detail__body"><a class="card__cat detail__cat" href="menu.html?cat=' + m.category + '">' + '<span lang="en">' + esc(c.en) + "</span> · " + esc(L(c.name)) + "</a>" +
    "<h1>" + esc(name) + '</h1><p class="detail__price">' + money(m.price) + '<span class="detail__from" id="from"></span></p>' +
    '<p class="detail__desc">' + esc(L(m.description)) + "</p>" +
    '<form class="detail__opts" id="opts" onsubmit="return false">' + optHTML + "</form>" +
    '<div class="detail__total"><span>' + esc(t("order.total")) + '</span><output id="total" aria-live="polite"></output></div>' +
    '<div class="detail__cta"><button class="btn btn--block" type="button" id="copy">' + esc(t("detail.share")) + '</button><a class="btn btn--ghost btn--block" id="go" href="contact.html">' + esc(t("detail.go.contact")) + "</a></div>" +
    '<p class="sr-only" role="status" id="copied"></p>' +
    '<div class="copy-fallback" id="copy-fallback" hidden><p class="copy-fallback__msg" role="alert" id="copy-fail-msg"></p><label class="sr-only" for="copy-fallback-text">' + esc(t("contact.order")) + '</label><textarea id="copy-fallback-text" rows="5" readonly></textarea></div>' +
    '<div class="detail__info"><h2>' + esc(t("detail.ingredients")) + "</h2><ul class=\"tags\">" + ing.map(function (i) { return "<li>" + esc(i) + "</li>"; }).join("") + "</ul>" + cont +
    '<p class="detail__note">' + esc(t("detail.note")) + "</p></div></div></article>";

  var form = document.getElementById("opts"), total = document.getElementById("total"), go = document.getElementById("go"), copied = document.getElementById("copied"), copyBtn = document.getElementById("copy");
  function update() {
    form.querySelectorAll("input:checked").forEach(function (i) { sel[i.name] = i.value; });
    total.innerHTML = money(priceOf(m, sel));
    go.href = "contact.html?order=" + encodeURIComponent(m.id) + "&o=" + encodeURIComponent(selToString(sel));
    var p = new URLSearchParams({ id: m.id }); if ((m.options || []).length) p.set("o", selToString(sel));
    history.replaceState(null, "", "item.html?" + p);
  }
  form.addEventListener("change", update); update();
  copyBtn.addEventListener("click", function () {
    var text = orderText(m, sel), fb = document.getElementById("copy-fallback");
    copyText(text).then(function () {
      fb.hidden = true;
      copyBtn.textContent = t("contact.order.copied"); copied.textContent = t("contact.order.copied"); setTimeout(function () { copyBtn.textContent = t("detail.share"); }, 2000);
    }, function () {
      // คัดลอกไม่สำเร็จ: แจ้งผู้ใช้ และแสดงข้อความให้เลือกคัดลอกเอง
      var ta = document.getElementById("copy-fallback-text");
      ta.value = text; document.getElementById("copy-fail-msg").textContent = t("copy.failed"); fb.hidden = false;
      ta.focus(); ta.select();
    });
  });

  var rel = MENU.filter(function (x) { return x.category === m.category && x.id !== m.id; }).slice(0, 4);
  if (rel.length) document.getElementById("related").innerHTML = '<div class="container"><div class="section-head"><h2>' + esc(t("detail.related")) + '</h2></div><div class="grid-cards">' + rel.map(cardHTML).join("") + "</div></div>";
  else document.getElementById("related").remove();
})();
