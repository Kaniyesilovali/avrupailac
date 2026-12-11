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
    var input = box.querySelector("[data-qty-input]");
    var link = box.querySelector("[data-wa-order]");
    var sel = box.querySelector("[data-variant]");
    function update() {
      var q = Math.min(20, Math.max(1, parseInt(input.value, 10) || 1));
      input.value = q;
      var product = sel ? sel.value : box.getAttribute("data-product");
      link.href = waLink("Merhaba, sipariş vermek istiyorum.\n\nÜrün: " + product + "\nAdet: " + q + "\n\nSayfa: " + location.href.split("#")[0]);
    }
    if (sel) sel.addEventListener("change", update);
    box.querySelectorAll("[data-qty]").forEach(function (b) {
      b.addEventListener("click", function () { input.value = (parseInt(input.value, 10) || 1) + parseInt(b.getAttribute("data-qty"), 10); update(); });
    });
    input.addEventListener("input", update);
    update();
  });

  // Ürün filtresi: tür (kedi/köpek) + kategori
  var grid = document.querySelector("[data-product-grid]");
  if (grid) {
    var state = { tur: "all", cat: "all" };
    var countEl = document.querySelector("[data-result-count]");
    var emptyEl = document.querySelector("[data-empty]");
    function setActive(attr, val) {
      document.querySelectorAll("[" + attr + "]").forEach(function (c) {
        var on = c.getAttribute(attr) === val;
        c.classList.toggle("is-active", on);
        c.setAttribute("aria-pressed", String(on));
      });
    }
    function turOk(item) {
      return state.tur === "all" || (" " + item.getAttribute("data-species") + " ").indexOf(" " + state.tur + " ") > -1;
    }
    // Seçili türde ürünü olmayan kategori butonlarını gizle
    function syncCats() {
      var has = {};
      grid.querySelectorAll("[data-cat]").forEach(function (item) { if (turOk(item)) has[item.getAttribute("data-cat")] = true; });
      document.querySelectorAll("[data-filter]").forEach(function (c) {
        var f = c.getAttribute("data-filter");
        c.hidden = f !== "all" && !has[f];
      });
      if (state.cat !== "all" && !has[state.cat]) { state.cat = "all"; setActive("data-filter", "all"); }
    }
    function apply() {
      var n = 0;
      syncCats();
      grid.querySelectorAll("[data-cat]").forEach(function (item) {
        var okTur = turOk(item);
        var okCat = state.cat === "all" || item.getAttribute("data-cat") === state.cat;
        item.hidden = !(okTur && okCat);
        if (!item.hidden) n++;
      });
      if (countEl) countEl.textContent = n + " ürün gösteriliyor";
      if (emptyEl) emptyEl.classList.toggle("hidden", n > 0);
    }
    document.querySelectorAll("[data-tur]").forEach(function (chip) {
      chip.addEventListener("click", function () {
        state.tur = chip.getAttribute("data-tur");
        setActive("data-tur", state.tur);
        var url = state.tur === "all" ? location.pathname : "#" + state.tur;
        if (location.hash.replace("#", "") !== (state.tur === "all" ? "" : state.tur)) history.pushState(null, "", url);
        apply();
      });
    });
    document.querySelectorAll("[data-filter]").forEach(function (chip) {
      chip.addEventListener("click", function () {
        state.cat = chip.getAttribute("data-filter");
        setActive("data-filter", state.cat);
        apply();
      });
    });
    // Adres çubuğundaki #kedi / #kopek ile senkron (açılış, elle değiştirme, geri/ileri)
    function fromHash() {
      var h = location.hash.replace("#", "");
      state.tur = (h === "kedi" || h === "kopek") ? h : "all";
      setActive("data-tur", state.tur);
      apply();
    }
    window.addEventListener("hashchange", fromHash);
    if (location.hash) fromHash();
  }

  // Yıl
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Çerez izni (Consent Mode v2: varsayılan reddedildi, tercih localStorage'da)
  var banner = document.querySelector("[data-consent]");
  var choice = null;
  try { choice = localStorage.getItem("ai_consent"); } catch (e) {}
  if (banner && !choice) banner.hidden = false;
  document.querySelectorAll("[data-consent-choice]").forEach(function (b) {
    b.addEventListener("click", function () {
      var v = b.getAttribute("data-consent-choice");
      try { localStorage.setItem("ai_consent", v); } catch (e) {}
      if (window.gtag) gtag("consent", "update", { analytics_storage: v });
      if (banner) banner.hidden = true;
    });
  });

  // Dönüşüm olayları: WhatsApp ve telefon tıklamaları (GTM'de "Özel Etkinlik" tetikleyicisiyle GA4'e gönderilir)
  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest("a") : null;
    if (!a || !window.dataLayer) return;
    var href = a.getAttribute("href") || "";
    if (href.indexOf("wa.me") > -1) {
      var box = a.closest("[data-order]");
      var sel = box && box.querySelector("[data-variant]");
      var qty = box && box.querySelector("[data-qty-input]");
      window.dataLayer.push({
        event: "whatsapp_click",
        click_location: a.classList.contains("wa-float") ? "yuzen_buton" : (a.hasAttribute("data-wa-order") ? "urun_siparis" : "sayfa_ici"),
        product_name: box ? (sel ? sel.value : box.getAttribute("data-product")) : undefined,
        quantity: qty ? parseInt(qty.value, 10) : undefined
      });
    } else if (href.indexOf("tel:") === 0) {
      window.dataLayer.push({ event: "phone_click" });
    }
  });
})();
