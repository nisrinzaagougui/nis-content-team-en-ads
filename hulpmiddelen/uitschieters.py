#!/usr/bin/env python3
# Onderdeel van Nis Content Team en Ads. Eigendom van Nis, zie GEBRUIKSVOORWAARDEN.md.
"""Laat zien welke posts het veel beter deden dan gewoon is voor hetzelfde account.

python3 hulpmiddelen/uitschieters.py posts.json [uitschieters.md]
Score = cijfer van de post gedeeld door het middelste cijfer van de andere posts
van hetzelfde account in dezelfde vorm. Vanaf 5 andere posts met een cijfer.
"""
import json, sys
from collections import defaultdict
from pathlib import Path
from statistics import median

VELD = {"account": ["ownerUsername", "username", "account", "authorMeta.name", "channelName"],
        "link": ["url", "webVideoUrl", "link"], "datum": ["timestamp", "createTimeISO", "date", "datum"],
        "vorm": ["productType", "type", "vorm"], "tekst": ["caption", "text", "title", "tekst"],
        "weergaven": ["videoPlayCount", "videoViewCount", "playCount", "viewCount", "weergaven"],
        "likes": ["likesCount", "diggCount", "likes"], "reacties": ["commentsCount", "commentCount", "reacties"]}

def pak(p, soort):
    for naam in VELD[soort]:
        w = p
        for deel in naam.split("."): w = w.get(deel) if isinstance(w, dict) else None
        if w not in (None, ""): return w

def getal(w): return w if isinstance(w, (int, float)) and not isinstance(w, bool) and w >= 0 else None

def main():
    if len(sys.argv) not in (2, 3): sys.exit(__doc__)
    ruw = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    if not isinstance(ruw, list): sys.exit("Ik verwacht een lijst met posts.")
    groepen, gezien, over = defaultdict(list), set(), 0
    for p in ruw:
        acc, link = pak(p, "account"), pak(p, "link")
        if not acc or not link or link in gezien: over += 1; continue
        gezien.add(link); v = getal(pak(p, "weergaven")); l, r = getal(pak(p, "likes")), getal(pak(p, "reacties"))
        if v: cijfer, soort = v, "weergaven"
        elif l is not None: cijfer, soort = l + (r or 0), "likes en reacties"
        else: over += 1; continue
        groepen[(str(acc), str(pak(p, "vorm") or "onbekend"), soort)].append((cijfer, link, str(pak(p, "datum") or "")[:10], " ".join(str(pak(p, "tekst") or "").split())[:90]))
    rijen, weinig = [], []
    for (acc, vorm, soort), ps in groepen.items():
        if len(ps) < 6: weinig.append(f"{acc}, {vorm}: {len(ps)} posts"); continue
        for i, (c, link, dag, tekst) in enumerate(ps):
            m = median(x[0] for j, x in enumerate(ps) if j != i)
            if m > 0: rijen.append((c / m, acc, vorm, soort, c, link, dag, tekst))
    rijen.sort(reverse=True); sterk = [r for r in rijen if r[0] >= 3]
    schoon = lambda t: t.replace("|", "/")
    uit = ["# Uitschieters", "", f"Vergeleken: {len(rijen)} posts. Overgeslagen (dubbel of zonder gegevens): {over}.", ""]
    if sterk:
        uit += ["| Score | Account | Vorm | Cijfer | Datum | Begin van de tekst | Link |", "|---|---|---|---|---|---|---|"]
        uit += [f"| {s:.1f} | {schoon(a)} | {schoon(v)} | {c:.0f} {so} | {d} | {schoon(t)} | {l} |" for s, a, v, so, c, l, d, t in sterk]
    else: uit.append("Geen post haalde minstens drie keer het gewone cijfer.")
    if weinig: uit += ["", "Te weinig posts voor een score: " + "; ".join(weinig) + "."]
    tekst = "\n".join(uit) + "\n"
    if len(sys.argv) == 3:
        doel = Path(sys.argv[2])
        if doel.exists(): sys.exit(f"{doel} bestaat al, ik overschrijf niets.")
        doel.write_text(tekst, encoding="utf-8"); print(f"Klaar: {doel}")
    else: print(tekst)

if __name__ == "__main__": main()
