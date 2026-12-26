#!/usr/bin/env python3
# Onderdeel van Nis Content Team en Ads. Eigendom van Nis, zie GEBRUIKSVOORWAARDEN.md.
"""Maakt video's uit een knipplan, zonder montage-app.

python3 hulpmiddelen/monteren.py KNIPPLAN.json UITMAP

Het knipplan:
{"opname": "pad/naar/opname.mp4", "vorm": "staand" of "origineel",
 "kleur": "#FFFFFF", "vlak": "#111111", "lettertype": "pad/naar/letter.ttf" (mag weg),
 "ondertitels": "pad/naar/woorden.json" (mag weg),
 "clips": [{"naam": "clip-1", "titel": "...", "waarom": "...", "opening": "tekst in beeld" (mag weg),
            "kader": 0.5, "stukken": [[12.4, 20.1], [23.0, 31.5]]}]}
Tijden zijn seconden in de opname. "kader" is de plek van de persoon van links (0) naar rechts (1).
Paden mogen gelden vanaf de map van het knipplan. De opname zelf wordt nooit aangepast.
"""
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

def draai(*c): return subprocess.run([str(x) for x in c], check=True, capture_output=True, text=True).stdout

def info(f):
    d = json.loads(draai("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", f))
    return float(d["format"]["duration"]), {s["codec_type"] for s in d["streams"]}, next((s for s in d["streams"] if s["codec_type"] == "video"), None)

