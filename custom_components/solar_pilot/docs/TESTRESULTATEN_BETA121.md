# SolarPilot beta.121 — brongebonden test- en releaseverslag

Datum: **23 december 2026**. Bouwbasis: gepubliceerde beta.120, commit `0fac273c7135b6a8854383b282d94017ce5e3045`. Dit is alleen herkomstbewijs; beta.120-resultaten worden niet als beta.121-testbewijs hergebruikt.

## Nieuwe regressiedekking

- De exact gepinde publieke testdependency `aioaquarea-ng==1.7.0` wordt in een geïsoleerd proces geladen. De uitvoerbare statusparser, LIVE/CACHED-betekenis, clientoverlay, 60-seconden-TTL, pending- en unconfirmed-paden en gedeelde commandostatus moeten het beoordeelde capabilitycontract vormen. Een alleen passend versienummer is onvoldoende.
- Fictieve providerobjecten bewijzen dat een lege commandostatus gewone read-only LIVE-weergave toelaat, terwijl een geslaagd pending commando en een mislukt/onzeker commando beide fail-closed blijven. De test verstuurt geen API-, Home Assistant- of Panasonic-opdracht.
- Echte Chromium-regressies met uitsluitend fictieve gegevens bewijzen dat een vervangen foutformulier tijdens de nog lopende aanvraag niet kort klikbaar wordt, dat elke snelle herhaalpoging na vrijgave precies één payload verzendt en dat conceptwaarden, focus en cursorselectie behouden blijven.
- De bestaande identiteit-, registry-, coordinator-, waarde-, oorspronkelijke tijd-, CACHED-, migratie-, periode- en actuatorgrensregressies blijven onderdeel van de volledige suite.

## Lokale controles

De definitieve volledige lokale suite op Python 3.12.16 is geslaagd: **9626 tests, 0 mislukt, 509,02 seconden**. De gerichte Aquarea-/commandostatusset is afzonderlijk geslaagd met **119 tests in 2,69 seconden**. Pytest meldde alleen de bekende externe AnyIO-deprecationwaarschuwing; er was geen SolarPilot-testfout.

Daarnaast zijn actuele uitleg en optiehulp, overdracht, openbare repository/privacy, SG-opdrachtgrens, Python- en JavaScript-syntax, upstreamcheckpoint en releasepakketstructuur lokaal gecontroleerd. De PowerShell-audit en platformdiensten die lokaal ontbreken blijven verplichte GitHub-gates.

## Publicatievoorwaarden

Alle vijf Validate-gates moeten op de exacte PR-head slagen: repository/volledige suite, HACS, Hassfest, Chromium met fictieve gegevens en echte Home Assistant-startup/reload/unload. Pas daarna mag de gecontroleerde PR worden samengevoegd. Main herhaalt dezelfde gates vóór het maken van de annotated tag en prerelease.

De HACS-ZIP, lokale ZIP, dit verslag en de installatie-/rollbackuitleg worden vóór upload en na terugdownload tegen de exacte tagcommit gecontroleerd. Geen oude tag of asset wordt verplaatst of overschreven. Dit verslag voorspelt geen workflowuitslag en claimt geen lokale installatie of fysieke warmtepompproef.
