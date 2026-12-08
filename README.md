# MOONBEAN CAFE (เว็บตัวอย่าง)

เว็บร้านกาแฟ 4 ภาษา (ไทย พม่า จีนตัวย่อ อังกฤษ) ใช้ HTML, CSS, JavaScript ล้วน
**ข้อมูลร้านทั้งหมดเป็นข้อมูลสมมติ**

## เปิดดูในเครื่อง
ดับเบิลคลิก `index.html`

## อยากแก้อะไร แก้ที่ไหน
| ต้องการแก้ | ไฟล์ |
|---|---|
| ราคาและชื่อเมนู | `data/menu.js` |
| เวลาเปิด โทร อีเมล | `data/shop.js` |
| ข้อความและที่อยู่ | `data/lang/th.js` `my.js` `zh.js` `en.js` |
| สี | `css/base.css` (ส่วน `:root`) |
| รูปภาพ | `assets/images/` |

หลังแก้ ถ้ามี Node.js ให้ตรวจคำแปล: `node tools/check-translations.js`

## นำขึ้น GitHub Pages (แนะนำให้ทำบนคอมพิวเตอร์)
1. สมัครบัญชีฟรีที่ github.com
2. กด New repository ตั้งชื่อ `moonbean-cafe` เลือก **Public**
3. กด "uploading an existing file"
4. แตก zip แล้วลาก **ไฟล์และโฟลเดอร์ข้างใน** ไปวาง (`index.html` ต้องอยู่ชั้นนอกสุด) แล้วกด Commit changes
5. ไปที่ Settings > Pages > Source: Deploy from a branch > `main` / `(root)` > Save
6. รอสักครู่ จะได้ลิงก์ `https://ชื่อผู้ใช้.github.io/moonbean-cafe/`

QR Code ในส่วน "ติดต่อ" จะสร้างเองจากลิงก์จริง และกดบันทึกภาพได้

## ข้อจำกัดของ GitHub Pages
GitHub ไม่อนุญาตให้ใช้เป็นโฮสต์ฟรีสำหรับดำเนินธุรกิจออนไลน์หรือร้านค้าออนไลน์
ใช้ทำ Portfolio ได้เหมาะ แต่ก่อนส่งมอบเว็บให้ร้านจริง ควรอ่านเงื่อนไขหรือเลือกโฮสต์อื่น
https://docs.github.com/pages/getting-started-with-github-pages/github-pages-limits

## ก่อนใช้กับร้านจริง
- ขออนุญาตก่อนใช้ชื่อ รูป และข้อมูลติดต่อของร้าน
- ให้เจ้าของภาษาตรวจคำแปลพม่าและจีน
- ทดสอบลิงก์ด้วยอินเทอร์เน็ตในพื้นที่จริง
- ลบข้อความ "เว็บตัวอย่าง" (`footer.demo`, `page.title`)

## ลิขสิทธิ์ของส่วนประกอบ
- ฟอนต์: ดูไฟล์ LICENSE ใน `assets/fonts/`
- `js/vendor/qrcode.js`: qrcode-generator โดย Kazuhiko Arase (MIT License)
