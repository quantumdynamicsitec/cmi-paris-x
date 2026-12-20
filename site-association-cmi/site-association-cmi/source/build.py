"""Construit index.html : empreinte du mot de passe par défaut + CSP avec empreintes des scripts internes."""
import base64
import hashlib
import re
import sys

src, dst = sys.argv[1], sys.argv[2]
html = open(src, encoding="utf-8").read()

html = html.replace("__DEFAULT_HASH__", "e369303824ae590c7992d127657aac1eb1612ac42fbfabb7ea61aed47d5c5004")  # empreinte SHA-256 du mot de passe par défaut

# Empreintes des scripts internes (contenu exact entre <script> et </script>)
inline = re.findall(r"<script>(.*?)</script>", html, flags=re.S)
hashes = ["'sha256-%s'" % base64.b64encode(hashlib.sha256(s.encode("utf-8")).digest()).decode() for s in inline]

csp = "; ".join([
    "default-src 'self'",
    "script-src 'self' https://cdn.tailwindcss.com https://cdn.jsdelivr.net https://cdnjs.cloudflare.com " + " ".join(hashes),
    "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com https://cdnjs.cloudflare.com",
    "font-src 'self' https://fonts.gstatic.com https://cdnjs.cloudflare.com",
    "img-src 'self' data: blob: https:",
    "connect-src 'self'",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
    "frame-src 'none'",
])
html = html.replace("__CSP__", csp)
open(dst, "w", encoding="utf-8").write(html)
print(f"{len(inline)} scripts internes, {html.count(chr(10))} lignes")
