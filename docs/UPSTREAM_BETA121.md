# Upstreambroncontrole voor beta.121

## Vastgepinde publieke stand — 23 december 2026

| Bron | Defaultbranch en gepubliceerde stabiele release | Werkelijk gecontroleerde betekenis |
|---|---|---|
| [wpatrik14/home-assistant-aquarea](https://github.com/wpatrik14/home-assistant-aquarea) | `main` en [v2.1.0](https://github.com/wpatrik14/home-assistant-aquarea/releases/tag/v2.1.0) op `6c207f6ae2d8295961e5487fb9a91b0724faa5d5`; release gepubliceerd **21 december 2026 22:18:18 UTC** | Een lege apparatenlijst wordt opnieuw geprobeerd, klimaatbediening beperkt zich tot de zone, de coordinator gebruikt één statusrequest, maandverbruik bewaart bij fetchfout zijn vorige maand en lifetime-energie herstelt native kWh. Het manifest vereist `aioaquarea-ng>=1.7.0`. |
| [wpatrik14/aioaquarea](https://github.com/wpatrik14/aioaquarea) | `main` en [v1.7.0](https://github.com/wpatrik14/aioaquarea/releases/tag/v1.7.0) op `bc8ad9d7fbf6aeef9356deb7a5382be77ed942ad`; release gepubliceerd **21 december 2026 21:57:53 UTC** | Per-request timeouts, vers-tokenherstel, niet-lege apparaatcache en geserialiseerde commandostatus. De bestaande statusparser, `operation_status`, `current_action` en LIVE/CACHED-typen blijven inhoudelijk gelijk. |

Beide releasetags wijzen rechtstreeks naar de genoemde commits en zijn niet draft/prerelease. De actuele defaultbranches bevatten geen latere commit. Aquarea-commit `da47a210b1ff107a77e4fc6e2952522994afe55f` bevat de productiecorrecties; `6c207f6ae2d8295961e5487fb9a91b0724faa5d5` is de daaropvolgende versiepublicatie. De SDK-wijziging is via gemergde PR 28 gepubliceerd. Beide repositories hebben bij deze controle geen open pull request. Aquarea-issue 194 is op 20 december zonder reproduceerbare gegevens of broncorrectie gesloten als niet gepland; zij levert geen installeerbare wijziging.

De tussenstand Aquarea v2.0.2 voegde native temperatuurattributen en diagnose toe, zonder SolarPilot-taakcontract te wijzigen. Beta.121 beoordeelt de volledige diff vanaf het publieke beta.120-checkpoint, zodat die tussenrelease niet als ongecontroleerde stap wordt overgeslagen.

## Nieuwe commandostatus en SolarPilot-impact

SDK v1.7.0 houdt geaccepteerde commandodoelen maximaal **60 seconden** als pending toestand. Wanneer de cloud nog de waarde vóór het commando teruggeeft, schrijft `DeviceCommandState.observe()` het commandodoel in de geretourneerde getypeerde status. Een mislukte, onderbroken of alleen verwachte opdracht wordt afzonderlijk als unconfirmed bewaard. `command_unconfirmed()` dekt alleen dat tweede geval; een geslaagd pending commando bleef daardoor voor beta.120 niet herkenbaar als niet-fysiek.

SolarPilot verstuurt geen native Aquarea-commando, maar een andere Home Assistant-automatisering of gebruiker kan dat wel. Beta.121 controleert daarom de werkelijk geladen uitvoerbare commandostatussemantiek, de 60-seconden-TTL, de gedeelde clientstatus en beide pending/unconfirmed-verzamelingen. Zolang één daarvan actief is, wordt de Aquarea-generatie niet als fysieke LIVE-waarneming gebruikt. Een volgende bevestigde LIVE-generatie kan opnieuw het bestaande read-only bewijs opbouwen. Een versie wordt niet alleen op nummer toegelaten of geweigerd: de gepinde v1.7.0-wheel is in de regressies als capability geladen en gecontroleerd.

## Gepubliceerd, gemergd en werkelijk geïnstalleerd

De genoemde wijzigingen zijn gemergd op de defaultbranches én in stabiele releases gepubliceerd. Dat bewijst niet dat v2.1.0 of v1.7.0 op een woninginstallatie staat. Aquarea declareert een ondergrens en kan lokaal een andere compatibele SDK-resolutie gebruiken. SolarPilot leest voor diagnose uitsluitend vaste lokaal geladen manifest-/pakketmetadata en toetst de geladen codebetekenis; het installeert of vervangt Aquarea of de SDK niet.

Open of ongepubliceerde voorstellen blijven onderzoeksbewijs. Deze verwerking voegt geen dependency aan de SolarPilot-integratie toe, monkeypatcht geen provider, bindt geen sensor en voert geen extra poll uit. Panasonic blijft SG-only via de bestaande afzonderlijke uitgang; overige Panasonic-entiteiten en Wallbox blijven read-only, AEG blijft start-only. De 600 W/300 s-grens en minimale SG-aanvraag van 1200 s blijven los van deze broncontrole en ongewijzigd.

Publieke controle en fictieve regressies zijn geen live fysieke proef, automatische Home Assistant-installatie of garantie voor toekomstige nog onbekende upstreamwijzigingen.
