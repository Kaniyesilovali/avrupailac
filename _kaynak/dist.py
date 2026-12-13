# -*- coding: utf-8 -*-
"""Yayın paketi: sunucuya yüklenecek dosyaları dist/ klasörüne toplar.
Kullanım: npm run dist   (önce derler, sonra dist/ oluşturur)
FileZilla ile dist/ klasörünün İÇERİĞİNİ sunucunun web köküne yükleyin."""
import os, shutil, sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# İsteğe bağlı argüman: kaynak kök (git kancası commit içeriğini geçici klasöre açıp verir)
ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else PROJECT
DIST = os.path.join(PROJECT, "dist")

ROOT_FILES_EXT = (".html", ".txt", ".xml", ".ico")  # kökteki sayfalar, robots.txt, llms.txt, sitemap.xml, favicon.ico
DIRS = ("blog", "urun", "assets")
SKIP = {os.path.join("assets", "css", "input.css")}  # Tailwind kaynağı, sunucuda gereksiz

shutil.rmtree(DIST, ignore_errors=True)
os.makedirs(DIST)
count = 0

for name in sorted(os.listdir(ROOT)):
    src = os.path.join(ROOT, name)
    if os.path.isfile(src) and name.endswith(ROOT_FILES_EXT):
        shutil.copy2(src, os.path.join(DIST, name)); count += 1

for d in DIRS:
    for base, _, files in os.walk(os.path.join(ROOT, d)):
        for f in files:
            if f.startswith("."):
                continue
            src = os.path.join(base, f)
            rel = os.path.relpath(src, ROOT)
            if rel in SKIP:
                continue
            dst = os.path.join(DIST, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst); count += 1

shutil.copy2(os.path.join(ROOT, "_kaynak", "sunucu", "htaccess"), os.path.join(DIST, ".htaccess")); count += 1

for must in ("index.html", "404.html", "robots.txt", "sitemap.xml", "assets/css/site.css"):
    assert os.path.exists(os.path.join(DIST, must)), f"eksik: {must}"

print(f"dist/ hazır: {count} dosya -> {DIST}")
