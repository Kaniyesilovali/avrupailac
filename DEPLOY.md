# Yayına alma (FileZilla)

## 1. Yayın paketini hazırla

```bash
npm install        # ilk seferde
npm run dist
```

Bu komut sayfaları ve CSS'i derler, sunucuya gidecek dosyaları `dist/` klasörüne toplar.
`_kaynak/`, `node_modules/`, `.agents/`, `competitor-profiles/`, `package.json` gibi
geliştirme dosyaları `dist/`'e **girmez**; yalnızca `dist/` yüklenir.

`dist/` içeriği:

```
.htaccess          ← Apache ayarları (gizli dosya)
index.html, urunler.html, blog.html, sss.html, hakkimizda.html, iletisim.html,
turkiyede-bulunmayan-veteriner-ilaclari.html, 404.html
robots.txt, sitemap.xml, llms.txt
assets/  blog/  urun/
```

### Commit'te otomatik güncelleme

Her `git commit` sonrası `.githooks/post-commit` kancası `dist/`'i **commit'in içeriğinden**
yeniden üretir (commit'lenmemiş değişiklikler girmez). Yani commit at → FileZilla'da
`dist/`'i yükle. Kanca hata verirse commit yine geçer, terminalde `[dist] UYARI` yazar.

Kanca bu klasörde bir kez etkinleştirilir (yeni klon/bilgisayarda tekrar):

```bash
git config core.hooksPath .githooks
```

Not: kanca derleme yapmaz; commit'ten önce `npm run build` çalıştırıp çıktıyı da commit'le.

## 2. FileZilla bağlantısı

Dosya → Site Yöneticisi → Yeni Site:

| Alan | Değer |
|---|---|
| Protokol | SFTP (varsa) veya FTP – "Açık TLS gerektir" |
| Sunucu | hosting panelindeki FTP sunucusu |
| Oturum açma türü | Normal |
| Kullanıcı / Parola | hosting FTP hesabı |

Aktarım Ayarları → Aktarım kipi: **Pasif**.

## 3. Yükle

1. **Gizli dosyaları göster:** Sunucu menüsü → *Gizli dosyaları listelemeye zorla*
   (yoksa `.htaccess` görünmez).
2. Sol panelde (yerel) `avrupailac/dist/` klasörünün **içine** gir.
3. Sağ panelde (sunucu) `avrupailac.animare.vet` alt alan adının web köküne gir
   (genelde `public_html/avrupailac` veya `avrupailac.animare.vet/` — hosting panelinde
   alt alan adının "Document Root" değerine bak).
4. Sol paneldeki **tüm dosya ve klasörleri seç** → sağ tık → *Yükle*.
5. "Hedef dosya zaten var" sorusunda: **Üzerine yaz** + *Her zaman bu eylemi kullan*
   (veya "Kaynak daha yeniyse üzerine yaz").

> `dist/` klasörünün kendisini değil, **içeriğini** yükle. Aksi halde site
> `.../dist/index.html` adresinde açılır.

## 4. Kontrol

- https://avrupailac.animare.vet/ açılıyor mu, CSS yükleniyor mu
- https://avrupailac.animare.vet/olmayan-sayfa → özel 404 sayfası
- http:// adresi https://'e yönleniyor mu
- https://avrupailac.animare.vet/sitemap.xml ve /robots.txt erişilebilir mi
- Tarayıcıda eski CSS görünürse: Cmd+Shift+R (CSS 7 gün önbelleklenir)

## Notlar

- Sunucudan silinen sayfa olursa FileZilla otomatik silmez; eski dosyayı sunucuda elle sil.
- Sunucu Nginx ise `.htaccess` yok sayılır; 404 ve HTTPS yönlendirmesi panelden ayarlanmalı.
- SSL kurulu değilse ilk yüklemede `.htaccess`'teki HTTPS yönlendirmesi siteyi açılmaz
  yapar; önce panelden SSL (Let's Encrypt) etkinleştir.
- `.htaccess` kaynağı: `_kaynak/sunucu/htaccess`. Değişiklik oraya yapılır.
