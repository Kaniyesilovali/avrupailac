# İçerik Stratejisi — Avrupa İlaç

**Tarih:** 2026-12-11 · **Faz:** 2
**Girdiler:** `.agents/product-marketing.md` (v3), `.agents/research/voc-arastirma.md`, `competitor-profiles/_summary.md`
**Sınırlama:** Anahtar kelime hacim aracı bağlı değil. "Arama potansiyeli" puanı sorgu kalıbı, rakip zayıflığı ve hastalık yaygınlığından **tahmin**; Search Console verisi gelince (Faz 8) yeniden puanlanacak.

## Mevcut envanter

| Grup | Adet | Durum | Karar |
|---|---|---|---|
| "[İlaç] nedir" yazıları | 17 | ~800 kelime, sorgu kalıbında H2'ler, SSS var | **Koru + güçlendir:** yazar, tarih, kaynak, "Türkiye'de var mı / nereden bulunur" H2 |
| Sağlık rehberleri | 6 | 430–540 kelime, ince | **Genişlet** (leishmania, kalp kurdu, osteoartrit önce) |
| Ürün sayfaları | 24 | ~660 kelime, SSS şeması var | **Güçlendir:** "Türkiye'de var mı / Kıbrıs'tan nasıl alınır" bölümü, ön sipariş mesajı |
| Silinecek / birleştirilecek | 0 | — | — |

## İçerik sütunları

### Sütun 1 — İlaca erişim: "Türkiye'de bulunamayan ilaç, Kıbrıs'ta"
**Neden:** VOC Tema 1–2 (Yüksek güven). Rakipsiz alan. Doğrudan WhatsApp siparişine bağlanıyor.
**Niyet:** Karar / ticari. **Biçim:** Hub sayfası + ürün sayfalarına bölüm.
**Kural:** Tüm ilaçlarda "Türkiye'de bulmakta zorlanılan" ifadesi kullanılır; ruhsat iddiası, kullanıcının listesi gelene kadar yapılmaz. Taşıma/gümrük tavsiyesi verilmez (kullanıcı kararı).

### Sütun 2 — Hastalık rehberleri (Kıbrıs ve Türkiye bağlamında)
**Neden:** VOC Tema 3: tanı anındaki çaresizlik. Rakip içerikler eski (petmania 2017) veya hatalı (nedirneiseyarar).
**Niyet:** Farkındalık. **Biçim:** Hastalık başına hub → ilgili ilaç rehberlerine bağlantı.
**Kümeler:** Leishmaniasis · Kalp kurdu · Mast hücreli tümör · Osteoartrit (köpek/kedi) · Kaşıntı/atopik dermatit · Cushing · Parvo

### Sütun 3 — İlaç rehberleri (nedir / nasıl etki eder / yan etkileri)
**Neden:** "X nedir" sorguları AI Overviews'u en sık tetikleyen tür; en ucuz AEO kazancı. 17 yazı zaten var.
**Niyet:** Farkındalık → değerlendirme. **Biçim:** Mevcut yazılar + karşılaştırmalar (Faz 4b).

### Sütun 4 — Paylaşılabilir otorite içeriği (GEO)
**Neden:** Aranabilir içerik bağlantı kazanmaz. Yapay zeka asistanları istatistik ve kaynak içeren sayfaları alıntılar.
**Biçim:** Kaynaklı veri derlemesi, resmî verilerle "yan etki" açıklamaları, hekim görüşü.

## Küme haritası

