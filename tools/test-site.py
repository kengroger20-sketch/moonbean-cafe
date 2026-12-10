#!/usr/bin/env python3
"""ทดสอบอัตโนมัติ (ต้องมี playwright): เปิดเซิร์ฟเวอร์ก่อน  python3 -m http.server 8123  แล้วรัน python3 tools/test-site.py"""
import sys, re, json
from playwright.sync_api import sync_playwright
BASE = "http://localhost:8123/"
fails = []
def check(ok, msg):
    if not ok: fails.append(msg); print("FAIL", msg)
with sync_playwright() as p:
    b = p.chromium.launch()
    ids = json.loads(open("/tmp/ids.json").read())
    for w in (360, 768, 1024, 1440):
        pg = b.new_page(viewport={"width": w, "height": 900}); errs = []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append(str(e)))
        urls = ["index.html", "menu.html", "about.html", "gallery.html", "contact.html", "contact.html?order=latte&o=temp:iced", "item.html?id=nope"] + (["item.html?id=" + i for i in ids] if w in (360, 1440) else [])
        for u in urls:
            pg.goto(BASE + u); pg.wait_for_timeout(120)
            check(not pg.evaluate("document.documentElement.scrollWidth > innerWidth"), f"overflow {w}px {u}")
            check(pg.evaluate("document.querySelectorAll('img:not([alt])').length") == 0, f"img without alt {u}")
            check(pg.locator("h1").count() == 1, f"h1 count {u}")
        check(not errs, f"console errors @{w}: {errs[:3]}")
        pg.close()
    pg = b.new_page(viewport={"width": 390, "height": 800})
    # ตัวกรอง/ค้นหา
    pg.goto(BASE + "menu.html"); pg.click('.chip[data-cat="bakery"]'); n = pg.locator(".card").count(); check(n == 4, f"bakery count {n}")
    pg.fill("#q", "ลาเต้"); pg.wait_for_timeout(100); n = pg.locator(".card").count(); check(n == 0, f"search+cat should be 0 got {n}")
    pg.click('.chip[data-cat="all"]'); n = pg.locator(".card").count(); check(n >= 3, f"search latte {n}")
    pg.fill("#q", "zzzz"); check(pg.locator(".empty").count() == 1, "empty state")
    # ราคาตามตัวเลือก
    pg.goto(BASE + "item.html?id=latte"); pg.check("#o-temp-frappe"); check("85" in pg.inner_text("#total"), "latte frappe = 85")
    check("o=temp%3Afrappe" in pg.get_attribute("#go", "href"), "contact link carries options")
    pg.goto(BASE + "contact.html?order=latte&o=temp:iced"); v = pg.input_value("#order-text"); check("เย็น" in v and "฿80" in v, "order text " + v)
    # ป้ายขายดี จากข้อมูลจริงเท่านั้น
    pg.goto(BASE + "menu.html"); check(pg.locator(".badge--bestseller").count() == 0, "no bestseller without data")
    pg.evaluate("window.POPULARITY={latte:{overallRank:1,categoryRank:1,orders:9}}")
    pg.close()
    # สลับภาพจริง: สร้าง latte.webp ปลอมแล้วลงทะเบียน
    import os
    open("assets/images/menu/latte.webp", "wb").write(open("/tmp/fake.webp", "rb").read())
    os.system("python3 tools/update-photos.py >/dev/null")
    pg = b.new_page(); pg.goto(BASE + "item.html?id=latte"); pg.wait_for_timeout(300)
    check(".webp" in pg.get_attribute(".detail img", "src"), "real photo used"); check(pg.locator(".media__tag").count() == 0, "sample tag removed with real photo")
    pg.goto(BASE + "menu.html"); check(".webp" not in pg.get_attribute('a[href="item.html?id=americano"] img', "src"), "others keep their own photo")
    os.remove("assets/images/menu/latte.webp"); os.system("python3 tools/update-photos.py >/dev/null")
    # คีย์บอร์ดเมนูมือถือ + lightbox
    pg = b.new_page(viewport={"width": 390, "height": 800}); pg.goto(BASE + "index.html")
    pg.click(".nav-toggle"); check(pg.get_attribute(".nav-toggle", "aria-expanded") == "true", "hamburger opens"); pg.keyboard.press("Escape"); check(pg.get_attribute(".nav-toggle", "aria-expanded") == "false", "esc closes")
    pg.goto(BASE + "gallery.html"); pg.click(".gal >> nth=0"); check(pg.evaluate("document.getElementById('lightbox').open"), "lightbox open"); pg.keyboard.press("ArrowRight"); check("2/8" in pg.inner_text("#lb-cap"), "lightbox next"); pg.keyboard.press("Escape")
    pg.goto(BASE + "contact.html"); check(pg.locator("#qr svg").count() == 1, "QR rendered")
    b.close()
print("FAILED" if fails else "ALL PASSED", len(fails))
sys.exit(1 if fails else 0)
