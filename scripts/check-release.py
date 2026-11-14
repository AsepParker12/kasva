#!/usr/bin/env python3
"""Pemeriksa rilis Kasva — jalankan sebelum menerbitkan versi baru.

Memeriksa:
1. Nomor versi di index.html (APP_VER) sama dengan nama cache di sw.js.
2. manifest.webmanifest valid, dan semua ikon & screenshot yang disebut
   benar-benar ada dengan ukuran yang sesuai.
3. Berkas penting ada: index.html, sw.js, manifest, LICENSE, README.
4. Sintaks JavaScript di index.html (memakai `node --check` bila tersedia).

Keluar dengan kode 1 bila ada masalah.
"""
import json
import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
problems = []


def check(cond, msg):
    print(("OK   " if cond else "GAGAL") + " " + msg)
    if not cond:
        problems.append(msg)


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    w, h = struct.unpack(">II", head[16:24])
    return f"{w}x{h}"


index = (ROOT / "index.html").read_text(encoding="utf-8")
sw = (ROOT / "sw.js").read_text(encoding="utf-8")

m_app = re.search(r"APP_VER='(\d+)'", index)
m_cache = re.search(r"kasva-v(\d+)", sw)
check(bool(m_app), "APP_VER ditemukan di index.html")
check(bool(m_cache), "nama cache kasva-vNN ditemukan di sw.js")
if m_app and m_cache:
    check(m_app.group(1) == m_cache.group(1),
          f"versi sinkron: APP_VER={m_app.group(1)} vs cache v{m_cache.group(1)}")

for name in ["index.html", "sw.js", "manifest.webmanifest", "LICENSE", "README.md"]:
    check((ROOT / name).exists(), f"berkas {name} ada")

manifest = json.loads((ROOT / "manifest.webmanifest").read_text(encoding="utf-8"))
for icon in manifest.get("icons", []):
    p = ROOT / icon["src"]
    check(p.exists() and png_size(p) == icon["sizes"],
          f"ikon {icon['src']} ada dan ukurannya {icon['sizes']}")
for shot in manifest.get("screenshots", []):
    p = ROOT / shot["src"]
    check(p.exists() and png_size(p) == shot["sizes"],
          f"screenshot {shot['src']} ada dan ukurannya {shot['sizes']}")
for sc in manifest.get("shortcuts", []):
    check(sc.get("name") and sc.get("url"), f"shortcut '{sc.get('name')}' lengkap")

# Sintaks JS (opsional, bila node tersedia)
try:
    scripts = re.findall(r"<script(?:\s[^>]*)?>(.*?)</script>", index, re.S)
    bad = 0
    with tempfile.TemporaryDirectory() as td:
        for i, s in enumerate(scripts):
            if not s.strip():
                continue
            f = Path(td) / f"s{i}.js"
            f.write_text(s, encoding="utf-8")
            r = subprocess.run(["node", "--check", str(f)],
                               capture_output=True, text=True)
            if r.returncode != 0:
                bad += 1
                print(r.stderr[:800])
    check(bad == 0, f"sintaks {len(scripts)} blok script valid")
except FileNotFoundError:
    print("LEWATI sintaks JS: node tidak ditemukan")

print()
if problems:
    print(f"{len(problems)} masalah ditemukan. Jangan rilis dulu.")
    sys.exit(1)
print("Semua pemeriksaan lulus. Siap rilis.")
