# -*- coding: utf-8 -*-
"""HTML'lerdeki site.css bağlantısına içerik özeti ekler (site.css?v=...).

CSS tarayıcıda ve Cloudflare'de 7 gün önbellekte kalır; dosya değişince adres de değişir ve
ziyaretçi yeni sürümü hemen alır. build:css'ten sonra çalışır (npm run build).
"""
import glob, hashlib, os, re

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(OUT, "assets/css/site.css"), "rb") as f:
    v = hashlib.sha256(f.read()).hexdigest()[:8]
for pattern in ("*.html", "blog/*.html", "urun/*.html"):
    for path in glob.glob(os.path.join(OUT, pattern)):
        with open(path, encoding="utf-8") as f:
            old = f.read()
        new = re.sub(r'assets/css/site\.css(\?v=\w+)?"', f'assets/css/site.css?v={v}"', old)
        if new != old:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
print("css sürümü:", v)
