# SolarPilot beta.121 installeren, upgraden en terugrollen

## Waarom deze release

Beta.121 voorkomt dat een recent door Aquarea geaccepteerd, mislukt of onderbroken commando tijdelijk als fysiek gemeten Panasonic-toestand wordt gebruikt. De upstream-SDK v1.7.0 kan zo'n doel maximaal zestig seconden over een achterlopende cloudpoll leggen. SolarPilot zelf verstuurt geen native Aquarea-commando; ook opdrachten van een andere Home Assistant-automatisering of gebruiker moeten echter van meetbewijs gescheiden blijven.

De update leest alleen de reeds geladen providerstatus. Zij installeert of vervangt Aquarea en `aioaquarea-ng` niet, bindt geen entiteit, voegt geen poll toe en verandert geen apparaatinstelling. Zij voorkomt tevens dat een snelle tweede klik in een door Home Assistant afgewezen instellingenformulier stil verloren gaat: het vervangende formulier blijft uitgeschakeld tot de vorige aanvraag volledig klaar is en behoudt het lokale concept.

## Voorbereiding en upgrade

1. Maak een volledige privé Home Assistant-back-up, inclusief configuratie, `.storage`, SolarPilot-opslag en HACS-status. Plaats die back-up niet op GitHub.
2. Noteer de geïnstalleerde SolarPilot-versie en bewaar de gecontroleerde beta.120-release als rollbackbasis.
3. Werk via HACS bij naar exact **1.0.0-beta.121** nadat de release en alle vijf CI-gates groen zijn. Bij een lokale installatie vervang je uitsluitend `custom_components/solar_pilot` door het beta.121-localpakket; behoud `userfiles` en alle Home Assistant-opslag.
4. Herstart Home Assistant volledig. Herlaad daarna de browserpagina volledig of sluit de app en open haar opnieuw.
5. Controleer onder **Instellingen & controle** dat backend en kaart beide `1.0.0-beta.121` melden. Een gedownloade ZIP of alleen een integratieherlading bewijst niet dat de nieuwe backend en kaart geladen zijn.

Er is geen nieuwe YAML, entiteitsbinding of Aquarea-keuze nodig. Installeer Aquarea v2.1.0 of SDK v1.7.0 niet alleen voor SolarPilot. De publieke bronreview bewijst niet wat lokaal geïnstalleerd is; SolarPilot controleert de werkelijk geladen capability.

## Controle na upgrade

- Bestaande instellingen, modellen, historie, oorspronkelijke rapporttijden en onbekende waarden blijven behouden.
- Panasonic blijft alleen via het bestaande SG-contact bedienbaar; overige Panasonic-entiteiten blijven read-only. Wallbox blijft read-only en AEG start-only.
- De 600 W gedurende 300 s en minimale SG-aanvraag van 1200 s blijven afzonderlijke bestaande grenzen.
- Wanneer kort na een Aquarea-opdracht geen fysieke bronbevestiging bestaat, mag de warmtepomptaak tijdelijk onbekend worden met uitleg over een pending commandostatus. Na een nieuwe bevestigde LIVE-poll kan de gewone taakweergave terugkeren.
- Een publieke release, een geladen versienummer of `command_unconfirmed=false` alleen is geen fysiek bewijs.
- Na een veldfout blijven de ingevulde waarden, focus en tekstselectie staan; **Verder** of **Wijzigingen opslaan** wordt pas opnieuw actief wanneer de vorige aanvraag werkelijk is afgerond.

Deze softwarecontrole claimt geen live toegang tot Home Assistant, ontvangst van lokale meldingen, automatische installatie of fysieke warmtepompreactie.

## Rollback naar beta.120

Pauzeer SolarPilot, laat beschermde cycli veilig afwerken en herstel daarna de onveranderlijke beta.120-release of de volledige privéback-up. Herstart Home Assistant volledig en herlaad browser/app. Controleer backend-/kaartversie, bronkwaliteit, eigendom, SG-contact en apparaatgrenzen.

Beta.120 kent de gepubliceerde v1.7.0-commandostatus niet. Na rollback kan een andere Aquarea-bediening daarom maximaal ongeveer zestig seconden als LIVE-toestand zichtbaar worden zolang de cloud nog achterloopt. Gebruik in die periode geen native taakweergave als fysieke bevestiging. Rollback verandert Aquarea of zijn SDK niet en mag geen opslag, instellingen, modellen of historie wissen.

Verplaats geen oude tag en overschrijf geen beta.120-assets. Bij twijfel: laat de read-only taak onbekend, houd Panasonic onder de bestaande eigen regeling en herstel de gecontroleerde volledige back-up.
