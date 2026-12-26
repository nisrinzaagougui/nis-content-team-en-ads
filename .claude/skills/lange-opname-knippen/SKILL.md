---
name: lange-opname-knippen
description: "Zoekt in een podcast, call, webinar of lange video de stukken die los sterk zijn en knipt de gekozen stukken. Gebruik dit bij 'haal clips uit deze opname'."
---

> Onderdeel van Nis Content Team en Ads. Eigendom van Nis, te gebruiken volgens GEBRUIKSVOORWAARDEN.md.

# Lange opname knippen

1. Vraag wie er in de opname te horen is en of iedereen akkoord is met gebruik. Zonder akkoord gebruik je alleen de eigenaar.
2. Laat de opname uitschrijven met `opname-uitschrijven`.
3. Zoek stukken met één afgerond punt. Iemand die de rest niet zag, moet het kunnen volgen.
4. Toets elk stuk: is de eerste zin sterk, herkent de klant uit `klant.md` zich erin, en is het punt af? Is een van de drie nee, laat het stuk dan weg.
5. Toon een lijst met nummer, begintijd, eindtijd, eerste zin, waar het over gaat en waarom het werkt. Vind je er maar twee, lever er dan twee.
6. Knip pas nadat de eigenaar nummers heeft gekozen. Zet geen losse zinnen zo achter elkaar dat iemand iets anders lijkt te zeggen.
7. Maak elk gekozen stuk af met `video-monteren`. Is er geen montage-app, gebruik dan `hulpmiddelen/monteren.py`.
8. Maak met `hulpmiddelen/keurpagina.py` een pagina waarop de eigenaar elke clip bekijkt, goedkeurt of afkeurt en een notitie schrijft. Geef de link naar `keuren.html`.
9. De eigenaar plakt de keuze in het gesprek. Verwerk elke notitie in een nieuwe versie en maak de pagina opnieuw. Goedgekeurde clips gaan naar de Contentmanager voor de keuring.

Zegt een klant iets moois over het aanbod, zet dat dan apart. Het mag pas in `bewijs.md` na toestemming van die klant.

Bewaar de lijst in `werk/opnames/JJJJ-MM-DD-onderwerp/`.
