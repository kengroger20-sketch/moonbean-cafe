# รายการภาพที่ต้องเปลี่ยนเป็นภาพถ่ายจริง

ภาพทุกชิ้นตอนนี้เป็น **ภาพวาดชั่วคราว (.svg)** วิธีเปลี่ยน: วางไฟล์ภาพจริงโดย **ใช้ชื่อเดียวกัน** (นามสกุล `.webp` แนะนำ หรือ `.jpg`) ในโฟลเดอร์เดียวกัน แล้วรัน `python3 tools/update-photos.py` เว็บจะใช้ภาพจริงทันที และป้าย "ภาพประกอบตัวอย่าง" จะหายไปเอง (ภาพที่ยังไม่เปลี่ยนใช้ภาพวาดเดิมต่อ)

## ภาพเมนู 24 ภาพ — `assets/images/menu/<ชื่อ>.webp`
ขนาดแนะนำ **1200 × 1500 px (สัดส่วน 4:5 แนวตั้ง)** ขนาดไฟล์ไม่เกิน ~200 KB · วางตัวสินค้าตรงกลาง เว้นขอบรอบ ๆ ราว 8% เพราะการ์ดอาจครอปเล็กน้อย

| หมวด | ไฟล์ | มุมถ่ายที่แนะนำ |
|---|---|---|
| กาแฟ | espresso, americano, latte, cappuccino, drip-coffee | มองจากด้านบน 90° |
| นอนคอฟฟี่ | matcha-latte, thai-tea, dark-cocoa, peach-soda | แก้วตั้ง มุมระดับสายตา |
| ซิกเนเจอร์ | moonbean-latte, orange-espresso, salted-caramel-latte, coconut-cold-brew | แก้วตั้ง มุมระดับสายตา |
| เบเกอรี | butter-croissant, almond-croissant, cream-scone, blueberry-muffin | มองจากด้านบน/เฉียง 45° |
| ของหวาน | ny-cheesecake, chocolate-brownie, tiramisu, honey-toast | เฉียง 30–45° |
| อาหาร | avocado-toast, chicken-sandwich, carbonara | มองจากด้านบน/เฉียง 45° |

## ภาพแกลเลอรี 8 ภาพ — `assets/images/gallery/`
| ไฟล์ | สัดส่วน | ขนาดแนะนำ |
|---|---|---|
| gallery-01-counter | 4:5 | 1200 × 1500 |
| gallery-02-window | 4:5 | 1200 × 1500 |
| gallery-03-beans | 1:1 | 1200 × 1200 |
| gallery-04-pastry | 4:5 | 1200 × 1500 |
| gallery-05-latte-art | 1:1 | 1200 × 1200 |
| gallery-06-flatlay | 4:3 | 1600 × 1200 |
| gallery-07-sign | 4:5 | 1200 × 1500 |
| gallery-08-mugs | 4:3 | 1600 × 1200 |

(สัดส่วนเปลี่ยนได้ แกลเลอรีจัดแบบคอลัมน์รองรับภาพหลายสัดส่วน — ถ้าเปลี่ยนสัดส่วน ให้ใส่ขนาดจริงอัตโนมัติด้วย `update-photos.py` ซึ่งต้องมี Pillow)

## ภาพหลัก
| ไฟล์ | ใช้ที่ | สัดส่วน | ขนาดแนะนำ |
|---|---|---|---|
| assets/images/hero.webp | ภาพหลักหน้าแรก | 4:3 | **2400 × 1800** (ไม่เกิน ~300 KB) |
| assets/images/about-main.webp | หน้าแรก (เรื่องราว) + หน้าเกี่ยวกับเรา | 4:5 | 1200 × 1500 |
| assets/images/og-cover.png | ภาพตัวอย่างเวลาแชร์ลิงก์ (Facebook/LINE) | 1.91:1 | **1200 × 630** (ต้องเปลี่ยนเป็นไฟล์ .png/.jpg เอง และแก้ชื่อใน `<meta property="og:image">` ทั้ง 6 หน้า) |
| assets/images/map.svg | แผนที่ตัวอย่าง | 16:10 | แทนด้วยภาพแผนที่จริงหรือปุ่ม Google Maps (ตั้ง `mapUrl` ใน data/shop.js) |

## เมื่อใช้ภาพถ่ายจากเว็บ (Unsplash/Pexels ฯลฯ)
เพิ่มรายการใน `data/credits.js` (ชื่อภาพ ช่างภาพ แหล่งที่มา ลิงก์ ไลเซนส์) — จะแสดงในหน้าแกลเลอรี #เครดิตภาพ อัตโนมัติ

## หมายเหตุภาพที่ใช้แทน (ภาพถ่าย Pexels ชุดแรก)
- `menu/peach-soda` เป็นภาพเครื่องดื่มพีชและเบอร์รี ยืนยันไม่ได้ว่าเป็นโซดา
- `menu/coconut-cold-brew` เป็นกาแฟเย็น ไม่เห็นมะพร้าวชัดในภาพ
- `menu/moonbean-latte` ใช้ภาพ flat white ลาเต้อาร์ตเป็นภาพแทน ไม่ใช่สินค้า MOONBEAN ที่มีตราร้าน
- ยังขาด `og-cover.png` (1200×630) และแผนที่จริง (`map.svg` / `mapUrl` ใน `data/shop.js`)
