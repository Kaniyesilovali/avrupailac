# Faz 5 — Teknik Denetim ve Yapılandırılmış Veri

**Tarih:** 2026-12-11 · **Kapsam:** yerel derleme (57 HTML) + canlı alan adı `avrupailac.animare.vet`
**Yöntem:** Yerel dosyalar için Python denetim betiği; JSON-LD için schema.org resmî sözlüğüne (schemaorg-current-https.jsonld) karşı tip/özellik doğrulaması; canlı alan için `curl` (farklı bot kimlikleriyle).

## Özet

Yerel site teknik olarak temiz: kırık bağlantı yok, her sayfada tek H1, kendine işaret eden canonical, `lang="tr"`, viewport, OG/Twitter etiketleri ve geçerli JSON-LD var. **Kritik sorun sitede değil, Cloudflare'de:** canlı alan adında yapay zeka botları sunucuda engelleniyor ve Cloudflare, `robots.txt`'e kendi engelleme listesini ekliyor. Bu düzeltilmezse Faz 6'nın GEO yarısı işlemez.

## Kritik (yayından önce)

### 1. Cloudflare yapay zeka botlarını engelliyor — AÇIK (kullanıcı eylemi)
- **Kanıt (2026-12-11, curl):**
  | Bot | Sonuç |
  |---|---|
  | GPTBot | 403 |
  | ClaudeBot | 403 |
  | PerplexityBot | **403** (Perplexity atıfları için gereken arama botu) |
  | OAI-SearchBot | 200 |
- Canlı `robots.txt` "Cloudflare Managed Content" içeriyor: GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot vb. için `Disallow: /`; ayrıca `Content-Signal: search=yes,ai-train=no,use=reference`. Aynı liste `animare.vet`'te de var.
- **Etki:** Yüksek. Perplexity sayfaları hiç okuyamaz; Claude ve ChatGPT'nin eğitim/indeks botları dışarıda kalır. Faz 0'daki "bot erişimi açık" kontrolü yalnızca yerel dosyaya bakmıştı; canlıda geçerli değil.
- **Düzeltme (Cloudflare paneli → alan adı → AI Crawl Control / Security → Bots):**
  1. "Block AI bots" / AI Crawl Control'de en azından PerplexityBot, ClaudeBot, GPTBot için "Allow".
  2. "Manage your robots.txt" (Cloudflare managed robots.txt) özelliğini kapatın; sitenin kendi `robots.txt`'i yayınlansın.
  3. Karar sizin: eğitim botlarına (GPTBot, ClaudeBot, Google-Extended) izin vermek modellerin uzun vadeli bilgisine girer; yalnızca arama botlarına izin vermek (OAI-SearchBot, Claude-SearchBot, PerplexityBot) daha dar ama yine işe yarar. Program hedefi için öneri: hepsine izin.
- **Doğrulama:** Düzeltmeden sonra aynı `curl -A` testi 200 dönmeli; `robots.txt` bizim dosyamızla aynı olmalı.

### 2. Alan adı şu an cPanel varsayılan sayfası gösteriyor — BİLGİ
- `https://avrupailac.animare.vet/` → `/cgi-sys/defaultwebpage.cgi`'ye yönlendiren boş sayfa (son değişiklik 2026-01-13). Hub sayfası 404. Site henüz yüklenmemiş.
- **Öneri:** Yüklemeden önce Search Console'a alan adını ekleyin; yükleme sonrası `sitemap.xml` gönderin. Boş sayfa uzun süre indekslenirse sorun yok, ama yükleme ile Search Console kaydı aynı gün yapılmalı.

## Düzeltildi (bu fazda)

| Sorun | Etki | Düzeltme |
|---|---|---|
| 9 sayfada meta açıklama 160 karakterden uzun | Düşük | Kısaltıldı (kaynak: `blog_*.py`) |
| `blog.html` ve `urunler.html`'de H1 → H3 atlaması | Düşük | Kart ızgarasından önce görünmez (`sr-only`) H2 |
| Ürün şeması `Product` ama `offers`/`review`/`aggregateRating` yok → Google "geçersiz öğe" hatası verir | Orta | 16 ilaç `Drug`, Megaderm `DietarySupplement` (`activeIngredient`, `dosageForm`, `manufacturer`, `isProprietary`). Fiyat yayınlanmadığı için ürün zengin sonucu zaten mümkün değildi. |
| Kuruluş tipi `PetStore` (yanlış kategori) | Düşük | `Organization + LocalBusiness + VeterinaryCare`; `parentOrganization` Animare; `areaServed` Kuzey Kıbrıs + Türkiye |
| Blog listesindeki `BlogPosting` öğelerinde `image`/`author` yok | Düşük | Eklendi |
| Hekim onayı şemada yok | E-E-A-T | `REVIEWED` kümesindeki yazılara `WebPage.reviewedBy` (Person) + `lastReviewed` otomatik eklenir |