```
Ana sayfa
├── [S1] Türkiye'de bulunamayan veteriner ilaçları (HUB, yeni)
│     ├── 24 ürün sayfası → her birine "Türkiye'de var mı / Kıbrıs'tan nasıl alınır" bölümü
│     └── Kıbrıs'a gelmeden ilaç ayırtma (SSS genişletme / nasıl sipariş)
│
├── [S2] Hastalık rehberleri
│     ├── Leishmaniasis (HUB, genişlet) ── Milteforan nedir · Leishmania ilaçları karşılaştırma [4b]
│     ├── Kalp kurdu (genişlet) ── Immiticide nedir
│     ├── Mast hücreli tümör (yeni) ── Palladia nedir · Stelfonta nedir · Palladia mı Stelfonta mı [4b]
│     ├── Köpek osteoartrit (genişlet) ── Librela nedir · Librela yan etkileri
│     ├── Kedi osteoartrit (genişlet) ── Solensia nedir
│     ├── Kaşıntı / atopik dermatit (genişlet) ── Cytopoint nedir · Atopica nedir · Megaderm nedir · Cytopoint mi Apoquel mi [4b]
│     ├── Cushing sendromu (yeni) ── Vetoryl nedir
│     └── Parvo (yeni) ── Virbagen Omega nedir
│
├── [S3] Diğer ilaç rehberleri: Cerenia · Easotic · Ornipural · Propalin · Suprelorin (Suprelorin mı cerrahi mi [4b]) · İzofluran
│
└── [S4] Paylaşılabilir: Kıbrıs'ta leishmania verileri · Librela yan etkileri (resmî veriler) · Buzdolabında saklanan ilaçlar (mevcut)
```

Bağlantı kuralı: Hastalık hub'ı ↔ ilaç rehberi ↔ ürün sayfası (üç yönlü). Her ilaç rehberi ve ürün sayfası S1 hub'ına bağlanır.

## Puanlanmış ilk 20 konu

Puan = Müşteri etkisi × 0,4 + İçerik-pazar uyumu × 0,3 + Arama potansiyeli (tahmin) × 0,2 + Kaynak gereksinimi × 0,1 (10 = kolay)

| # | Başlık (sorgu kalıbında) | Sayfa | Tür | Aşama | Mü | Uy | Ar | Ka | **Puan** |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Milteforan Türkiye'de var mı? Nereden bulunur? | Ürün + nedir yazısına bölüm | Aranabilir | Karar | 9 | 10 | 7 | 10 | **9,0** |
| 2 | Türkiye'de bulunamayan veteriner ilaçları: Kıbrıs'tan nasıl temin edilir? | Yeni hub | Aranabilir | Karar | 9 | 10 | 7 | 9 | **8,9** |
| 3 | Librela Türkiye'de var mı? Nereden bulunur? | Ürün + nedir yazısına bölüm | Aranabilir | Karar | 8 | 10 | 8 | 10 | **8,8** |
| 4 | Köpeklerde leishmaniasis: belirtiler, tedavi ve Kıbrıs'taki durum | Mevcut, genişlet (480 → ~1.500) | Her ikisi | Farkındalık | 9 | 9 | 8 | 8 | **8,7** |
| 5 | Palladia Türkiye'de var mı? Nereden bulunur? | Ürün + nedir yazısına bölüm | Aranabilir | Karar | 8 | 10 | 6 | 10 | **8,4** |
| 6 | Leishmania tedavisinde kullanılan ilaçlar: Milteforan, Glucantime, allopurinol | Yeni (4b) | Aranabilir | Değerlendirme | 9 | 9 | 7 | 7 | **8,4** |
| 7 | Cytopoint Türkiye'de var mı? Nereden bulunur? | Ürün + nedir yazısına bölüm | Aranabilir | Karar | 7 | 10 | 7 | 10 | **8,2** |
| 8 | Köpeklerde mast hücreli tümör: belirtiler, evreler, tedavi | Yeni hub | Aranabilir | Farkındalık | 8 | 9 | 7 | 7 | **8,0** |
| 9 | Kıbrıs'a gelmeden ilaç nasıl ayırtılır? (stok, depodan temin, çoklu kutu) | SSS genişletme | Aranabilir | Karar | 8 | 10 | 4 | 10 | **8,0** |
| 10 | Köpeklerde osteoartrit: belirtiler ve tedavi (Librela, NSAİİ, kilo kontrolü) | Mevcut, genişlet | Aranabilir | Farkındalık | 7 | 9 | 8 | 8 | **7,9** |
| 11 | Köpeklerde kalp kurdu: belirtiler, test, tedavi | Mevcut, genişlet | Aranabilir | Farkındalık | 7 | 9 | 7 | 8 | **7,7** |
| 12 | Librela yan etkileri: resmî veriler ne diyor? | Yeni | **Paylaşılabilir** | Değerlendirme | 7 | 8 | 8 | 8 | **7,6** |
| 13 | Palladia mı Stelfonta mı? Mast hücreli tümörde iki seçenek | Yeni (4b) | Aranabilir | Değerlendirme | 7 | 9 | 5 | 7 | **7,2** |
| 14 | Suprelorin mi cerrahi kısırlaştırma mı? | Yeni (4b) | Aranabilir | Değerlendirme | 6 | 8 | 8 | 8 | **7,2** |
| 15 | Köpeklerde kaşıntı ve atopik dermatit | Mevcut, genişlet | Aranabilir | Farkındalık | 6 | 8 | 8 | 8 | **7,2** |
| 16 | Köpeklerde Cushing sendromu: belirtiler, tanı, tedavi | Yeni | Aranabilir | Farkındalık | 6 | 8 | 8 | 7 | **7,1** |
| 17 | Kedilerde osteoartrit: sessiz ağrıyı fark etmek | Mevcut, genişlet | Aranabilir | Farkındalık | 6 | 9 | 6 | 8 | **7,1** |
| 18 | Kıbrıs'ta köpek leishmaniasis: yaygınlık verileri ve korunma | Yeni | **Paylaşılabilir** | Farkındalık | 7 | 8 | 6 | 6 | **7,0** |
| 19 | Köpeklerde parvovirüs: belirtiler ve ilk saatler | Yeni | Aranabilir | Farkındalık | 6 | 7 | 9 | 7 | **7,0** |
| 20 | Cytopoint mi Apoquel mi? | Yeni (4b) | Aranabilir | Değerlendirme | 6 | 7 | 8 | 7 | **6,8** |

