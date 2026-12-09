// ข้อมูลความนิยมจากยอดขายจริง ตอนนี้ว่างเปล่าโดยตั้งใจ (เวอร์ชันสาธิตไม่สร้างข้อมูลยอดขายปลอม)
// เมื่อมีระบบสั่งซื้อ ให้ระบบหลังบ้านสร้างข้อมูลรูปแบบนี้ แล้วป้าย "ขายดี" จะขึ้นเอง ไม่ต้องแก้โค้ด:
//   window.POPULARITY = {
//     "latte":    { overallRank: 1, categoryRank: 1, orders: 320 },
//     "americano":{ overallRank: 3, categoryRank: 2, orders: 210 }
//   };
// เกณฑ์เริ่มต้น: categoryRank === 1 หรือ overallRank <= 3 แสดง "ขายดี" (ปรับที่ js/cards.js)
window.POPULARITY = {};
