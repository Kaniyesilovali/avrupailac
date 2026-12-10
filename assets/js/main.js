/* Avrupa İlaç – menü, WhatsApp sipariş bağlantıları, filtre */
(function () {
  var WA = window.WA_NUMBER;
  function waLink(text) { return "https://wa.me/" + WA + "?text=" + encodeURIComponent(text); }

  // Mobil menü
  var toggle = document.querySelector("[data-menu-toggle]");
  var menu = document.getElementById("mobil-menu");
  if (toggle && menu) {
    toggle.addEventListener("click", function () {
      var open = menu.classList.toggle("hidden") === false;
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Menüyü kapat" : "Menüyü aç");
    });
  }

  // Genel WhatsApp linkleri (data-msg ile; sayfa adresini ekler)
  document.querySelectorAll("[data-wa]").forEach(function (a) {
    var msg = a.getAttribute("data-msg") || "Merhaba";
    a.href = waLink(msg + "\n\nSayfa: " + location.href.split("#")[0]);
  });

  // Ürün sayfası: adet seçimi + sipariş mesajı
  document.querySelectorAll("[data-order]").forEach(function (box) {
    var product = box.getAttribute("data-product");
    var input = box.querySelector("[data-qty-input]");
    var link = box.querySelector("[data-wa-order]");
    function update() {
      var q = Math.min(20, Math.max(1, parseInt(input.value, 10) || 1));
      input.value = q;
      link.href = waLink("Merhaba, sipariş vermek istiyorum.\n\nÜrün: " + product + "\nAdet: " + q + "\n\nSayfa: " + location.href.split("#")[0]);
    }
    box.querySelectorAll("[data-qty]").forEach(function (b) {
      b.addEventListener("click", function () { input.value = (parseInt(input.value, 10) || 1) + parseInt(b.getAttribute("data-qty"), 10); update(); });
    });
    input.addEventListener("input", update);
    update();
  });

  // Ürün kategori filtresi
  var grid = document.querySelector("[data-product-grid]");
  if (grid) {
    document.querySelectorAll("[data-filter]").forEach(function (chip) {
      chip.addEventListener("click", function () {
        var f = chip.getAttribute("data-filter");
        document.querySelectorAll("[data-filter]").forEach(function (c) { c.classList.toggle("is-active", c === chip); });
        grid.querySelectorAll("[data-cat]").forEach(function (item) {
          item.hidden = !(f === "all" || item.getAttribute("data-cat") === f);
        });
      });
    });
  }

  // Yıl
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
