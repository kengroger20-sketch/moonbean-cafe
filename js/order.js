/* คำนวณราคา + สร้างข้อความสั่งซื้อ (ใช้ร่วมกันระหว่างหน้ารายละเอียดและหน้าติดต่อ)
   sel = { groupId: choiceId }  เช่น { temp: "iced", sweet: "less" } */
(function () {
  "use strict";
  window.defaultSel = function (m) { var s = {}; (m.options || []).forEach(function (g) { s[g.id] = g.choices[0].id; }); return s; };
  window.selFromString = function (m, str) {            // "temp:iced,sweet:less" → sel (ตรวจว่าค่าถูกต้องเท่านั้น)
    var s = defaultSel(m);
    String(str || "").split(",").forEach(function (p) {
      var kv = p.split(":"), g = (m.options || []).filter(function (x) { return x.id === kv[0]; })[0];
      if (g && g.choices.some(function (c) { return c.id === kv[1]; })) s[g.id] = kv[1];
    });
    return s;
  };
  window.selToString = function (sel) { return Object.keys(sel).map(function (k) { return k + ":" + sel[k]; }).join(","); };
  window.priceOf = function (m, sel) {
    return (m.options || []).reduce(function (sum, g) { var c = g.choices.filter(function (x) { return x.id === sel[g.id]; })[0]; return sum + (c ? c.delta : 0); }, m.price);
  };
  window.orderText = function (m, sel) {
    var opts = (m.options || []).map(function (g) { var c = g.choices.filter(function (x) { return x.id === sel[g.id]; })[0]; return c ? L(c.label) : ""; }).filter(Boolean);
    return t("order.hello") + "\n• " + L(m.name) + (opts.length ? " (" + opts.join(", ") + ")" : "") + "\n" + t("order.total") + " " + moneyText(priceOf(m, sel)) + "\n" + t("order.thanks");
  };
  // คัดลอกด้วย Clipboard API ก่อน ถ้าไม่มีหรือถูกปฏิเสธ จึงลองวิธีเดิม (execCommand)
  function legacyCopy(text) {
    return new Promise(function (res, rej) {
      var a = document.createElement("textarea"), ok = false; a.value = text; a.setAttribute("readonly", ""); a.style.cssText = "position:fixed;top:0;left:0;opacity:0";
      document.body.appendChild(a); a.select(); a.setSelectionRange(0, text.length);
      try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
      a.remove(); ok ? res() : rej(new Error("copy failed"));
    });
  }
  window.copyText = function (text) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(text).catch(function () { return legacyCopy(text); });
    return legacyCopy(text);
  };
})();
