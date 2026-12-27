---
name: niche-onderzoeken
description: "Haalt met Apify openbare posts en reacties uit de eigen niche op, zoekt wat er echt uitspringt en vindt nieuwe accounts om van te leren. Gebruik dit bij 'onderzoek mijn niche' of 'wat werkt er in mijn markt'."
---

> Onderdeel van Nis Content Team en Ads. Eigendom van Nis, te gebruiken volgens GEBRUIKSVOORWAARDEN.md.

# Niche onderzoeken

Kijk in `bedrijf/instellingen.md` of Apify gekoppeld is. 
- **Ja:** ga verder met stap 1.
- **Nog niet gevraagd:** leg in twee zinnen uit wat het oplevert en dat het geld kan kosten, en vraag of de eigenaar dit wil. Noteer het antwoord.
- **Nee:** gebruik `voorbeeld-onderzoeken` en `klantonderzoek-doen`. Vraag er niet steeds opnieuw naar.

## 1. De vraag en de niche
1. Schrijf op wat je wilt weten. Bijvoorbeeld: welke openingen werken bij deze klant, of welke vragen blijven terugkomen?
2. Haal uit `klant.md` en `aanbod.md` woorden waarmee de klant zelf zoekt. Verzin geen niche. Is die onduidelijk, vraag het dan.
3. Maak een lijst van accounts: aanbieders met dezelfde klant, makers die over het probleem praten, en accounts die de klant zelf volgt. Begin met wat in `instellingen.md` staat.
4. Zoek nieuwe accounts via zoekwoorden en onderwerpen. Kijk per account of het echt dezelfde klant aanspreekt. Leg nieuwe namen voor voordat je ze toevoegt.

## 2. Eerst de kosten
1. Kijk in `werk/onderzoek/niche/` wat er al is opgehaald. Is het nog recent, gebruik dat dan.
2. Kies in Apify een hulpmiddel dat bij het kanaal past. Lees de actuele uitleg, invoer en prijs.
3. Zeg in één zin wat je ophaalt en wat het ongeveer kost: "Ik haal van 5 accounts de laatste 20 posts op. Dat kost ongeveer [bedrag]. Mag dat?"
4. Wacht op een ja. Blijf binnen het maandbedrag in `instellingen.md`. Stel waar het kan een hoogste aantal of bedrag in.
5. Begin met één account. Klopt de uitkomst, haal dan de rest op.

## 3. Wat springt eruit
Bewaar de opgehaalde lijst als `posts.json` in `werk/onderzoek/niche/JJJJ-MM-DD-onderwerp/` en gebruik `hulpmiddelen/uitschieters.py`. Dat vergelijkt elke post met wat bij hetzelfde account en dezelfde vorm gewoon is. Zo wint een groot account niet vanzelf.

- Een post die minstens drie keer zoveel haalt als gewoon is het bekijken waard.
- Zijn er te weinig posts om te vergelijken, dan geeft het hulpmiddel geen score. Verzin er geen.
- Een hoge score zegt niet waarom iets werkt. Een winactie, betaalde promotie of groot nieuws kan het ook verklaren.

Bekijk de sterkste posts echt en ontleed ze met `stuk-ontleden`. Neem de opbouw mee, nooit de tekst of het beeld.

## 4. Wat zegt de klant
Haal alleen reacties op bij posts die over het probleem van de klant gaan. Volg daarna `klantonderzoek-doen`. Bewaar letterlijke zinnen met de link naar de post, zonder namen of gebruikersnamen. Verwijder na een ja het ruwe bestand met reacties als de zinnen eruit zijn.

## 5. Opleveren
Schrijf `overzicht.md` in dezelfde map:
- wat er bekeken is, van welke periode, en wat het echt kostte;
- de sterkste posts met link, vorm, score, opening en opbouw;
- wat bij meerdere accounts terugkomt;
- welke vragen van klanten nog weinig goed beantwoord worden;
- drie onderwerpen voor het volgende weekplan, elk met bron en klantzin.

Zet de sterkste posts daarna meteen op het bord met `vondsten-bewaren`. Vraag daar niet eerst naar.

## Grenzen
- Alleen openbare informatie. Geen besloten accounts of groepen.
- Maak geen lijsten van personen om te benaderen.
- Houd je aan de regels van het platform en van Apify.
- Vraag nooit om de sleutel van Apify in het gesprek. De eigenaar koppelt het account zelf.
