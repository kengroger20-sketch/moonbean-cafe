// วิธีใช้: node tools/check-translations.js
const fs = require("fs");
const path = require("path");
const root = path.join(__dirname, "..");

global.window = {};
["th", "my", "zh", "en"].forEach((l) => require(path.join(root, "data/lang", l + ".js")));

const html = fs.readFileSync(path.join(root, "index.html"), "utf8");
const used = [...html.matchAll(/data-i18n="([^"]+)"/g)].map((m) => m[1]);

require(path.join(root, "data/menu.js"));
window.MENU.forEach((group) => used.push(group.category));
["beans", "pour", "window"].forEach((id) => used.push("gallery." + id));

["scan", "save", "pending"].forEach((id) => used.push("qr." + id));

let problems = 0;
for (const group of window.MENU) {
  for (const item of group.items) {
    for (const lang of Object.keys(window.LANGS)) {
      if (!item.name[lang]) { console.log(`${lang}: ขาดชื่อเมนูราคา ${item.price}`); problems++; }
    }
  }
}
for (const [lang, text] of Object.entries(window.LANGS)) {
  for (const key of used) {
    if (!text[key]) { console.log(`${lang}: ขาด ${key}`); problems++; }
  }
}
console.log(problems ? `พบปัญหา ${problems} จุด` : `ครบทุกภาษา (${used.length} ข้อความ)`);
process.exit(problems ? 1 : 0);
