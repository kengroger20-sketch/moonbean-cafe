// รายการเมนู (ข้อมูลสมมติ) ราคาเป็นบาท เขียนราคาที่เดียวในไฟล์นี้
//
// แต่ละเมนูมี:
//   id          ใช้เป็นชื่อไฟล์ภาพด้วย: assets/images/menu/<id>.webp  (ดูวิธีเปลี่ยนภาพใน README)
//   category    ต้องตรงกับ id ใน categories.js
//   name / description / ingredients   เป็นอ็อบเจ็กต์ตามภาษา { th: "..." } (เพิ่มภาษาอื่นภายหลังได้)
//   price       ราคาพื้นฐาน (บาท)
//   labels      "recommended" | "signature" | "new"  (ป้าย "ขายดี" มาจาก data/popularity.js เท่านั้น)
//   contains    สารก่อภูมิแพ้ที่อาจมี
//   options     กลุ่มตัวเลือก แต่ละตัวเลือกมี delta = ราคาที่บวกเพิ่ม (0 = ไม่เพิ่ม)

const TEMP = {
  id: "temp", label: { th: "รูปแบบ" },
  choices: [ { id: "hot", label: { th: "ร้อน" }, delta: 0 }, { id: "iced", label: { th: "เย็น" }, delta: 10 }, { id: "frappe", label: { th: "ปั่น" }, delta: 15 } ]
};
const TEMP_HOT_ICED = {
  id: "temp", label: { th: "รูปแบบ" },
  choices: [ { id: "hot", label: { th: "ร้อน" }, delta: 0 }, { id: "iced", label: { th: "เย็น" }, delta: 10 } ]
};
const ICED_ONLY = {
  id: "temp", label: { th: "รูปแบบ" },
  choices: [ { id: "iced", label: { th: "เย็น" }, delta: 0 } ]
};
const SWEET = {
  id: "sweet", label: { th: "ความหวาน" },
  choices: [ { id: "less", label: { th: "หวานน้อย" }, delta: 0 }, { id: "normal", label: { th: "หวานปกติ" }, delta: 0 }, { id: "more", label: { th: "หวานมาก" }, delta: 0 } ]
};
const WARM = {
  id: "warm", label: { th: "การเสิร์ฟ" },
  choices: [ { id: "warm", label: { th: "อุ่นก่อนเสิร์ฟ" }, delta: 0 }, { id: "plain", label: { th: "ไม่ต้องอุ่น" }, delta: 0 } ]
};

