// ตรวจข้อมูลเมนู: node tools/validate-data.js
const fs = require("fs"), vm = require("vm"), path = require("path");
const ctx = { window: {} }; vm.createContext(ctx);
["categories", "menu", "gallery"].forEach(f => vm.runInContext(fs.readFileSync(path.join(__dirname, "../data/" + f + ".js"), "utf8").replace(/^const /gm, "var "), ctx));
const w = ctx.window, ids = new Set(), errs = [];
const cats = new Set(w.CATEGORIES.map(c => c.id));
w.MENU.forEach(m => {
  if (ids.has(m.id)) errs.push("ซ้ำ id " + m.id); ids.add(m.id);
  if (!/^[a-z0-9-]+$/.test(m.id)) errs.push("id ไม่ถูกรูปแบบ " + m.id);
  if (!cats.has(m.category)) errs.push(m.id + ": หมวดไม่ถูกต้อง");
  if (!(m.price > 0)) errs.push(m.id + ": ราคา");
  if (!m.name.th || !m.description.th) errs.push(m.id + ": ขาดชื่อ/คำอธิบาย");
  if (!fs.existsSync(path.join(__dirname, "../assets/images/menu/" + m.id + ".svg")) && !["webp","jpg"].some(e => fs.existsSync(path.join(__dirname, "../assets/images/menu/" + m.id + "." + e)))) errs.push(m.id + ": ไม่มีไฟล์ภาพ");
});
console.log("เมนู", w.MENU.length, "รายการ,", errs.length ? "ปัญหา:\n" + errs.join("\n") : "ผ่านทั้งหมด");
process.exit(errs.length ? 1 : 0);
