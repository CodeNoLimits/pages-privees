#!/usr/bin/env python3
"""Copie un site statique en chiffrant chaque page HTML (AES-GCM, clé PBKDF2 du mot de passe).
Usage : python3 chiffrer_pages.py <source> <sortie> <NOM_SECRET_DN>
Chaque .html devient une petite page qui demande le mot de passe puis affiche la page d'origine.
Les images et autres fichiers sont copiés tels quels (non sensibles)."""
import base64, json, os, shutil, subprocess, sys
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

src, out, name = sys.argv[1:4]
ITER = 310000
pw = subprocess.run(["dn-secret", name], capture_output=True, text=True).stdout.strip()
assert len(pw) >= 12, f"mot de passe absent du Trousseau ({name})"
b64 = lambda b: base64.b64encode(b).decode()
LOADER = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "loader.html"), encoding="utf-8").read()
n = 0
for dp, _, files in os.walk(src):
    for f in files:
        s = os.path.join(dp, f); d = os.path.join(out, os.path.relpath(s, src))
        os.makedirs(os.path.dirname(d), exist_ok=True)
        if not f.endswith(".html"):
            shutil.copy2(s, d); continue
        payload = open(s, "rb").read(); salt, iv = os.urandom(16), os.urandom(12)
        key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(pw.encode())
        ct = AESGCM(key).encrypt(iv, payload, None)
        assert AESGCM(key).decrypt(iv, ct, None) == payload  # auto-contrôle
        blob = json.dumps({"iter": ITER, "salt": b64(salt), "iv": b64(iv), "ct": b64(ct)})
        open(d, "w", encoding="utf-8").write(LOADER.replace("__BLOB__", blob)); n += 1
print(f"{n} page(s) chiffrée(s) dans {out}")