## Kabul edilen / bilinçli bırakılan

- **404.html meta açıklaması kısa** — indekslenmeyen sayfa.
- **CÜSBED kaynağı `http://`** — dergi sitesinde HTTPS yanıt vermiyor; dış bağlantı, karışık içerik değil.
- **Hakkımızda ve İletişim yalnızca menü/altbilgiden bağlı** — gezinme bağlantıları taranır; yetim değil.
- **`manufacturer` Organization'da `url` yok (17)** — Google zorunluluğu yok.
- **FAQPage 52 sayfada** — Google SSS zengin sonucunu 2023'ten beri yalnızca resmî sağlık/kamu sitelerine gösteriyor; işaretleme yine de geçerli ve AEO için soru-cevap çıkarımına yarıyor. Korundu.
- **Google Fonts dış istek** — performans etkisi ölçülmedi (site yayında değil). Yayın sonrası PageSpeed Insights ile Core Web Vitals ölçülecek.

## Doğrulama çıktısı

Schema.org sözlüğüne karşı (57 JSON-LD bloğu, 2026-12-11):

```
blok: 57
Sözlük hataları: yok
Zorunlu alan eksikleri: {'Organization eksik: url': 17}   # manufacturer düğümleri, Google zorunluluğu değil
```

Şema tipleri: Organization/LocalBusiness/VeterinaryCare (57), WebSite (57), BreadcrumbList (55), FAQPage (52), BlogPosting (32), Drug (16), DietarySupplement (1), ItemList (2), Blog, AboutPage, ContactPage.

**Yayın sonrası yapılacak:** Google Rich Results Test (canlı URL ister) ile ana sayfa, bir ürün, bir yazı, SSS sayfası test edilip çıktı buraya eklenecek. PageSpeed Insights ile mobil Core Web Vitals.

## ai-seo "Schema Markup for AI" çapraz kontrolü

| Önerilen | Durum |
|---|---|
| Article/BlogPosting | ✅ yazar, tarih, kaynak (`citation`) dahil |
| FAQPage | ✅ |
| Organization | ✅ |
| Product | ↪ Drug (fiyat yok; özellikler `additionalProperty`'de) |
| Karşılaştırmalar için ItemList | ☐ 4 karşılaştırma yazısına eklenebilir — Faz 6 |
| HowTo | n/a — Google HowTo zengin sonucunu kaldırdı; adımlar numaralı listede |

## Performans ölçümü (Lighthouse 13.9.1, 2026-12-29)

PageSpeed Insights API'nin anahtarsız kotası dolu olduğundan aynı motor (Lighthouse) yerelde, canlı siteye karşı çalıştırıldı. Mobil = Lighthouse varsayılan yavaş 4G + CPU kısıtı.

| Sayfa | Mobil P / A / BP / SEO | Mobil LCP · CLS · TBT | Masaüstü P |
|---|---|---|---|
| Ana sayfa | 97–98* / 100 / 100 / 100 | 1,8–1,9 sn · 0 · 20–30 ms | 96 |
| Türkiye'de bulunmayan (hub) | 94 / 100 / 100 / 100 | 2,1 sn · 0 · 20 ms | 92 |
| Ürünler | 98 / 96 / 100 / 100 | 1,9 sn · 0,001 · 10 ms | 96 |
| Ürün (Cyclavance) | 95 / 100 / 100 / 100 | 2,3 sn · 0 · 10 ms | 98 |
| Yazı (köpeklerde leishmaniasis) | 97 / 100 / 100 / 100 | 1,9 sn · 0,053 · 10 ms | 99 |

\* İlk koşu 65 verdi (TBT 2.580 ms, "atfedilemeyen" ana iş parçacığı süresi, robots.txt zaman aşımı) — Chrome'un soğuk başlangıcı; iki tekrar 97 ve 98. Gerçek sorun değil.

Core Web Vitals eşikleri (LCP < 2,5 sn, CLS < 0,1) tüm şablonlarda geçiyor. Saha verisi (CrUX) henüz yok — trafik az.

**Küçük bulgular (kritik değil):**
- Renk kontrastı: `.chip-n` (beyaz metin, #4181dd zemin, 9 pt) 3,88:1 — 4,5:1 gerekir. Ürünler sayfası.
- `label-content-name-mismatch` (10/10 sayfa): başlıktaki logo bağlantısı `aria-label="Avrupa İlaç ana sayfa"`, görünen metin "AVRUPA İLAÇ" — ekran okuyucu/ajan için küçük tutarsızlık.
- `animare-logo.png` (24 KB) WebP/AVIF ile ~22 KB kazanç.
- GTM 189 KB aktarım, kullanılmayan JS uyarısı — beklenen, ana iş parçacığına etkisi ~40 ms.

**Rich Results Test:** hâlâ bekliyor (tarayıcı gerektiriyor, kullanıcı).
