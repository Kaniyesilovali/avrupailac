# Site Mimarisi — Avrupa İlaç

**Tarih:** 2026-12-11 · **Faz:** 3 · **Durum:** URL haritası **onaylandı** (kullanıcı, 2026-12-11)
**Girdi:** `.agents/content-strategy.md`
**Site tipi:** Küçük işletme + içerik (hibrit), 2 seviye derinlik. Site yayında değil, bu yüzden yönlendirme (301) gerekmiyor.

## Mimari kararlar

| # | Karar | Neden |
|---|---|---|
| K1 | **Ürün sayfaları 24 → 17:** ilaç başına tek sayfa, boyutlar/dozlar sayfa içinde seçenek | Librela 15/30, Palladia 10/15/50 gibi varyant sayfaları aynı aramada birbiriyle yarışıyor (kanibalizasyon). "Librela Türkiye'de var mı" sorgusunun tek hedefi olmalı. Varyant sayfalarının içeriği büyük ölçüde aynı (ince/kopya içerik riski). |
| K2 | **Ürün URL'si = ilaç adı:** `/urun/librela.html` | Kısa, sorguyla eşleşen, boyut değişse de sabit kalan adres |
| K3 | **Niyet ayrımı:** ürün sayfası = "nereden bulunur / Türkiye'de var mı / sipariş" (ticari); "nedir" yazısı = bilgi | Aynı ilaç için iki sayfanın aynı sorguda yarışmasını önler. Nedir yazısı, kısa bir "nereden bulunur" paragrafıyla ürün sayfasına bağlanır. |
| K4 | **Yeni L1 hub:** `/turkiyede-bulunmayan-veteriner-ilaclari.html` | Sütun 1'in merkez sayfası; ana menüden tek tık |
| K5 | **Blog düz kalır:** `/blog/{slug}.html`; hastalık rehberleri ve karşılaştırmalar da burada | 40'tan az yazı için kategori klasörü gereksiz derinlik. Hub-spoke ilişkisi URL yerine iç bağlantıyla kurulur. |
| K6 | **`.html` uzantısı korunur** | Statik barındırma; tutarlılık. Uzantısız adresler sunucu yönlendirmesi gerektirir, kazancı yok. |
| K7 | **Leishmania slug'ı genelleşir:** `kibrista-kopeklerde-leishmaniasis` → `kopeklerde-leishmaniasis` | Hedef kitle artık Türkiye + KKTC. "Kıbrıs" sayfa içinde H2 olarak kalır. |

**Not (çapraz alan adı):** animare.vet'te de `/tr/blog/kopeklerde-leishmaniasis/` var. İki sayfa aynı sorguda yarışabilir. Öneri: Avrupa İlaç sürümü **tedavi ve ilaç** odaklı olsun, Animare'ninki **hastalık ve korunma** odaklı; iki sayfa birbirine bağlantı versin.

## 1. Sayfa hiyerarşisi

```
Ana Sayfa (/)
├── Ürünler (/urunler.html)
│   └── 17 ürün sayfası (/urun/{ilac}.html)
├── Türkiye'de Bulunmayan Veteriner İlaçları (/turkiyede-bulunmayan-veteriner-ilaclari.html)  [YENİ HUB]
├── Blog (/blog.html)
│   ├── Hastalık rehberleri (8)
│   │   ├── /blog/kopeklerde-leishmaniasis.html            [YENİDEN ADLANDIR + genişlet]
│   │   ├── /blog/kopeklerde-kalp-kurdu.html               [genişlet]
│   │   ├── /blog/kopeklerde-mast-hucreli-tumor.html       [YENİ]
│   │   ├── /blog/kopeklerde-osteoartrit-belirtileri-ve-tedavisi.html [genişlet]
│   │   ├── /blog/kedilerde-osteoartrit-sessiz-agri.html   [genişlet]
│   │   ├── /blog/kopeklerde-kasinti-ve-atopik-dermatit.html [genişlet]
│   │   ├── /blog/kopeklerde-cushing-sendromu.html         [YENİ]
│   │   └── /blog/kopeklerde-parvovirus.html               [YENİ]
│   ├── İlaç rehberleri (17 mevcut /blog/{ilac}-nedir.html)
│   ├── Karşılaştırmalar (4, Faz 4b)
│   │   ├── /blog/leishmania-tedavisinde-kullanilan-ilaclar.html
│   │   ├── /blog/palladia-mi-stelfonta-mi.html
│   │   ├── /blog/suprelorin-mi-cerrahi-kisirlastirma-mi.html
│   │   └── /blog/cytopoint-mi-apoquel-mi.html
│   └── Paylaşılabilir (3)
│       ├── /blog/librela-yan-etkileri.html                [YENİ]
│       ├── /blog/kibrista-leishmaniasis-yayginligi.html   [YENİ]
│       └── /blog/buzdolabinda-saklanan-veteriner-ilaclari.html
├── SSS (/sss.html)  → "Kıbrıs'a gelmeden ayırtma" bölümü eklenir
├── Hakkımızda (/hakkimizda.html)  → hekim profilleri eklenir
└── İletişim (/iletisim.html)
```

