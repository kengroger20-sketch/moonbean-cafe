// ข้อมูลร้าน (สมมติทั้งหมด) แก้ที่นี่ที่เดียว ทั้งเว็บเปลี่ยนตาม
window.SHOP = {
  name: "MOONBEAN CAFE",
  tagline: "A Little Moment of Warmth",
  currency: "฿",
  timezone: "Asia/Yangon",        // เขตเวลาของร้าน ใช้คำนวณสถานะ "เปิดอยู่ตอนนี้"
  demoNotice: true,               // true = แสดงป้าย "เว็บไซต์ตัวอย่าง"  ตอนส่งมอบร้านจริงให้เปลี่ยนเป็น false
  address: { th: "99 ถนนตัวอย่าง ท่าขี้เหล็ก (ที่อยู่สมมติ)" },
  // days: 0 = อาทิตย์ ... 6 = เสาร์
  hours: [
    { label: { th: "จันทร์ – ศุกร์" },  days: [1, 2, 3, 4, 5], open: "08:00", close: "18:00" },
    { label: { th: "เสาร์ – อาทิตย์" }, days: [6, 0],          open: "08:00", close: "19:00" }
  ],
  phone: "000-000-0000",
  email: "hello@example.com",
  social: [],                       // ตัวอย่าง: [{ label: "Facebook", url: "https://..." }]
  mapUrl: "",                       // ลิงก์ Google Maps จริง (ถ้ามี) จะแสดงปุ่ม "เปิดแผนที่"
  siteUrl: ""                       // เว้นว่าง = ใช้ที่อยู่ของหน้าเว็บที่เปิดอยู่ (ใช้สร้าง QR)
};
