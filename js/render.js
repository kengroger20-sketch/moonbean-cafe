// สร้างเมนู แกลเลอรี และข้อมูลร้านจากไฟล์ใน data/
(function () {
  const GALLERY = ["beans", "pour", "window"];

  // ฟังก์ชันช่วยสร้าง element พร้อม class และข้อความ
  function create(tag, className, text) {
    const element = document.createElement(tag);
    if (className) element.className = className;
    if (text) element.textContent = text;
    return element;
  }

  function renderMenu(lang, text) {
    const cards = window.MENU.map((group) => {
      const card = create("div", "menu-card");
      card.append(create("h3", "", text[group.category]));
      const list = create("ul");
      group.items.forEach((item) => {
        const row = create("li");
        row.append(create("span", "", item.name[lang]), create("span", "price", "฿" + item.price));
        list.append(row);
      });
      card.append(list);
      return card;
    });
    document.getElementById("menu-list").replaceChildren(...cards);
  }

  function renderGallery(text) {
    const figures = GALLERY.map((id) => {
      const figure = create("figure");
      const image = create("img");
      image.src = `assets/images/gallery-${id}.svg`;
      image.alt = "";
      image.width = 400;
      image.height = 300;
      figure.append(image, create("figcaption", "", text["gallery." + id]));
      return figure;
    });
    document.getElementById("gallery-list").replaceChildren(...figures);
  }

  function renderShop() {
    document.querySelectorAll("[data-shop]").forEach((element) => {
      const key = element.dataset.shop;
      element.textContent = window.SHOP[key];
      if (key === "email") element.href = "mailto:" + window.SHOP.email;
    });
  }

  // QR Code ชี้มาที่เว็บนี้ พร้อมภาษาที่กำลังเลือก
  function renderQr(lang, text) {
    const box = document.getElementById("qr-code");
    const online = location.protocol.startsWith("http");
    const base = window.SHOP.siteUrl || (online ? location.origin + location.pathname : "");
    if (!base) {
      box.replaceChildren(create("p", "", text["qr.pending"]));
      return;
    }
    const url = new URL(base);
    url.searchParams.set("lang", lang);

    const qr = qrcode(0, "M");       // 0 = เลือกขนาดอัตโนมัติ
    qr.addData(url.href);
    qr.make();

    const image = create("img");
    image.src = qr.createDataURL(10, 40);   // ขนาดจุด, ขอบขาว
    image.alt = url.href;
    const save = create("a", "", text["qr.save"]);
    save.href = image.src;
    save.download = `moonbean-qr-${lang}.gif`;
    box.replaceChildren(create("p", "", text["qr.scan"]), image, save);
  }

  document.addEventListener("langchange", (event) => {
    const { lang, text } = event.detail;
    renderMenu(lang, text);
    renderGallery(text);
    renderShop();
    renderQr(lang, text);
  });
})();
