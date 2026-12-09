#!/usr/bin/env python3
"""สแกนภาพจริงใน assets/images/ (.webp/.jpg/.jpeg/.png) แล้วเขียน data/photos.js
ภาพชื่อเดียวกับ id เมนู เช่น assets/images/menu/latte.webp  → เว็บจะใช้ภาพจริงแทนภาพวาดชั่วคราวทันที
วิธีใช้: python3 tools/update-photos.py   (ติดตั้ง Pillow ถ้าต้องการให้ใส่ขนาดภาพอัตโนมัติ: pip install pillow)"""
import os, json
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
IMG = os.path.join(ROOT, "assets", "images")
try:
    from PIL import Image
except ImportError:
    Image = None
out = {}
for d, _, files in os.walk(IMG):
    for f in sorted(files):
        base, ext = os.path.splitext(f); ext = ext.lower().lstrip(".")
        if ext not in ("webp", "jpg", "jpeg", "png"): continue
        key = os.path.relpath(os.path.join(d, base), IMG).replace(os.sep, "/")
        if key in out and out[key]["ext"] == "webp": continue      # ชอบ webp มากกว่า
        e = {"ext": ext}
        if Image:
            with Image.open(os.path.join(d, f)) as im: e["w"], e["h"] = im.size
        out[key] = e
body = "// สร้างอัตโนมัติด้วย: python3 tools/update-photos.py (อย่าแก้มือ เว้นแต่จำเป็น)\nwindow.PHOTOS = " + json.dumps(out, indent=2, ensure_ascii=False) + ";\n"
open(os.path.join(ROOT, "data", "photos.js"), "w").write(body)
print("registered", len(out), "photos")
