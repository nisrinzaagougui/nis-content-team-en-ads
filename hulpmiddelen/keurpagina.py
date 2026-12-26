#!/usr/bin/env python3
# Onderdeel van Nis Content Team en Ads. Eigendom van Nis, zie GEBRUIKSVOORWAARDEN.md.
"""Maakt een pagina om clips te bekijken en goed of af te keuren.

python3 hulpmiddelen/keurpagina.py MAP   (de map met clips.json en de video's)
"""
import json, sys
from pathlib import Path

def main():
    if len(sys.argv) != 2: sys.exit(__doc__)
    m = Path(sys.argv[1]).resolve(); bron = m / "clips.json"
    if not bron.is_file(): sys.exit(f"Geen clips.json in {m}")
    clips = json.loads(bron.read_text(encoding="utf-8"))
    # Alleen de nieuwste versie van elke clip tonen.
    clips = list({c["naam"].rsplit("-v", 1)[0]: c for c in clips}.values())
    weg = [c["bestand"] for c in clips if not (m / c["bestand"]).is_file()]
    if weg: sys.exit("Deze video's ontbreken: " + ", ".join(weg))
    data = json.dumps({"map": m.name, "clips": clips}, ensure_ascii=False).replace("<", "\\u003c")
    sjabloon = Path(__file__).with_name("keurpagina.html").read_text(encoding="utf-8")
    (m / "keuren.html").write_text(sjabloon.replace("/*GEGEVENS*/null", data), encoding="utf-8")
    print(f"Open deze pagina: {m / 'keuren.html'}")

if __name__ == "__main__": main()
