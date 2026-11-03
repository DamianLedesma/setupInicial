#!/usr/bin/env python3
"""Genera index.html (documento completo, instalable como PWA) a partir de src/app.html.

src/app.html es la fuente única: se publica tal cual como Artifact de claude.ai
(que añade su propio esqueleto) y aquí se envuelve en un documento HTML completo.
"""
from pathlib import Path

ROOT = Path(__file__).parent
body = (ROOT / "src" / "app.html").read_text(encoding="utf-8")

head = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0e2433">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="icon.svg">
<style>
:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
body{margin:0;font:14px/1.5 system-ui,sans-serif}
img{max-width:100%}
[hidden]{display:none!important}
</style>
</head>
<body>
"""
(ROOT / "index.html").write_text(head + body + "\n</body>\n</html>\n", encoding="utf-8")
print("index.html generado")