def letter(pad, maat):
    from PIL import ImageFont
    for k in [pad, "/System/Library/Fonts/Supplemental/Arial Bold.ttf", "C:/Windows/Fonts/arialbd.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        if k and Path(k).is_file(): return ImageFont.truetype(str(k), maat)
    sys.exit("Geen lettertype gevonden. Zet een pad bij 'lettertype' in het knipplan.")

def tekstbeeld(doel, b, h, vlakken):
    """vlakken: lijst van (tekst, midden op hoogte 0-1, maat, letterkleur, vlakkleur)"""
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (b, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for tekst, y, maat, kleur, vlak, pad in vlakken:
        f = letter(pad, maat); regels, regel = [], ""
        for w in tekst.split():
            if regel and d.textlength(regel + " " + w, font=f) > b * .76: regels.append(regel); regel = w
            else: regel = (regel + " " + w).strip()
        regels.append(regel); rh = int(maat * 1.25); m = int(maat * .4)
        br = max(d.textlength(r, font=f) for r in regels); top = int(h * y - rh * len(regels) / 2)
        d.rounded_rectangle([(b - br) / 2 - m, top - m, (b + br) / 2 + m, top + rh * len(regels) + m], m, fill=vlak)
        for i, r in enumerate(regels): d.text((b / 2, top + rh * i + rh / 2), r, font=f, fill=kleur, anchor="mm")
    im.save(doel)

def tekstlaag(t, b, h, duur, ondertitels, opening, plan):
    """Zet alle teksten om in één doorzichtige laag die met de video meeloopt."""
    maat = int(min(b, h) * .052); k, v, l = plan.get("kleur", "#FFFFFF"), plan.get("vlak", "#111111"), plan.get("lettertype")
    open_tot = min(3.0, duur) if opening else 0
    grens = sorted({0.0, duur, open_tot} | {x for o in ondertitels for x in (o["start"], o["eind"])})
    regels = ["ffconcat version 1.0"]
    for i, (s, e) in enumerate(zip(grens, grens[1:])):
        if e - s < .001: continue
        nu = [o["tekst"] for o in ondertitels if o["start"] <= s + .0005 < o["eind"]]
        vl = ([(opening, .22, int(maat * 1.15), v, k, l)] if s < open_tot else []) + ([(nu[-1], .70, maat, k, v, l)] if nu else [])
        tekstbeeld(t / f"laag{i:05d}.png", b, h, vl)
        regels += [f"file laag{i:05d}.png", f"duration {e - s:.4f}"]; laatste = f"file laag{i:05d}.png"
    (t / "laag.txt").write_text("\n".join(regels + [laatste]) + "\n")
    return t / "laag.txt"

def maak(clip, plan, basis, uit, bron, lengte, soorten, onder):
    naam = clip["naam"]
    n = 1
    while (uit / f"{naam}-v{n}.mp4").exists(): n += 1
    doel = uit / f"{naam}-v{n}.mp4"
    _, _, vs = info(bron)
    if plan.get("vorm", "staand") == "staand":
        kader = min(1, max(0, float(clip.get("kader", .5)))); b, h = 1080, 1920
        beeld = f"scale={b}:{h}:force_original_aspect_ratio=increase,crop={b}:{h}:'max(0,min(iw-ow,iw*{kader}-ow/2))':(ih-oh)/2"
    else:
        b, h = int(vs["width"]), int(vs["height"])
        if any(abs(int(x.get("rotation", 0))) % 180 == 90 for x in vs.get("side_data_list", [])): b, h = h, b
        b, h = b // 2 * 2, h // 2 * 2; beeld = f"scale={b}:{h}"
    cmd = ["ffmpeg", "-v", "error"]; fl = []; koppel = ""; geluid = "audio" in soorten; verschoven = []; op = 0.0
    for i, (s, e) in enumerate(clip["stukken"]):
        cmd += ["-ss", s, "-t", round(e - s, 4), "-i", bron]
        fl.append(f"[{i}:v:0]{beeld},setsar=1,fps=30,format=yuv420p[v{i}]"); koppel += f"[v{i}]"
        if geluid:
            fl.append(f"[{i}:a:0]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.015,afade=t=out:st={max(0, e - s - .015):.4f}:d=0.015[a{i}]"); koppel += f"[a{i}]"
        for o in onder:
            if o["eind"] > s and o["start"] < e:
                verschoven.append({"start": round(op + max(0, o["start"] - s), 3), "eind": round(op + min(e, o["eind"]) - s, 3), "tekst": o["tekst"]})
        op += e - s
    k = len(clip["stukken"])
    fl.append(f"{koppel}concat=n={k}:v=1:a={int(geluid)}[bv]" + ("[ba]" if geluid else ""))
    with tempfile.TemporaryDirectory() as tm:
        t = Path(tm); klaar = "[bv]"
        if verschoven or clip.get("opening"):
            cmd += ["-f", "concat", "-safe", "0", "-i", tekstlaag(t, b, h, op, verschoven, clip.get("opening"), plan)]
            fl.append(f"[{k}:v]fps=30,format=rgba[laag];[bv][laag]overlay=0:0:eof_action=pass,format=yuv420p[uitv]"); klaar = "[uitv]"
        if geluid: fl.append("[ba]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[uita]")
        cmd += ["-filter_complex", ";".join(fl), "-map", klaar] + (["-map", "[uita]", "-c:a", "aac", "-b:a", "192k"] if geluid else [])
        cmd += ["-t", round(op, 3), "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-movflags", "+faststart", doel]
        draai(*cmd)
    draai("ffmpeg", "-v", "error", "-y", "-i", doel, "-vf", f"fps={9 / op:.5f},scale=270:-2,tile=5x2", "-frames:v", "1", uit / f"{naam}-v{n}-beelden.jpg")
    return {"naam": f"{naam}-v{n}", "titel": clip.get("titel", naam), "waarom": clip.get("waarom", ""), "bestand": doel.name,
            "duur": round(info(doel)[0], 1), "stukken": clip["stukken"], "tekst": " ".join(o["tekst"] for o in verschoven)}

def main():
    if len(sys.argv) != 3: sys.exit(__doc__)
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"): sys.exit("ffmpeg staat niet op deze computer. Vraag de eigenaar of je het mag installeren.")
    pp, uit = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(); plan = json.loads(pp.read_text(encoding="utf-8")); basis = pp.parent
    pad = lambda x: (basis / x).resolve()
    bron = pad(plan["opname"]); onder = json.loads(pad(plan["ondertitels"]).read_text(encoding="utf-8")) if plan.get("ondertitels") else []
    if plan.get("lettertype"): plan["lettertype"] = str(pad(plan["lettertype"]))
    if onder or any(c.get("opening") for c in plan["clips"]):
        try: import PIL  # noqa: F401
        except ImportError: sys.exit("Voor tekst in beeld is Pillow nodig. Vraag de eigenaar of je het mag installeren.")
    if not bron.is_file(): sys.exit(f"Opname niet gevonden: {bron}")
    lengte, soorten, _ = info(bron)
    for c in plan["clips"]:
        if not re.fullmatch(r"[A-Za-z0-9_-]+", c["naam"]): sys.exit(f"Gebruik alleen letters, cijfers en streepjes in de naam: {c['naam']}")
        if not c.get("stukken"): sys.exit(f"{c['naam']}: er zijn geen stukken gekozen.")
        for s, e in c["stukken"]:
            if not 0 <= s < e <= lengte + .1: sys.exit(f"{c['naam']}: {s} tot {e} valt buiten de opname van {lengte:.1f} seconden.")
    uit.mkdir(parents=True, exist_ok=True)
    lijst = uit / "clips.json"; oud = json.loads(lijst.read_text(encoding="utf-8")) if lijst.exists() else []
    for c in plan["clips"]:
        try: r = maak(c, plan, basis, uit, bron, lengte, soorten, onder)
        except subprocess.CalledProcessError as f: sys.exit(f"Monteren van {c['naam']} lukte niet:\n{f.stderr[-1500:]}")
        oud.append(r); lijst.write_text(json.dumps(oud, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"Klaar: {uit / r['bestand']} ({r['duur']} seconden)")

if __name__ == "__main__": main()
