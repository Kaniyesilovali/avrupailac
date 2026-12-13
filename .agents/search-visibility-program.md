# Arama Görünürlüğü Programı — Avrupa İlaç

**Rota:** greenfield (site 2026-12-13'ten beri yayında)
**Başlangıç:** 2026-12-11
**Son güncelleme:** 2026-12-11 (9 yazı + ana sayfa)
**Mevcut faz:** 5 — Teknik SEO + yapılandırılmış veri (Cloudflare bot engeli bekliyor)
**Öncelik:** dengeli

## Kurulum

| Alan | Değer |
|---|---|
| Site | https://avrupailac.animare.vet (yayında, GitHub Actions FTP ile) |
| Site tipi | yerel e-ticaret kataloğu (fiyatsız, WhatsApp siparişi, klinikten teslim) |
| Çok dilli | hayır (tr) |
| Kapasite | Claude içerik + kod üretir, kullanıcı her fazda onaylar |
| Yapay zeka bot erişimi | **Yerel `robots.txt` açık, canlıda ENGELLİ.** Cloudflare: GPTBot, ClaudeBot, PerplexityBot → 403; managed robots.txt eğitim botlarını `Disallow` ediyor. OAI-SearchBot 200. Kullanıcı Cloudflare panelinden düzeltecek. Yeniden kontrol 2026-12-13: değişmedi (GPTBot/ClaudeBot/PerplexityBot 403, managed robots.txt hâlâ var) |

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
| 6 | AEO + GEO | ai-seo | ☐ | |
| 7 | Site dışı otorite | directory-submissions, public-relations, community-marketing, social | ☐ | |
| 8 | Ölçüm | analytics | ▶ | GTM-N29FR2BD 57 sayfada; Consent Mode v2 (varsayılan reddedildi) + çerez bandı; `whatsapp_click`, `phone_click` dataLayer olayları. GTM'de GA4 etiketleri kullanıcıda |
| 9 | Dönüşüm | cro, popups, signup, emails, ab-testing | ☐ | |
| 10 | Döngüler | marketing-loops | ☐ | |

Durum: ☐ bekliyor · ▶ sürüyor · ✅ tamam · ⏸ engelli · n/a kapsam dışı

## Mevcut Faz

**Faz 5 (2026-12-11):** Çıkış kriteri: kritik teknik hatalar kapalı + her şablonda geçerli JSON-LD + doğrulama çıktısı kayıtlı.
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

## Taşınanlar

**Dağıtım hedefleri** (Faz 1a → Faz 7)
- Petmania leishmania yazısı yorumları (TR) · Kibkom North Cyprus Forum · cyexpats.com · cyprus-faq.com klinik dizini · Yenidüzen / Kıbrıs Postası (PR) · leishmania Facebook grupları (elle bulunacak) · hayvan kurtarma dernekleri · Google İşletme Profili · cyprus-faq.com klinik dizinine Animare eklenmesi (şu an yok). Ayrıntı: `.agents/research/voc-arastirma.md`

**Yapay zeka temel ölçümü için sorgu seti** (Faz 0 → Faz 6)
1. Palladia var mı 2. Palladia Türkiye'de neden yok 3. Palladia nereden alınır 4. Milteforan nereden alınır 5. Milteforan Türkiye'de var mı 6. Leishmania ilacı nasıl temin edilir 7. Librela Türkiye'de var mı 8. Librela Kıbrıs 9. Librela yan etkileri 10. Cytopoint Türkiye'de ruhsatlı mı 11. Cytopoint KKTC 12. Solensia kedi nereden bulunur 13. Immiticide kalp kurdu ilacı nereden alınır 14. Vetoryl nereden alınır 15. Suprelorin Türkiye 16. Stelfonta nedir 17. Kıbrıs'ta veteriner ilaçları nereden alınır 18. Türkiye'de bulunmayan veteriner ilaçları 19. Köpek leishmania tedavisi Kıbrıs 20. Kedi osteoartrit iğnesi

**Backlink hedef sayfaları** (Faz 4b → Faz 7)
- (yok) — 4b klasik rakip sayfası yerine ilaç karşılaştırma sayfaları (Librela vs Solensia vb.) olarak önerildi

## GEO Temel Ölçümü (Faz 6 Adım 1)

Henüz ölçülmedi.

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
- 2026-12-11 — Ürün şeması Drug oldu: fiyat yayınlanmadığı için Product zengin sonucu zaten mümkün değildi; Drug, Search Console hatası üretmez ve etken madde/form bilgisini yapay zekaya taşır.
- 2026-12-11 — Apoquel ve Glucantime katalogda yok; karşılaştırma yazılarında bu açıkça yazıldı, rakip ilacın avantajları da belirtildi (4b dürüstlük kuralı).

## Açık İşler

- [x] GTM panelinde GA4 etiketi + `whatsapp_click`/`phone_click` olay etiketleri (2026-12-11)
- [ ] GTM kapsayıcısının yayınlandığını doğrula; GA4'te `whatsapp_click` anahtar etkinlik (olay gelince yıldızla) — Faz 8, kullanıcı
- [ ] Gizlilik / çerez aydınlatma metni (KVKK) — çerez bandı şu an bağlantısız; metin kullanıcıdan/hukukçudan — Faz 8
- [ ] Tarayıcıda izin bandı ve olay testi yapılamadı (otomatik izin reddi); yayın sonrası GTM Önizleme ile doğrulanacak — Faz 8

- [ ] **Cloudflare:** AI Crawl Control'de PerplexityBot/ClaudeBot/GPTBot'a izin ver; managed robots.txt'i kapat (avrupailac + animare.vet) — Faz 5, kullanıcı
- [x] Search Console: URL ön eki mülkü, HTML dosyasıyla doğrulandı (`google6cf53fcfb238a7dc.html` silinmemeli), sitemap gönderildi (2026-12-13)
- [ ] Search Console ↔ GA4 bağlantısı — Faz 8, kullanıcı
- [ ] Rich Results Test + PageSpeed çıktısını `.agents/faz5-teknik-denetim.md`'ye ekle — Faz 5
- [ ] 4 karşılaştırma yazısına ItemList şeması — Faz 6

- [ ] Türkiye'den gelenler için "Kıbrıs'a gelmeden ayırtın / depodan temin" akışı sitede anlatılmalı — Faz 4
- [x] Blog yazılarında hekim onayı (Person şeması + animare.vet profil bağlantısı) ve "Son güncelleme" tarihi — 2026-12-11
- [ ] animare.vet'teki "binlerce evcil hayvan" ifadesi 2026 kuruluşla çelişiyor — kullanıcı karar verecek
- [ ] Reçeteli ilaç kısıtının dizin/PR mecralarına etkisi — Faz 7
