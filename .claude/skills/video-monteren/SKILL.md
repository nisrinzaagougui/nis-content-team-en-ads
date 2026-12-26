---
name: video-monteren
description: "Zet een opname om in een afgewerkte staande video of een knipplan, met controle op beeld, geluid en tekst."
---

> Onderdeel van Nis Content Team en Ads. Eigendom van Nis, te gebruiken volgens GEBRUIKSVOORWAARDEN.md.

# Video monteren

## 1. Kiezen
Schrijf de opname uit met tijden. Kies per zin de beste poging. Een herhaling of verspreking gaat eruit, meestal blijft de laatste goede poging staan.

## 2. Knippen
Begin op het eerste woord dat ertoe doet. Haal stiltes weg die niets toevoegen, maar laat een bewuste pauze staan. Stop zodra het punt gemaakt is.

## 3. Opbouwen
- Laat aan het begin de persoon zien die praat.
- Zet de opening kort in beeld, op een rustige plek die het gezicht niet bedekt.
- Voeg alleen extra beeld toe als het laat zien wat er gezegd wordt.
- Zet ondertiteling erbij in de huisstijl.
- Laat muziek duidelijk zachter dan de stem.

## Zonder montage-app
Gebruik `hulpmiddelen/monteren.py`. Bovenin het bestand staat hoe het knipplan eruitziet. Het knipt, maakt de video staand, zet de opening en ondertiteling in beeld en maakt het geluid overal even hard.
- Zoek eerst op een stilstaand beeld waar de persoon staat en vul dat in bij `kader`.
- Gebruik kleuren en letters uit `huisstijl.md`.
- Verbeter fouten in `woorden.json` voordat je de ondertiteling gebruikt.
- Bekijk daarna het beeldoverzicht (`-beelden.jpg`) dat bij elke versie wordt gemaakt.
- Muziek, extra beeld en bewegende tekst kan dit hulpmiddel niet toevoegen. Zeg dat erbij als het script daarom vraagt.

Ontbreken `ffmpeg` of Pillow, installeer die dan pas na een ja. Lukt het niet, lever dan een knipplan.

## 4. Drie controles
1. **Beeld:** bekijk losse beelden uit het begin, midden en eind. Is alles scherp en valt er niets buiten beeld?
2. **Geluid:** luister naar elke knip. Is de stem overal goed te verstaan?
3. **Tekst:** leg elk woord in beeld naast wat er gezegd wordt. Let op namen en cijfers. Elk cijfer staat in `bewijs.md`.

Kun je een controle niet zelf doen, schrijf dan op welke en laat de eigenaar die doen.

## Opleveren
Zet in `werk/montage/JJJJ-MM-DD-onderwerp/`:
- de video, of `knipplan.md` met begintijd, eindtijd, tekst in beeld en extra beeld per stuk;
- `uitleg.md` met wat eruit ging, wat gecontroleerd is en wat nog openstaat.