Derinlik: en derin sayfa 2 tık (Ana Sayfa → Blog → yazı / Ürünler → ürün). 3 tık kuralı sağlanıyor.

## 2. Görsel site haritası

```mermaid
graph TD
    subgraph Header
        HOME[Ana Sayfa]
        URUN[Ürünler]
        HUB[Türkiye'den Sipariş<br/>hub]
        BLOG[Rehberler]
        SSS[SSS]
        HAK[Hakkımızda]
        WA((WhatsApp CTA))
    end

    HOME --> URUN & HUB & BLOG & SSS & HAK
    URUN --> P[17 ürün sayfası]
    HUB <--> P
    BLOG --> H[8 hastalık rehberi]
    BLOG --> N[17 ilaç rehberi]
    BLOG --> C[4 karşılaştırma]
    BLOG --> S[3 paylaşılabilir]
    H <--> N
    N <--> P
    C --> N
    C --> P
    S --> H
    P --> WA
    HUB --> WA

    subgraph Footer
        ILET[İletişim]
        SSSF[SSS]
        HUBF[Türkiye'de bulunmayan ilaçlar]
    end
```

## 3. URL haritası

### Statik ve hub sayfaları
| Sayfa | URL | Üst | Menü | Öncelik | Durum |
|---|---|---|---|---|---|
| Ana Sayfa | `/` | — | Logo | Yüksek | Mevcut |
| Ürünler | `/urunler.html` | Ana Sayfa | Header | Yüksek | Mevcut |
| Türkiye'de Bulunmayan Veteriner İlaçları | `/turkiyede-bulunmayan-veteriner-ilaclari.html` | Ana Sayfa | Header ("Türkiye'den Sipariş") + footer | **Yüksek** | **Yeni** |
| Blog | `/blog.html` | Ana Sayfa | Header ("Rehberler") | Orta | Mevcut |
| SSS | `/sss.html` | Ana Sayfa | Header | Orta | Mevcut + bölüm |
| Hakkımızda | `/hakkimizda.html` | Ana Sayfa | Header | Orta | Mevcut + hekim profili |
| İletişim | `/iletisim.html` | Ana Sayfa | Footer + CTA | Orta | Mevcut |

### Ürün sayfaları (24 → 17)
| İlaç | Yeni URL | Birleşen eski URL'ler |
|---|---|---|
| Atopica Kedi | `/urun/atopica-kedi.html` | atopica-kedi-100-mg-ml-5-ml |
| Cerenia | `/urun/cerenia.html` | cerenia-20-ml |
| Cytopoint | `/urun/cytopoint.html` | cytopoint-40-mg |
| Easotic | `/urun/easotic.html` | easotic-10-ml |
| Immiticide | `/urun/immiticide.html` | immiticide-25-mg-ml |
| Isoflutek (İzofluran) | `/urun/isoflutek-izofluran.html` | isoflutek-izofluran-250-ml |
| Librela | `/urun/librela.html` | librela-15-mg, librela-30-mg |
| Megaderm | `/urun/megaderm.html` | megaderm-28x4-ml, megaderm-28x8-ml |
| Milteforan | `/urun/milteforan.html` | milteforan-20-mg-ml-60-ml, milteforan-20-mg-ml-90-ml |
| Ornipural | `/urun/ornipural.html` | ornipural-100-ml |
| Palladia | `/urun/palladia.html` | palladia-10-mg, palladia-15-mg, palladia-50-mg |
| Propalin | `/urun/propalin.html` | propalin-100-ml |
| Solensia | `/urun/solensia.html` | solensia-7-mg-ml |
| Stelfonta | `/urun/stelfonta.html` | stelfonta |
| Suprelorin | `/urun/suprelorin.html` | suprelorin-4-7-mg, suprelorin-9-4-mg |
| Vetoryl | `/urun/vetoryl.html` | vetoryl-10-mg, vetoryl-30-mg |
| Virbagen Omega | `/urun/virbagen-omega.html` | virbagen-omega |

Her ürün sayfasında: varyant seçici (boyut + adet → WhatsApp mesajına yazılır), Product şemasında birden fazla varyant.

### Blog
| Sayfa | URL | Durum |
|---|---|---|
| 17 ilaç rehberi | `/blog/{ilac}-nedir.html` | Mevcut, URL değişmez |
| Leishmaniasis | `/blog/kopeklerde-leishmaniasis.html` | **Yeniden adlandır** (eski: kibrista-kopeklerde-leishmaniasis) |
| Kalp kurdu, osteoartrit ×2, kaşıntı, buzdolabı | mevcut slug'lar | Mevcut, URL değişmez |
| Mast hücreli tümör | `/blog/kopeklerde-mast-hucreli-tumor.html` | Yeni |
| Cushing | `/blog/kopeklerde-cushing-sendromu.html` | Yeni |
| Parvo | `/blog/kopeklerde-parvovirus.html` | Yeni |
| Leishmania ilaçları | `/blog/leishmania-tedavisinde-kullanilan-ilaclar.html` | Yeni (4b) |
| Palladia mı Stelfonta mı | `/blog/palladia-mi-stelfonta-mi.html` | Yeni (4b) |
| Suprelorin mi cerrahi mi | `/blog/suprelorin-mi-cerrahi-kisirlastirma-mi.html` | Yeni (4b) |
| Cytopoint mi Apoquel mi | `/blog/cytopoint-mi-apoquel-mi.html` | Yeni (4b) |
| Librela yan etkileri | `/blog/librela-yan-etkileri.html` | Yeni |
| Kıbrıs'ta leishmaniasis yaygınlığı | `/blog/kibrista-leishmaniasis-yayginligi.html` | Yeni |

