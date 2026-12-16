# -*- coding: utf-8 -*-
"""Sosyal paylaşım görselini (WhatsApp, Facebook vb.) üretir: assets/img/og-animare.jpg (1200×630).
Kullanım: python3 _kaynak/og_gorsel.py   (Google Chrome ve Pillow gerekir; çıktı repoda tutulur)
Tasarım değişirse dosya adını da değiştirin (build.py > OG_IMAGE): WhatsApp eski görseli adresiyle önbellekte tutar."""
import os, pathlib, subprocess, tempfile
from PIL import Image
from build import BRAND, OG_IMAGE, OUT

CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
logo = pathlib.Path(OUT, "_kaynak", "animare-logo-buyuk.png").as_uri()
letters = "".join("<i></i>" if ch == " " else f"<span>{ch}</span>" for ch in "AVRUPA İLAÇ")

# İçerik ortada: WhatsApp küçük önizlemede görselin ortasını kare kırpabiliyor.
HTML = f"""<!DOCTYPE html><html lang="tr"><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700&display=block">
<style>
*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:630px;background:#fff;font-family:"Plus Jakarta Sans",Arial,sans-serif;
display:flex;flex-direction:column;align-items:center;justify-content:center;border-bottom:20px solid #1776ff}}
img{{width:590px;display:block}}
.ad{{width:590px;display:flex;justify-content:space-between;margin-top:30px;font-size:42px;font-weight:700;line-height:1;color:#242527}}
.ad i{{width:16px}}
p{{margin-top:52px;font-size:32px;font-weight:500;color:#3f4a5c}}
</style><img src="{logo}" alt=""><div class="ad">{letters}</div><p>Veteriner ilaçları · WhatsApp ile sipariş</p></html>"""

with tempfile.TemporaryDirectory() as t:
    src, png = os.path.join(t, "og.html"), os.path.join(t, "og.png")
    pathlib.Path(src).write_text(HTML, encoding="utf-8")
    # Pencere uzun tutulup kırpılır: yeni headless modunda görünür alan pencereden kısa olabiliyor.
    subprocess.run([CHROME, "--headless", f"--user-data-dir={t}/profil", "--hide-scrollbars", "--window-size=1200,900",
                    "--virtual-time-budget=8000", f"--screenshot={png}", pathlib.Path(src).as_uri()],
                   check=True, stderr=subprocess.DEVNULL, timeout=90)
    out = os.path.join(OUT, OG_IMAGE)
    Image.open(png).convert("RGB").crop((0, 0, 1200, 630)).save(out, quality=90, optimize=True)
print(f"{out} ({os.path.getsize(out) // 1024} KB) – {BRAND}")