window.MENU = [
  /* ---------------- กาแฟ ---------------- */
  { id: "espresso", category: "coffee", price: 50, labels: [],
    name: { th: "เอสเพรสโซ" },
    description: { th: "ช็อตเดียวเข้มข้น หอมคาราเมลและโกโก้ ดื่มตรง ๆ หรือจิบช้า ๆ ก็อร่อย" },
    ingredients: { th: ["เมล็ดกาแฟคั่วกลาง", "น้ำ"] }, contains: [],
    options: [ { id: "shot", label: { th: "จำนวนช็อต" }, choices: [ { id: "single", label: { th: "1 ช็อต" }, delta: 0 }, { id: "double", label: { th: "2 ช็อต" }, delta: 20 } ] } ] },
  { id: "americano", category: "coffee", price: 60, labels: [],
    name: { th: "อเมริกาโน" },
    description: { th: "เอสเพรสโซผสมน้ำ รสสะอาด กลิ่นหอม ดื่มง่ายตลอดวัน" },
    ingredients: { th: ["เอสเพรสโซ", "น้ำ"] }, contains: [], options: [ TEMP_HOT_ICED ] },
  { id: "latte", category: "coffee", price: 70, labels: ["recommended"],
    name: { th: "ลาเต้" },
    description: { th: "เอสเพรสโซกับนมสดนุ่ม ๆ โฟมนมละเอียด รสกลมกล่อมไม่ขม" },
    ingredients: { th: ["เอสเพรสโซ", "นมสด"] }, contains: ["นม"], options: [ TEMP ] },
  { id: "cappuccino", category: "coffee", price: 70, labels: [],
    name: { th: "คาปูชิโน" },
    description: { th: "โฟมนมหนานุ่ม โรยผงโกโก้ รสเข้มกว่าลาเต้เล็กน้อย" },
    ingredients: { th: ["เอสเพรสโซ", "นมสด", "ผงโกโก้"] }, contains: ["นม"], options: [ TEMP_HOT_ICED ] },
  { id: "drip-coffee", category: "coffee", price: 85, labels: ["recommended"],
    name: { th: "กาแฟดริป" },
    description: { th: "ดริปทีละแก้ว ได้กลิ่นหอมชัดและรสสะอาด เหมาะกับคนชอบกาแฟแบบไม่ใส่นม" },
    ingredients: { th: ["เมล็ดกาแฟคั่วกลาง", "น้ำร้อน"] }, contains: [],
    options: [ { id: "profile", label: { th: "โทนรสชาติ" }, choices: [ { id: "choc", label: { th: "ช็อกโกแลต-ถั่ว" }, delta: 0 }, { id: "fruit", label: { th: "ผลไม้-เปรี้ยวนุ่ม" }, delta: 0 } ] } ] },

  /* ---------------- นอนคอฟฟี่ ---------------- */
  { id: "matcha-latte", category: "non-coffee", price: 75, labels: ["recommended"],
    name: { th: "มัทฉะลาเต้" },
    description: { th: "ชาเขียวมัทฉะเข้มข้นตีกับนมสด หอมชาเขียว หวานนิด ๆ" },
    ingredients: { th: ["ผงมัทฉะ", "นมสด", "น้ำเชื่อม"] }, contains: ["นม"], options: [ TEMP, SWEET ] },
  { id: "thai-tea", category: "non-coffee", price: 60, labels: [],
    name: { th: "ชาไทยเย็น" },
    description: { th: "ชาไทยรสเข้ม หอมกลิ่นชาแท้ ราดด้วยนมข้นหวานและนมสด" },
    ingredients: { th: ["ชาไทย", "นมข้นหวาน", "นมสด", "น้ำแข็ง"] }, contains: ["นม"], options: [ ICED_ONLY, SWEET ] },
  { id: "dark-cocoa", category: "non-coffee", price: 65, labels: [],
    name: { th: "โกโก้เข้มข้น" },
    description: { th: "ช็อกโกแลตเข้มข้น ครีมนุ่ม ปิดท้ายด้วยวิปครีมและผงโกโก้" },
    ingredients: { th: ["ช็อกโกแลตเข้ม", "นมสด", "วิปครีม"] }, contains: ["นม"], options: [ TEMP, SWEET ] },
  { id: "peach-soda", category: "non-coffee", price: 65, labels: [],
    name: { th: "ชาพีชโซดา" },
    description: { th: "ชาดำหอมกลิ่นพีช ซ่าเบา ๆ ดื่มแล้วสดชื่น" },
    ingredients: { th: ["ชาดำ", "ไซรัปพีช", "โซดา", "ใบสะระแหน่"] }, contains: [], options: [ ICED_ONLY, SWEET ] },

  /* ---------------- ซิกเนเจอร์ ---------------- */
  { id: "moonbean-latte", category: "signature", price: 85, labels: ["signature", "recommended"],
    name: { th: "มูนบีน ลาเต้" },
    description: { th: "เมนูประจำร้าน ลาเต้เย็นไล่ชั้น ท็อปด้วยครีมคาราเมลนุ่ม ๆ เหมือนเมฆเหนือแก้ว" },
    ingredients: { th: ["เอสเพรสโซ", "นมสด", "ซอสคาราเมล", "ครีมนุ่ม"] }, contains: ["นม"], options: [ ICED_ONLY, SWEET ] },
  { id: "orange-espresso", category: "signature", price: 80, labels: ["signature"],
    name: { th: "ส้มเอสเพรสโซ" },
    description: { th: "น้ำส้มสดเย็นชื่นใจ ราดช็อตเอสเพรสโซด้านบน เปรี้ยวหวานและหอมกาแฟ" },
    ingredients: { th: ["น้ำส้ม", "เอสเพรสโซ", "น้ำแข็ง"] }, contains: [], options: [ ICED_ONLY ] },
  { id: "salted-caramel-latte", category: "signature", price: 85, labels: ["signature"],
    name: { th: "ลาเต้เกลือคาราเมล" },
    description: { th: "ลาเต้หวานมันแบบคาราเมล ตัดด้วยโฟมเกลือบาง ๆ รสกลมกล่อม" },
    ingredients: { th: ["เอสเพรสโซ", "นมสด", "ซอสคาราเมล", "เกลือทะเล"] }, contains: ["นม"], options: [ TEMP_HOT_ICED, SWEET ] },
  { id: "coconut-cold-brew", category: "signature", price: 90, labels: ["signature"],
    name: { th: "โคลด์บรูว์น้ำมะพร้าว" },
    description: { th: "กาแฟสกัดเย็นผสมน้ำมะพร้าวหอม ๆ ดื่มแล้วเบาและสดชื่น" },
    ingredients: { th: ["โคลด์บรูว์", "น้ำมะพร้าว", "น้ำแข็ง"] }, contains: [], options: [ ICED_ONLY ] },

  /* ---------------- เบเกอรี ---------------- */
  { id: "butter-croissant", category: "bakery", price: 55, labels: ["recommended"],
    name: { th: "ครัวซองต์เนย" },
    description: { th: "ชั้นแป้งกรอบนอก นุ่มใน หอมเนย อบใหม่เป็นรอบ ๆ" },
    ingredients: { th: ["แป้งสาลี", "เนย", "ยีสต์", "ไข่"] }, contains: ["แป้งสาลี", "นม", "ไข่"], options: [ WARM ] },
  { id: "almond-croissant", category: "bakery", price: 75, labels: [],
    name: { th: "ครัวซองต์อัลมอนด์" },
    description: { th: "ไส้ครีมอัลมอนด์หอมมัน โรยอัลมอนด์สไลซ์และน้ำตาลไอซิ่ง" },
    ingredients: { th: ["ครัวซองต์", "ครีมอัลมอนด์", "อัลมอนด์สไลซ์", "น้ำตาลไอซิ่ง"] }, contains: ["แป้งสาลี", "นม", "ไข่", "ถั่วเปลือกแข็ง"], options: [ WARM ] },
  { id: "cream-scone", category: "bakery", price: 65, labels: [],
    name: { th: "สโคนเนยสด" },
    description: { th: "สโคนแน่นนุ่ม เสิร์ฟกับแยมสตรอว์เบอร์รีและครีมสด" },
    ingredients: { th: ["แป้งสาลี", "เนย", "นมสด", "แยมสตรอว์เบอร์รี", "ครีมสด"] }, contains: ["แป้งสาลี", "นม", "ไข่"], options: [ WARM ] },
  { id: "blueberry-muffin", category: "bakery", price: 60, labels: [],
    name: { th: "มัฟฟินบลูเบอร์รี" },
    description: { th: "มัฟฟินเนื้อนุ่ม ผิวกรอบหวานนิด ๆ แน่นด้วยบลูเบอร์รี" },
    ingredients: { th: ["แป้งสาลี", "บลูเบอร์รี", "เนย", "ไข่"] }, contains: ["แป้งสาลี", "นม", "ไข่"], options: [ WARM ] },

  /* ---------------- ของหวาน ---------------- */
  { id: "ny-cheesecake", category: "dessert", price: 95, labels: ["recommended"],
    name: { th: "ชีสเค้กนิวยอร์ก" },
    description: { th: "ชีสเค้กอบเนื้อแน่นนุ่ม ฐานคุกกี้กรอบ ราดซอสเบอร์รีเปรี้ยวหวาน" },
    ingredients: { th: ["ครีมชีส", "ฐานคุกกี้", "ซอสเบอร์รี"] }, contains: ["แป้งสาลี", "นม", "ไข่"], options: [] },
  { id: "chocolate-brownie", category: "dessert", price: 70, labels: [],
    name: { th: "บราวนี่ช็อกโกแลต" },
    description: { th: "บราวนี่เข้มข้น ผิวแตกกรอบ เนื้อในหนึบ โรยวอลนัท" },
    ingredients: { th: ["ช็อกโกแลตเข้ม", "เนย", "ไข่", "วอลนัท"] }, contains: ["แป้งสาลี", "นม", "ไข่", "ถั่วเปลือกแข็ง"], options: [ WARM ] },
  { id: "tiramisu", category: "dessert", price: 90, labels: [],
    name: { th: "ทีรามิสุ" },
    description: { th: "เลดี้ฟิงเกอร์ชุบกาแฟ สลับครีมมาสคาร์โปเนนุ่ม ๆ โรยผงโกโก้" },
    ingredients: { th: ["เลดี้ฟิงเกอร์", "มาสคาร์โปเน", "กาแฟ", "ผงโกโก้"] }, contains: ["แป้งสาลี", "นม", "ไข่"], options: [] },
  { id: "honey-toast", category: "dessert", price: 110, labels: ["new"],
    name: { th: "ฮันนี่โทสต์ไอศกรีม" },
    description: { th: "ขนมปังหนาอบกรอบ ราดเนย นมข้นและน้ำผึ้ง เสิร์ฟกับไอศกรีมวานิลลา" },
    ingredients: { th: ["ขนมปังหนา", "เนย", "นมข้นหวาน", "น้ำผึ้ง", "ไอศกรีมวานิลลา"] }, contains: ["แป้งสาลี", "นม", "ไข่"], options: [] },

  /* ---------------- อาหาร ---------------- */
  { id: "avocado-toast", category: "food", price: 120, labels: ["recommended"],
    name: { th: "อะโวคาโดโทสต์ไข่ออนเซ็น" },
    description: { th: "ขนมปังซาวร์โดว์กรอบ ทาอะโวคาโดบด วางไข่ออนเซ็นและมะเขือเทศเชอร์รี" },
    ingredients: { th: ["ขนมปังซาวร์โดว์", "อะโวคาโด", "ไข่ออนเซ็น", "มะเขือเทศเชอร์รี", "พริกป่น"] }, contains: ["แป้งสาลี", "ไข่"], options: [] },
  { id: "chicken-sandwich", category: "food", price: 110, labels: [],
    name: { th: "แซนด์วิชไก่ย่างชีส" },
    description: { th: "ไก่ย่างนุ่ม ชีสเยิ้ม ผักสด ในขนมปังปิ้งกรอบ ๆ" },
    ingredients: { th: ["ขนมปัง", "อกไก่ย่าง", "ชีส", "ผักกาด", "มะเขือเทศ"] }, contains: ["แป้งสาลี", "นม"], options: [] },
  { id: "carbonara", category: "food", price: 130, labels: [],
    name: { th: "พาสต้าคาร์โบนาร่า" },
    description: { th: "เส้นสปาเกตตีซอสครีมไข่ ใส่เบคอนกรอบ โรยพริกไทยดำ" },
    ingredients: { th: ["สปาเกตตี", "เบคอน", "ไข่แดง", "ชีสพาร์เมซาน", "พริกไทยดำ"] }, contains: ["แป้งสาลี", "นม", "ไข่"], options: [] }
];
