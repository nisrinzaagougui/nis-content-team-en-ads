#!/usr/bin/env python3
# Onderdeel van Nis Content Team en Ads. Eigendom van Nis, zie GEBRUIKSVOORWAARDEN.md.
"""Schrijft een opname uit op deze computer, met tijden.

python3 hulpmiddelen/uitschrijven.py OPNAME MAP --model MODEL.bin [--taal nl]
Maakt in MAP: woorden.json (start, eind, tekst) en tekst.md
"""
import argparse, json, shutil, subprocess, sys, tempfile
from pathlib import Path

def tijd(s):
    m, s = divmod(float(s), 60)
    return f"{int(m):02d}:{s:04.1f}"

def main():
    p = argparse.ArgumentParser()
    p.add_argument("opname", type=Path); p.add_argument("map", type=Path)
    p.add_argument("--model", type=Path, required=True); p.add_argument("--taal", default="nl")
    a = p.parse_args()
    for prog in ("ffmpeg", "whisper-cli"):
        if not shutil.which(prog): sys.exit(f"{prog} staat niet op deze computer. Vraag de eigenaar of je het mag installeren.")
    if not a.opname.is_file(): sys.exit(f"Opname niet gevonden: {a.opname}")
    if not a.model.is_file(): sys.exit("Spraakmodel niet gevonden. Vraag de eigenaar eerst of je er een mag downloaden.")
    doel = a.map / "tekst.md"
    if doel.exists(): sys.exit(f"{doel} bestaat al. Kies een andere map, ik overschrijf niets.")
    a.map.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        wav, uit = Path(t) / "geluid.wav", Path(t) / "uit"
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(a.opname), "-vn", "-ac", "1", "-ar", "16000", str(wav)], check=True)
        subprocess.run(["whisper-cli", "-m", str(a.model), "-l", a.taal, "-f", str(wav), "-ml", "32", "-sow", "-oj", "-of", str(uit)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        data = json.loads(uit.with_suffix(".json").read_text(encoding="utf-8", errors="replace"))
    regels = [{"start": r["offsets"]["from"] / 1000, "eind": r["offsets"]["to"] / 1000, "tekst": r["text"].strip()}
              for r in data["transcription"] if r["text"].strip()]
    if not regels: sys.exit("Er is geen spraak gevonden.")
    (a.map / "woorden.json").write_text(json.dumps(regels, ensure_ascii=False, indent=1), encoding="utf-8")
    doel.write_text("# Uitgeschreven opname\n\nDoor de computer gemaakt. Controleer namen en cijfers.\n\n" +
                    "\n".join(f"- {tijd(r['start'])} {r['tekst']}" for r in regels) + "\n", encoding="utf-8")
    print(f"Klaar: {len(regels)} regels in {doel}")

if __name__ == "__main__": main()