**Toplam:** 7 statik/hub + 17 ürün + 35 blog = 59 sayfa (bugün 54). Yeni sayfa: 1 hub + 9 blog. 7 ürün sayfası kaldırılıyor.

## 4. Navigasyon

**Header (6 öğe + CTA):** Ürünler · Türkiye'den Sipariş · Rehberler · SSS · Hakkımızda · İletişim · **[WhatsApp]** butonu sağda
- "Ana Sayfa" bağlantısı çıkar (logo zaten ana sayfaya gidiyor).
- "Blog" etiketi "Rehberler" olur, URL `/blog.html` aynı kalır. Kullanıcı "rehber" arıyor, "blog" değil.
- Mobil menü aynı sırayla.

**Footer (mevcut 4 sütun korunur):**
- Sayfalar: + "Türkiye'de bulunmayan ilaçlar"
- Ürünler: öne çıkan 5 ürün (17 sayfaya göre güncellenir)
- Sağlık rehberleri: 8 hastalık rehberi
- İlaç rehberleri: 17 "nedir" yazısı (mevcut)

**Breadcrumb (URL ile hizalı, mevcut yapı korunur):**
- Ürün: Ana Sayfa › Ürünler › Librela
- Yazı: Ana Sayfa › Rehberler › Köpeklerde Leishmaniasis
- Hub: Ana Sayfa › Türkiye'de Bulunmayan Veteriner İlaçları

## 5. İç bağlantı planı

**Hub (Türkiye'de bulunmayan ilaçlar) →** 17 ürün sayfası (ilaç adı + ne için: "Librela, köpeklerde osteoartrit ağrısı"), SSS ayırtma bölümü, WhatsApp. **Geri:** her ürün sayfası ve her "nedir" yazısı hub'a bağlanır ("Türkiye'de bulmakta zorlanılan diğer ilaçlar").

**Hastalık rehberi (hub) ↔ ilaç rehberleri ↔ ürün sayfası:**
| Hastalık rehberi | İlaç rehberleri | Ürün sayfaları | Karşılaştırma |
|---|---|---|---|
| Leishmaniasis | Milteforan | milteforan | Leishmania ilaçları |
| Kalp kurdu | Immiticide | immiticide | — |
| Mast hücreli tümör | Palladia, Stelfonta | palladia, stelfonta | Palladia mı Stelfonta mı |
| Köpek osteoartrit | Librela | librela | Librela yan etkileri |
| Kedi osteoartrit | Solensia | solensia | — |
| Kaşıntı / atopik dermatit | Cytopoint, Atopica, Megaderm, Easotic | cytopoint, atopica-kedi, megaderm, easotic | Cytopoint mi Apoquel mi |
| Cushing | Vetoryl | vetoryl | — |
| Parvo | Virbagen Omega, Cerenia | virbagen-omega, cerenia | — |
| (hastalık rehberi yok) | Ornipural, Propalin, Suprelorin, İzofluran | ilgili ürünler | Suprelorin mi cerrahi mi |

**Kurallar:**
- Her hastalık rehberi bağlı tüm ilaç rehberlerine ve ürün sayfalarına bağlanır; her ilaç rehberi kendi hastalık rehberine geri bağlanır.
- Bağlantı metni açıklayıcı olur ("Milteforan'ın nasıl etki ettiği"), "buraya tıklayın" kullanılmaz.
- 1.000 kelimede 5–10 bağlamsal bağlantı.
- Paylaşılabilir yazılar ilgili hastalık rehberine bağlanır (otorite aktarımı).
- Yetim sayfa olmaz: build.py her sayfayı en az bir listede gösterir. Faz 5'te kontrol edilecek.

## Kodlama devri (Faz 4)
1. `PRODUCTS` veri modeline `variants` alanı ekle; 24 kaydı 17'ye indir; slug'ları K2'ye göre güncelle.
2. Varyant seçici + WhatsApp mesajına boyut ekle.
3. Eski 7 ürün HTML dosyasını ve SVG'leri sil (site yayında olmadığı için yönlendirme gerekmez).
4. `blog_yazilari.py` içinde leishmania slug'ını değiştir; `products` referanslarını yeni ürün slug'larına güncelle.
5. Hub sayfası için `build_hub()`; NAV ve footer güncellemesi.
6. sitemap.xml ve llms.txt build ile otomatik yenilenir; kontrol et.
