#!/usr/bin/env python3
# Onderdeel van Nis Content Team en Ads. Eigendom van Nis, zie GEBRUIKSVOORWAARDEN.md.
"""Zet goedgekeurde stukken klaar om zelf te plaatsen: een pagina en herinneringen voor de agenda.

python3 hulpmiddelen/plaatspagina.py PLAN.json UITMAP
[{"titel": "...", "kanaal": "Instagram", "wanneer": "2027-01-12 09:00", "caption": "...", "bestand": "pad/vanaf/het/plan.mp4"}]
"""
import html, json, os, sys, uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote

def ics(t): return t.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")

def vouw(r):
    uit, nu = [], ""
    for c in r:
        if len((nu + c).encode()) > 73: uit.append(nu); nu = " "
        nu += c
    return "\r\n".join(uit + [nu])

def main():
    if len(sys.argv) != 3: sys.exit(__doc__)
    pp, uit = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(); stukken = json.loads(pp.read_text(encoding="utf-8"))
    for n in ("plaatsen.html", "herinneringen.ics"):
        if (uit / n).exists(): sys.exit(f"{uit / n} bestaat al. Kies een andere map, ik overschrijf niets.")
    for s in stukken:
        s["dt"] = datetime.strptime(s["wanneer"], "%Y-%m-%d %H:%M"); s["pad"] = (pp.parent / s["bestand"]).resolve()
        if not s["pad"].is_file(): sys.exit(f"Bestand niet gevonden: {s['pad']}")
    uit.mkdir(parents=True, exist_ok=True); stukken.sort(key=lambda s: s["dt"]); e = html.escape
    dag = ["maandag", "dinsdag", "woensdag", "donderdag", "vrijdag", "zaterdag", "zondag"]; blok = ""
    cal = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Nis Content Team en Ads//NL"]; stempel = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    for s in stukken:
        link = e(quote(os.path.relpath(s["pad"], uit).replace(os.sep, "/"))); d = s["dt"]
        beeld = f'<video src="{link}" controls preload="metadata"></video>' if s["pad"].suffix.lower() in (".mp4", ".mov", ".m4v") else f'<img src="{link}" alt="">'
        blok += f'<article>{beeld}<div><h2>{e(s["titel"])}</h2><p>{dag[d.weekday()]} {d:%d-%m-%Y} om {d:%H:%M}, {e(s["kanaal"])}</p><textarea readonly aria-label="Caption">{e(s["caption"])}</textarea><p><button>Kopieer caption</button> <a href="{link}" download>Open het bestand</a></p></div></article>'
        cal += ["BEGIN:VEVENT", f"UID:{uuid.uuid4()}@nis-content-team-en-ads", f"DTSTAMP:{stempel}", f"DTSTART:{d:%Y%m%dT%H%M%S}", f"DTEND:{d + timedelta(minutes=15):%Y%m%dT%H%M%S}",
                f"SUMMARY:{ics('Plaatsen op ' + s['kanaal'] + ': ' + s['titel'])}", f"DESCRIPTION:{ics(s['caption'])}", "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:Tijd om te plaatsen", "TRIGGER:-PT10M", "END:VALARM", "END:VEVENT"]
    (uit / "herinneringen.ics").write_bytes(("\r\n".join(map(vouw, cal + ["END:VCALENDAR"])) + "\r\n").encode("utf-8"))
    sjabloon = Path(__file__).with_name("keurpagina.html").read_text(encoding="utf-8"); stijl = sjabloon.split("<style>")[1].split("</style>")[0]
    (uit / "plaatsen.html").write_text(f'''<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Klaar om te plaatsen</title><style>{stijl}img{{width:100%;border-radius:8px}}textarea{{min-height:170px}}a{{color:inherit}}</style></head><body><main><h1>Klaar om te plaatsen</h1><p class="zacht">Kopieer de caption, open het bestand en plaats het zelf. Vertel je team daarna wat online staat.</p>{blok}</main>
<script>document.querySelectorAll('button').forEach(b=>b.onclick=async()=>{{const t=b.closest('article').querySelector('textarea');try{{await navigator.clipboard.writeText(t.value);b.textContent='Gekopieerd'}}catch(e){{t.focus();t.select();b.textContent='Kopieer de gekozen tekst'}}setTimeout(()=>b.textContent='Kopieer caption',2500)}})</script></body></html>''', encoding="utf-8")
    print(f"Open deze pagina: {uit / 'plaatsen.html'}\nHerinneringen voor de agenda: {uit / 'herinneringen.ics'}")

if __name__ == "__main__": main()