Kısaltmalar: Mü = müşteri etkisi, Uy = içerik-pazar uyumu, Ar = arama potansiyeli, Ka = kaynak gereksinimi.

**Not:** "Nedir" sorguları (AEO için en ucuz kazanç) 17 mevcut yazıyla zaten kapsanıyor. Bu yazılar ilk 20'de ayrı sayılmadı; Faz 4'te toplu olarak güçlendirilecek (yazar, tarih, kaynaklar, 40–60 kelimelik doğrudan yanıt paragrafı).

## Faz 4'e devredilen H2 adayları (müşteri dilinden)

Her ürün sayfası ve "nedir" yazısı için:
- "[İlaç] Türkiye'de var mı?" — Vetilac, Petmania
- "[İlaç] nereden bulunur / nasıl temin edilir?" — Petmania ("nereden alırım", "nasıl temin ederim")
- "Kıbrıs'a gelmeden ayırtabilir miyim?" — WhatsApp ("ekim başında Kıbrıs'a geleceğiz")
- "Stokta yoksa ne olur?" — WhatsApp ("depoya sorabilir misiniz")
- "Birden fazla kutu alabilir miyim?" — WhatsApp ("6 kutu en az")
- "[İlaç] yan etkileri nelerdir?" — Petmania ("keşke kullanmasaydık")

Hastalık rehberleri için: "[Hastalık] ilacı nereden bulunur?", "[Hastalık] tedavisi var mı?", "Köpeğim uyutulmak zorunda mı?" (Petmania: "en son uyutuluyor dedikleri için").

## Faz 4b'ye yönlendirilenler
Markalı rakip olmadığı için 4b ilaç karşılaştırmalarına dönüştürüldü: #6, #13, #14, #20. Hepsinde doz verilmez, hekim onayı gerekir.

## Doğrulama bekleyen
- [ ] Ruhsat listesi: kullanıcı gönderecek. O zamana kadar **tüm ilaçlarda** "Türkiye'de bulmakta zorlanılan" ifadesi kullanılır, ruhsat iddiası yapılmaz (kullanıcı kararı, 2026-12-11).
- [ ] #18 için Kıbrıs leishmania yaygınlık çalışmaları (akademik kaynak) aranacak.
- [ ] Hekim onayı: #6, #13, #14, #20 karşılaştırmaları Dr. Gökay Yeşilovalı tarafından gözden geçirilmeli.
