# Arama Görünürlüğü Programı — Avrupa İlaç

**Rota:** greenfield (site 2026-12-13'ten beri yayında)
**Başlangıç:** 2026-12-11
**Son güncelleme:** 2026-12-29 (bot erişimi yeniden kontrol edildi)
**Mevcut faz:** 5 — Teknik SEO + yapılandırılmış veri (Cloudflare bot engeli bekliyor)
**Öncelik:** dengeli

## Kurulum

| Alan | Değer |
|---|---|
| Site | https://avrupailac.animare.vet (yayında, GitHub Actions FTP ile) |
| Site tipi | yerel e-ticaret kataloğu (fiyatsız, WhatsApp siparişi, klinikten teslim) |
| Çok dilli | hayır (tr) |
| Kapasite | Claude içerik + kod üretir, kullanıcı her fazda onaylar |
| Yapay zeka bot erişimi | **Yerel `robots.txt` açık, canlıda ENGELLİ.** Cloudflare: GPTBot, ClaudeBot, PerplexityBot → 403; managed robots.txt eğitim botlarını `Disallow` ediyor. OAI-SearchBot 200. Kullanıcı Cloudflare panelinden düzeltecek. Yeniden kontrol 2026-12-13: değişmedi. **Yeniden kontrol 2026-12-29: kısmi düzelme** — PerplexityBot 200 (açıldı), OAI-SearchBot 200, Googlebot 200; GPTBot ve ClaudeBot hâlâ 403. Cloudflare managed robots.txt hâlâ önde: GPTBot, ClaudeBot, Google-Extended, CCBot, Applebot-Extended için `Disallow: /` (bizim `Allow` satırlarımız altta kalıyor, çelişkili) |

## Faz Durumu

| # | Faz | Skill(ler) | Durum | Çıktılar |
|---|---|---|---|---|
| 0 | Bağlam | product-marketing | ✅ | `.agents/product-marketing.md` (v3) |
| 1a | Müşteri araştırması | customer-research | ✅ | `.agents/research/voc-arastirma.md` |
| 1b | Rakip profilleri | competitor-profiling | ✅ | `competitor-profiles/` (5 profil + `_summary.md`; SEO metrikleri ölçülmedi) |
| 2 | İçerik stratejisi | content-strategy | ✅ | `.agents/content-strategy.md` |
| 3 | Site mimarisi | site-architecture | ✅ | `.agents/site-architecture.md` (URL haritası onaylandı 2026-12-11) |
| 4a | Para sayfaları | copywriting | ✅ | 17 ürün, hub, menü, SSS, ana sayfa, 32 yazı; 32/32 hekim onaylı (2026-12-11) |
| 4b | Karşılaştırma sayfaları | competitors | ✅ | 4 ilaç karşılaştırması, hekim onaylı |
| 4c | Ölçekli sayfalar | programmatic-seo | ☐ / n/a | |
| 4d | Ücretsiz araç | free-tools | ☐ / n/a | |
| 5a | Teknik denetim | seo-audit | ⏸ | `.agents/faz5-teknik-denetim.md`; kod hataları kapandı, Cloudflare bot engeli açık (kullanıcı eylemi) |
| 5b | Yapılandırılmış veri | schema | ▶ | 57 blok schema.org'a karşı geçerli; Rich Results Test yayın sonrası |
| 6 | AEO + GEO | ai-seo | ▶ | Adım 1 temel ölçüm (Claude araması) 2026-12-29: 0/20; ChatGPT/Perplexity/Google AI Modu sütunları kullanıcıda |
| 7 | Site dışı otorite | directory-submissions, public-relations, community-marketing, social | ☐ | |
| 8 | Ölçüm | analytics | ▶ | GTM-N29FR2BD 57 sayfada; Consent Mode v2 (varsayılan reddedildi) + çerez bandı; `whatsapp_click`, `phone_click` dataLayer olayları. GTM'de GA4 etiketleri kullanıcıda |
| 9 | Dönüşüm | cro, popups, signup, emails, ab-testing | ☐ | |
| 10 | Döngüler | marketing-loops | ☐ | |

Durum: ☐ bekliyor · ▶ sürüyor · ✅ tamam · ⏸ engelli · n/a kapsam dışı

## Mevcut Faz

**Faz 5 (2026-12-11, durum 2026-12-29):** 2026-12-13 sonrası eklenenler: Cyclavance ürünü + "nedir" rehberi (c7d9b31, 7f3402f), Animare logo/favicon/OG görseli, alt menüde tüm ürünler. Cyclavance rehberi ve güncellenen 5 rehber 2026-12-16 hekim onaylı (kullanıcı iletti, build.py notu); REVIEWED kümesinde.
 Çıkış kriteri: kritik teknik hatalar kapalı + her şablonda geçerli JSON-LD + doğrulama çıktısı kayıtlı.
- ✅ Yerel: kırık bağlantı 0, H1/canonical/lang/OG tam, 9 meta açıklama kısaltıldı, liste sayfalarında H2 eklendi.
- ✅ Şema: Product→Drug/DietarySupplement (fiyatsız Product Google'da hata verirdi), PetStore→LocalBusiness+VeterinaryCare, hekim onayında `reviewedBy`. schema.org doğrulaması: 0 sözlük hatası.
- ⏸ **Engel:** Cloudflare yapay zeka bot engeli (PerplexityBot dahil 403) — kullanıcı panelden kapatacak. Rich Results Test ve PageSpeed yayın sonrası.

**Önceki faz notları (Faz 4):**

**Faz:** 4 — Sayfa üretimi
**Çıkış kriteri:** İlk 15–25 sayfa 4a kontrol listesini geçiyor (doğrudan yanıt, 40–60 kelimelik pasaj, sorgu kalıbında H2, tablo/liste, isimli yazar, görünür güncelleme tarihi, kaynaklı istatistik).
**Faz 4 kapandı (2026-12-11):** 32 yazının tamamı Dr. Gökay Yeşilovalı tarafından onaylandı (kullanıcı iletti). `REVIEWED` = tüm yazılar; her yazıda görünür "Tıbbi gözden geçirme" satırı + şemada `reviewedBy`. Kontrol listesi: https://claude.ai/artifact/3v3zTSgLYNNKretSN1VZFE
**Yapılan (2026-12-11, commit 54df0a1):** 24→17 ürün sayfası + varyant seçici; hub sayfası; menü (Ürünler · Türkiye'den Sipariş · Rehberler · SSS · Hakkımızda · İletişim); ürün ve ilaç rehberlerine "Türkiye'de var mı, nereden bulunur?" bölümü + SSS; SSS'ye "Türkiye'den Gelenler"; yazılarda "Son güncelleme"; leishmania slug'ı değişti. Kırık bağlantı yok.
**Tamamlanan yazılar (hepsi hekim onayı bekliyor):** leishmania (1.200 kelime, 8 kaynak); köpek osteoartrit, kedi osteoartrit, kaşıntı/atopik dermatit, kalp kurdu, buzdolabı (her birinde kaynaklı tablo, sorgu kalıbında H2'ler, "nereden bulunur" bölümü, kaynak listesi).
**Doğrulanamadığı için yazılmayan:** Kuzey Kıbrıs kalp kurdu verisi, köpeklerde atopik dermatit yaygınlık oranı.
- ✅ 17 "nedir" yazısına resmi kaynak eklendi (EMA EPAR, AB Veteriner İlaç Veri Tabanı, FDA/CFR, UK VMD, üretici); güncelleme tarihi 2026-12-11.

- ✅ 9 yeni yazı (2026-12-11, `_kaynak/blog_yeni_yazilar.py`): mast hücreli tümör, Cushing, parvo (hastalık rehberleri); leishmania ilaçları, Palladia mı Stelfonta mı, Suprelorin mi cerrahi mi, Cytopoint mi Apoquel mi (4b); Librela yan etkileri, Kıbrıs'ta leishmaniasis yaygınlığı (paylaşılabilir). Her birinde 45–60 kelimelik "Kısaca" yanıtı, sorgu kalıbında H2'ler, kaynaklı tablo ve 3–6 kaynak var. Sayılar NCBI/EMA/FDA/VMD kaynaklarından doğrulandı.
- ✅ Ana sayfa metni yeniden yazıldı: iki kitleye hitap eden H1, 46 kelimelik doğrudan yanıt kutusu, "Türkiye'den geliyorum / Kıbrıs'ta yaşıyorum" yolları, hastalık → ilaç → rehber tablosu, ayırtma odaklı SSS önizlemesi.
- Doğrulanamadığı için yazılmayan: Mazeris çalışmasının örneklem büyüklüğü ve yılları; parvo yazısında genel hayatta kalma oranları (yalnızca Venn 2017 kullanıldı).

**Sonraki adım:** Hekim gözden geçirmesi → `REVIEWED` kümesine ekleme (Faz 4'ü kapatır). Ardından Faz 5 (teknik denetim + şema).

**Faz 6 Adım 2–3 denetimi (2026-12-29):** 33 yazı: "Kısaca" 40–60 kelime ✅ (33/33), sorgu kalıbında H2 çoğunlukta ✅, tarih + hekim satırı ✅. Zayıf: 17 "nedir" rehberinde tablo 0 ve kaynak 1–2 (Princeton: kaynak +%40, istatistik +%37). 17 ürün sayfası: Kısaca kutusu yok, görünür tarih yok, kaynak yok, H2'lerin 2/9'u soru kalıbında — Search Console tıklamaları ürün sorgularından ("palladia 10 mg", "milteforan 90 ml fiyat", "immiticide fiyat"). "fiyat" sorgularına sayfalarda doğrudan yanıt yok. Ayrıntı: scratchpad denetim çıktısı (kalıcı değil); öneri sırası: (1) ürün sayfaları şablonu — ✅ 2026-12-29 yerelde: "Kısaca" kutusu 41–59 kelime (17/17), görünür "Son güncelleme" + WebPage `dateModified`, rehberden resmi kaynaklar (1–3) + `citation`, H2'ler soru kalıbında; 59 blok geçerli, (2) "fiyat" SSS — zaten vardı (product_faqs), (3) "temel bilgiler" tablosu — kullanıcı kararı 2026-12-29: yalnızca ürün sayfalarına (rehberler hekim onaylı, dokunulmadı). ✅ yerelde: 17 ürün; etken madde, form, ambalaj, hedef tür, üretici, kategori, resmi kaynak, temin, fiyat; saklama yalnızca doğrulanmış 5 üründe (STORAGE, kaynak: buzdolabı yazısı). Yayında (41e87de). (4) Hub ve Ürünler ItemList — 2026-12-29 kontrol: 18/18 tam, konumlar sıralı; iyileştirme: ortak `product_item_list` (görünür sırayla aynı, `@id`, `numberOfItems`, her öğede Substance + etken madde + kısa açıklama). 59 blok geçerli, yerelde.

## Taşınanlar

**Dağıtım hedefleri** (Faz 1a → Faz 7)
- Petmania leishmania yazısı yorumları (TR) · Kibkom North Cyprus Forum · cyexpats.com · cyprus-faq.com klinik dizini · Yenidüzen / Kıbrıs Postası (PR) · leishmania Facebook grupları (elle bulunacak) · hayvan kurtarma dernekleri · Google İşletme Profili · cyprus-faq.com klinik dizinine Animare eklenmesi (şu an yok). Ayrıntı: `.agents/research/voc-arastirma.md`

**Yapay zeka temel ölçümü için sorgu seti** (Faz 0 → Faz 6)
1. Palladia var mı 2. Palladia Türkiye'de neden yok 3. Palladia nereden alınır 4. Milteforan nereden alınır 5. Milteforan Türkiye'de var mı 6. Leishmania ilacı nasıl temin edilir 7. Librela Türkiye'de var mı 8. Librela Kıbrıs 9. Librela yan etkileri 10. Cytopoint Türkiye'de ruhsatlı mı 11. Cytopoint KKTC 12. Solensia kedi nereden bulunur 13. Immiticide kalp kurdu ilacı nereden alınır 14. Vetoryl nereden alınır 15. Suprelorin Türkiye 16. Stelfonta nedir 17. Kıbrıs'ta veteriner ilaçları nereden alınır 18. Türkiye'de bulunmayan veteriner ilaçları 19. Köpek leishmania tedavisi Kıbrıs 20. Kedi osteoartrit iğnesi

**Backlink hedef sayfaları** (Faz 4b → Faz 7)
- (yok) — 4b klasik rakip sayfası yerine ilaç karşılaştırma sayfaları (Librela vs Solensia vb.) olarak önerildi

## GEO Temel Ölçümü (Faz 6 Adım 1)

**2026-12-29 — Claude web araması (ABD dizini), 20 sorgu.** Site 16 gündür yayında.

| # | Sorgu | Avrupa İlaç alıntılandı mı | Kim alıntılandı / ne döndü |
|---|---|:-:|---|
| 1 | Palladia var mı | ❌ | Alakasız (Palladium, oyunlar) — motor ilacı tanımıyor |
| 2 | Palladia Türkiye'de neden yok | ❌ | Alakasız |
| 3 | Palladia nereden alınır | ❌ | Alakasız; TİTCK "Pallada" göz damlası |
| 4 | Milteforan nereden alınır | ❌ | AB veteriner ilaç DB, vivapets (PT), apotea (SE) |
| 5 | Milteforan Türkiye'de var mı | ❌ | AB veteriner ilaç DB (Kıbrıs'ta ruhsatlı) |
| 6 | Leishmania ilacı nasıl temin edilir | ❌ | CDC, WHO, MSD (insan leishmaniasis) |
| 7 | Librela Türkiye'de var mı | ❌ | AB DB, drugs.com, Zoetis |
| 8 | Librela Kıbrıs | ❌ | AB DB (Kıbrıs'ta ruhsatlı), UK eczaneleri |
| 9 | Librela yan etkileri | ❌ | FDA, UK VMD, PMC, Zoetis, GoodRx, Wikipedia |
| 10 | Cytopoint Türkiye'de ruhsatlı mı | ❌ | AB DB, EMA, dvm360 |
| 11 | Cytopoint KKTC | ❌ | EMA EPAR, Wikipedia, UK VMD |
| 12 | Solensia kedi nereden bulunur | ❌ | AB DB, UK eczaneleri, Covetrus |
| 13 | Immiticide nereden alınır | ❌ | grovet, Boehringer, ABD/IT eczaneleri |
| 14 | Vetoryl nereden alınır | ❌ | ABD eczaneleri (1800petmeds, Petco), PT eczanesi |
| 15 | Suprelorin Türkiye | ❌ | AB DB, ACC-D, Wikipedia |
| 16 | Stelfonta nedir | ❌ | Alakasız (yazı tipleri) — motor ilacı tanımıyor |
| 17 | Kıbrıs'ta veteriner ilaçları nereden alınır | ❌ | EMA, businessincyprus.gov.cy, Cyprus Today (2018) |
| 18 | Türkiye'de bulunmayan veteriner ilaçları | ❌ | Tarım ve Orman Bakanlığı, FAOLEX, DergiPark |
| 19 | Köpek leishmania tedavisi Kıbrıs | ❌ | Türkiye Parazitoloji Derg., vetrehberi.com, Ankara Üni. tezi |
| 20 | Kedi osteoartrit iğnesi | ❌ | ACVS, FDA, VCA, PetMD, OMÜ, Milliyet |

**Sonuç: 0/20.** Site Claude'un kullandığı arama dizininde yok. **Google'da ise dizinde:** Search Console 2026-12-29 — site haritası 58 URL başarılı, 56 sayfa dizinde, 3 dizin dışı (404 ×1, standart etiketli alternatif ×1, taranıp eklenmemiş ×1). 3 ayda 50 tıklama / 1,65 B gösterim; ilk sorgular: milteforan (5/85), solensia türkiye (4/8), immiticide fiyat (2/4), palladia (1/58), milteforan 90 ml fiyat, palladia 10 mg. Gösterimler ~18 Ara'da günde ~270 zirve, 22 Ara sonrası günde ~10–25.

**Gözlemler:**
- Baskın kaynak: AB Veteriner İlaç Veri Tabanı (medicines.health.europa.eu) — 11/20 sorguda. Bizim yazılar zaten buna atıf veriyor; doğru kaynak seçimi.
- Türkçe "nereden alınır / Türkiye'de var mı" sorgularında Türkçe kaynak neredeyse yok; motorlar "veterinerinize danışın" diye bitiriyor. Boşluk açık, rakip yok.
- Palladia ve Stelfonta'yı motor tanımıyor (tamamen alakasız sonuç) → en kolay kazanılacak sorgular.
- Tek Türkçe rakip izi: vetrehberi.com (leishmania), Milliyet (eklem). Rakip profillerindeki siteler hiç çıkmadı.
- Kısıt: araç ABD dizini kullanıyor; Türkiye'den yapılan aramada sonuçlar farklı olabilir.

**Kullanıcının doldurması gereken (ChatGPT · Perplexity · Google AI Modu):** aynı 20 sorgu, sıfır oturum/gizli pencere. Her hücreye: ✅ alıntılandı / ⚪ adı geçti / ❌ yok + alıntılanan ilk kaynak. Tablo: `.agents/research/geo-temel-olcum-2026-12.md`

**Tekrar ölçüm:** 2027-01-29 (aylık).

## Kararlar

- 2026-12-11 — Greenfield rota — site henüz yayında değil; URL değişikliği hâlâ maliyetsiz.
- 2026-12-11 — Faz 0 kapandı — hedef kitle iki coğrafyaya genişledi: Türkiye'de yaşayıp Kıbrıs'a gelerek alanlar (gerçek WhatsApp örneği) + KKTC'liler. Sayfalar sadece "KKTC" değil "Türkiye'de bulunamayan" aramalarını da hedefleyecek.
- 2026-12-11 — Sitede taşıma/gümrük konusunda hiçbir yönlendirme yapılmayacak; yalnızca "klinikten teslim". Satın alma sonrası sorumluluk müşteride (kullanıcı kararı).
- 2026-12-11 — Faz 2: 4 sütun (ilaca erişim, hastalık rehberleri, ilaç rehberleri, paylaşılabilir). 4b ilaç karşılaştırmalarına dönüştü. Ruhsat iddiası yalnızca doğrulanmış ilaçlarda.
- 2026-12-11 — Tüm ilaçlar için "Türkiye'de bulmakta zorlanılan" ifadesi kullanılacak; kullanıcı ruhsat listesini gönderince ürün bazında güncellenecek.
- 2026-12-11 — URL haritası onaylandı: 24→17 ürün sayfası, yeni hub, leishmania slug değişikliği, menü sadeleşmesi.
- 2026-12-11 — Hekim adı yalnızca gerçekten gözden geçirilen yazılarda "Tıbbi gözden geçirme" olarak gösterilecek (REVIEWED kümesi); yapay zeka ile yazılmış içerik hekim imzasıyla yayınlanmayacak.
- 2026-12-11 — Analitik, siteyi yayına almadan önce kurulacak — ilk günden veri olsun diye.
- 2026-12-11 — Ana sayfa başlığı "Kıbrıs'ta Veteriner İlaçları" olarak kaldı; "Türkiye'de bulunmayan veteriner ilaçları" sorgusu hub sayfasında. İki sayfa aynı sorguda yarışmasın diye.
- 2026-12-11 — Faz 4 hekim onayı kapanmadan Faz 5'e geçildi (kullanıcı kararı). Risk düşük: teknik denetim içerikten bağımsız.
- 2026-12-11 — Hekim onayı 32 yazının tamamı için kullanıcı aracılığıyla geldi; onay belgede işaretlenmedi, kullanıcı beyanı esas alındı. REVIEWED açık liste (32 slug); yeni yazı onaylanana kadar listeye eklenmez.
- 2026-12-11 — Analitik GA4 yerine GTM kapsayıcısıyla kuruldu (kullanıcı GTM kimliği verdi). Consent Mode v2 varsayılan reddedildi + çerez bandı: Türkiye'den gelen ziyaretçiler için KVKK güvenli varsayılan.
- 2026-12-29 — **Drug → Substance (önceki kararı düzeltir).** Zengin Sonuçlar Testi Drug düğümlerini "Ürün snippet'i" olarak doğrulayıp kritik hata verdi ("offers, review veya aggregateRating belirtilmelidir"): schema.org'da Drug ve DietarySupplement Product alt tipi. Fiyat/yorum yayınlanmadığı için Product dışı Substance seçildi; activeIngredient korundu, form/ambalaj/tür/üretici/kategori `disambiguatingDescription`'a taşındı. Yerel doğrulama: 59 blok, Product alt tipi düğüm 0, sözlük hatası 0.
- 2026-12-11 — (geçersiz, yukarıya bkz.) Ürün şeması Drug oldu: fiyat yayınlanmadığı için Product zengin sonucu zaten mümkün değildi; Drug, Search Console hatası üretmez ve etken madde/form bilgisini yapay zekaya taşır.
- 2026-12-29 — ChatGPT/Perplexity/Google AI Modu elle ölçüm tablosu atlandı (kullanıcı kararı); temel ölçüm yalnızca Claude sütunu + Search Console sorguları. Risk: bu platformlarda sonradan etki kanıtlanamaz.
- 2026-12-29 — Cloudflare adımı da ertelendi (GPTBot, managed robots.txt, e-posta gizleme değişmedi; kullanıcı kararı). GPTBot ve ClaudeBot 403 sürüyor; Faz 6 gate'i (bot erişimi) açık kalarak devam ediliyor.
- 2026-12-29 — Bing Webmaster Tools ve ClaudeBot erişimi ertelendi (kullanıcı kararı). Cloudflare adımında yalnızca GPTBot açılacak + managed robots.txt kapatılacak. Risk: Claude ve (Bingbot 406 sürdükçe) Bing/ChatGPT arama/Copilot siteyi tarayamayabilir; Perplexity, OAI-SearchBot ve Google açık.
- 2026-12-11 — Apoquel ve Glucantime katalogda yok; karşılaştırma yazılarında bu açıkça yazıldı, rakip ilacın avantajları da belirtildi (4b dürüstlük kuralı).

## Açık İşler

- [x] GTM panelinde GA4 etiketi + `whatsapp_click`/`phone_click` olay etiketleri (2026-12-11)
- [ ] GTM kapsayıcısının yayınlandığını doğrula; GA4'te `whatsapp_click` anahtar etkinlik (olay gelince yıldızla) — Faz 8, kullanıcı
- [ ] Gizlilik / çerez aydınlatma metni (KVKK) — çerez bandı şu an bağlantısız; metin kullanıcıdan/hukukçudan — Faz 8
- [ ] Tarayıcıda izin bandı ve olay testi yapılamadı (otomatik izin reddi); yayın sonrası GTM Önizleme ile doğrulanacak — Faz 8

- [ ] **Cloudflare:** AI Crawl Control'de PerplexityBot/ClaudeBot/GPTBot'a izin ver; managed robots.txt'i kapat (avrupailac + animare.vet) — Faz 5, kullanıcı
- [x] Search Console: URL ön eki mülkü, HTML dosyasıyla doğrulandı (`google6cf53fcfb238a7dc.html` silinmemeli), sitemap gönderildi (2026-12-13)
- [ ] Search Console ↔ GA4 bağlantısı — Faz 8, kullanıcı
- [x] PageSpeed (Lighthouse yerel) — 2026-12-29, tüm şablonlar mobil ≥94, CWV geçiyor
- [ ] Rich Results Test (ana sayfa, ürün, yazı, SSS) — Faz 5, kullanıcı
- [ ] Search Console → Sayfalar: kaç sayfa dizinde? Dizine eklenmeyenler için URL denetimi + dizine ekleme isteği (ana sayfa, hub, 5 öncelikli yazı) — Faz 5, kullanıcı
- [ ] Bing Webmaster Tools: meta etiket yayında (2e4dfc7/6e46263) ama doğrulama başarısız. **Sebep: `bingbot` ve `BingPreview` user-agent'ı ile istek 406 Not Acceptable** (2026-12-29; tarayıcı/Googlebot/msnbot 200). 406 sayfası Cloudflare'in değil, büyük olasılıkla barındırma sunucusunun güvenlik modülünün (ModSecurity/Imunify360). Bingbot engelliyse Bing dizini → ChatGPT arama + Copilot siteyi göremez. Yapılacak: Cloudflare Security → Events'te bingbot'a bak; orada yoksa barındırma desteğine yaz. Geçici doğrulama: Bing DNS CNAME yöntemi (Cloudflare DNS) — Faz 5, kullanıcı
- [ ] Search Console içe aktarma Bing'de boş döndü — büyük olasılıkla farklı Google hesabı
- [x] Küçük erişilebilirlik: `.chip-n` aktif rozet beyaz zemin/mavi yazı; logo bağlantısında aria-label kaldırıldı, alt="Animare Avrupa İlaç"; logo WebP (`<picture>`, 24→15 KB) — 2026-12-29, yerel Lighthouse erişilebilirlik 100, yayında (6fdc8af)
- [x] 4 karşılaştırma yazısına ItemList şeması (`compared` alanı → `#karsilastirma`; katalogdaki ilaç ürün sayfasına bağlı, Apoquel/Glucantime/cerrahi yalnızca adla) — 2026-12-29, yayında (6fdc8af)

- [ ] Türkiye'den gelenler için "Kıbrıs'a gelmeden ayırtın / depodan temin" akışı sitede anlatılmalı — Faz 4
- [x] Blog yazılarında hekim onayı (Person şeması + animare.vet profil bağlantısı) ve "Son güncelleme" tarihi — 2026-12-11
- [ ] animare.vet'teki "binlerce evcil hayvan" ifadesi 2026 kuruluşla çelişiyor — kullanıcı karar verecek
- [ ] Reçeteli ilaç kısıtının dizin/PR mecralarına etkisi — Faz 7
