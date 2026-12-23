# Changelog

## 1.0.0-beta.121 — Aquarea-commandostatus is geen meetbewijs

- Verwerkt Aquarea v2.1.0 en de werkelijk vereiste `aioaquarea-ng` v1.7.0 op hun exacte gepubliceerde tag-/defaultbranchcommits. De SDK houdt geaccepteerde commandodoelen maximaal zestig seconden over een achterlopende cloudpoll en bewaart mislukte/onzekere opdrachten afzonderlijk.
- Herkent de werkelijk geladen uitvoerbare commandostatus als capability, niet als vaste lijst versienummers. Pending en unconfirmed toestanden krijgen geen fysiek LIVE-bronbewijs; na een nieuwe bevestigde live generatie kan de gewone read-only taakweergave terugkeren.
- Pint v1.7.0 uitsluitend als ontwikkel-/regressietestdependency. De SolarPilot-integratie installeert of vervangt Aquarea of zijn SDK niet, monkeypatcht geen provider, bindt geen sensor en voegt geen poll of Panasonic-opdracht toe.
- Houdt een door Home Assistant afgewezen instellingenformulier zichtbaar uitgeschakeld tot die aanvraag volledig is afgerond. Daardoor wordt een snelle herhaalde klik niet meer stil genegeerd; conceptwaarden, focus en cursorselectie blijven behouden.
- Behoudt onbekende waarden, oorspronkelijke tijden, instellingen, modellen, historie, energieperioden, Panasonic SG-only, Wallbox read-only, AEG start-only en de bestaande afzonderlijke SG-grenzen. Zie BETA121_INSTELLEN.md, TESTRESULTATEN_BETA121.md en UPSTREAM_BETA121.md.

## 1.0.0-beta.120 — Aquarea v3-domein veilig uitlezen

- Herkent naast het stabiele Aquarea-domein ook het exact gepubliceerde `aquarea_smart_cloud`-domein van de v3.0.0-prerelease, uitsluitend voor bestaande read-only warmtepompbroncontrole.
- Vereist dat geladen provider, registryplatform, config-entry, apparaatidentifier, coordinator-module, unique-id, SDK-capability, LIVE-status, bronwaarde en oorspronkelijke rapporttijd hetzelfde domein en apparaat bewijzen. Gemengde of gelijktijdig geladen domeinen blijven onbekend.
- Installeert, selecteert of migreert Aquarea niet en voegt geen bronbinding, polling of Panasonic-opdracht toe. Stabiele v2.0.1, de v3-prereleasetag, de latere defaultbranch-revert en de ongewijzigde SDK v1.6.0 zijn afzonderlijk beoordeeld.
- Behoudt energieperioden, pompstatusmigratie, alle apparaatgrenzen, instellingen, historie en privacy. Zie BETA120_INSTELLEN.md, TESTRESULTATEN_BETA120.md en UPSTREAM_BETA120.md.

## 1.0.0-beta.119 — minder herhaalde live-attributen

- Publiceert op 23 EMS-deelsensoren alleen passende onderwerpdetails en bestaande algemene kwaliteitsmeldingen, zodat een niet-gerelateerde wijziging niet overal grote attributen vernieuwt.
- Behoudt het complete actuele EMS-overzicht op EMS status en op de algemene Status-sensor, inclusief alle dashboard- en exportgegevens. Niet-gerelateerde details op deelsensoren verhuizen naar die bestaande complete bronnen.
- Behoudt native waarden, originele rapporttijden, onbekende gegevens, modellen/opslag en alle SG-, Panasonic-, Wallbox- en batterijgrenzen.
- Voegt regressies voor telemetrieomvang, gegevensbehoud en publicatie-isolatie toe. Een kleiner bericht bewijst op zichzelf geen herstelde fysieke paneelverbinding. Zie BETA119_INSTELLEN.md en TESTRESULTATEN_BETA119.md.

## 1.0.0-beta.118 — stabiele SG-bediening bij klokverschil

- Stemt de kaarttijd uitsluitend uitleesbaar af met Home Assistant, zodat een voor- of achterlopende pc-/wallpanelklok de SG-bediening niet laat wisselen tussen Automatisch en onbekend.
- Begrenst retourtijd, levensduur en vernieuwfrequentie; laat antwoorden uit een vorige gebruiker, verbinding of integratiecontext worden genegeerd.
- Behoudt oorspronkelijke bronrapporttijden, toekomst-/ouderdomscontroles, lokale contacteindtijden en handmatige eindtijden. De backendregeling en alle apparaatopdrachten blijven ongewijzigd.
- Voegt gerichte regressies, echte Chromium-interacties en een echte-HA-schema-/authenticatieproef toe. Zie BETA118_INSTELLEN.md en TESTRESULTATEN_BETA118.md.

## 1.0.0-beta.117 — Aquarea 2.0-pompstatus

- Herkent de door Aquarea v2.0.0/v2.0.1 gemigreerde pompstatus onder `binary_sensor` met behoud van dezelfde native unieke identiteit, config-entry en apparaatbinding.
- Accepteert de nieuwe kleine richting-enumweergave zonder de getypeerde SDK-status, LIVE-poll, bronactualiteit of waardeovereenkomst te versoepelen.
- Blijft gesloten bij gelijktijdige oude en nieuwe pompstatusentiteiten; voegt geen sensorbinding, providerupgrade, polling of Panasonic-opdracht toe.
- Beoordeelt Aquarea v1.11.0→v2.0.1 en de werkelijk vereiste SDK v1.6.0, inclusief lifetime/vandaag-energie, migratie, privacycorrecties, open issues en PR-status. Nieuwe energietypen worden niet als oude dag-/maandperioden herlabeld.
- Werkt canonieke uitleg, installatie/rollback, testverslag, openbaar upstreamregister en overdracht bij. Zie BETA117_INSTELLEN.md, TESTRESULTATEN_BETA117.md en UPSTREAM_BETA117.md.

## 1.0.0-beta.116 — SG-herstel zonder herhaald kort schakelen

- Laat de tijdelijke handmatige AAN-route na een stop door onbetrouwbare noodzakelijke energiemetingen de bronstoprust behouden. Daarna zijn actuele bevestigde UIT en meerdere nieuwe oorspronkelijke bronrapporten gedurende startstabiliteit nodig; wisselende bronnen geven geen nieuwe pulsen.
- Bewaart de bronherstelwacht na herstart of een nieuwe bedieningskeuze, zonder oude stabiliteit te herhalen of bij automatisch herstel de oorspronkelijke handmatige eindtijd te verlengen. Een eerste bewuste handmatige AAN-keuze zonder eerdere bronstop houdt haar aparte gedrag; harde controles blijven leidend.
- Onderscheidt herkenbare lopende Marstek-polls van expliciete fouten. Eerder volledig bevestigd bewijs voor dezelfde bron behoudt uitsluitend zijn oorspronkelijke geldigheid; geen nieuwe tijd, nulaanname, polling of batterijbediening.
- Voegt begrensde oorspronkelijke batterijbrondiagnostiek toe en houdt gekozen programma/veiligheidscontext en native bedrijfsactie in SG-gebeurtenissen apart. Geen nieuwe meet- of schakelrechten.
- Verwerkt de publieke Aquarea v1.10.0-bronreview (HA-minimum 2026.3/Python 3.14; geen gewijzigd taak-/energiecontract). Behoudt SDK v1.5.0, uitsluitend uitleesbare providers, vijftienminutenbuffers, minimumduur en fysieke grenzen. Geen automatische PV-correctie.
- Werkt canonieke uitleg, optiehulp, installatie/rollback, testverslag, upstreamreview en overdracht samen bij. Zie BETA116_INSTELLEN.md en TESTRESULTATEN_BETA116.md.

## 1.0.0-beta.115 — Marstek bewaren en mobiele formulierinvoer

- Opent een bestaande Marstek-monitor met de opgeslagen waarden en dezelfde profielidentiteit. Bij meerdere monitoren volgt eerst een profielkeuze. Een extra monitor toevoegen is een afzonderlijke expliciete menuactie; de gewone route maakt geen onbedoeld leeg duplicaat.
- Vervangt de native datalist door een begrensde filterbare entiteitskeuzelijst met eigen achtergrond, scroll, toetsenbordbediening en aanpassing aan de mobiele toetsenbordhoogte. Een gekozen entity_id en zoektekst blijven afzonderlijk.
- Bewaart formulierinvoer bij veldfouten en onderscheidt Verder van de laatste bewuste bevestiging met Wijzigingen opslaan. Alleen een geslaagde eindstap meldt opslag; annuleren verandert de bestaande configuratie niet.
- Herstelt de route vanuit batterij-/Wallboxconfiguratie naar het bestaande backendmenu. Geeft een batterijbronmelding de passende knop Batterijbron controleren; Controle afronden blijft voor echte toestelstoringen.
- Maakt een geopende conceptsessie ongeldig bij account- of integratiewissel, zodat invoer en oude antwoorden niet naar een andere context overgaan.
- Behoudt expliciete AC-bron-/tekencontrole, uitsluitend uitleesbare Marstek, actuele oorspronkelijke metingen, basislastvoorwaarden, vijftienminuten-SG-buffers en overige opdrachtgrenzen.
- Werkt de canonieke uitleg, optiehulp, installatie/rollback, bronreview en overdracht samen bij. Zie BETA115_INSTELLEN.md en TESTRESULTATEN_BETA115.md.

## 1.0.0-beta.114 — batterijbron herstellen en gevalideerd basislastleren

- Laat een actief Marstek-profiel pas opslaan na expliciete bevestiging van de AC-meetdekking. Een bekende verkeerde native meetsoort of strijdige bekende tekenrichting krijgt een veldfout; een bestaande koppeling wordt niet automatisch bevestigd of vervangen.
- Geeft in batterijoverzicht, algemene melding, SG en analyse-export een concrete bronoorzaak, met veilige metadata voor verwacht en aangetroffen native veld. Een nieuwe diagnose verruimt geen meetvoorwaarden, polling of bedieningsrecht.
- Laat basislastleren een batterijvloot gebruiken wanneer alle actieve bronnen afzonderlijk volledige bevestigde getekende AC-metingen leveren. Behoudt oorspronkelijke ontvangsttijden, maximale bronleeftijd, bronalignment, overlap- en templatecontroles; onbekende of gedeeltelijke bronnen blijven onbekend. Een model geeft geen realtime vrij vermogen.
- Behoudt de uitsluitend uitleesbare Marstek-regeling, onafhankelijke SoC, vijftienminuten-SG-buffers, bestaande prioriteiten en opdrachtgrenzen. Geen automatische PV-aftrek of huishoudaanpassing uit een analyse.
- Werkt canonieke uitleg, optiehulp, installatie/rollback, bronreview en overdracht samen bij. Zie BETA114_INSTELLEN.md en TESTRESULTATEN_BETA114.md.

## 1.0.0-beta.113 — Marstek-monitor en gerichte overdrachtwaarschuwing

- Voegt een uitsluitend uitleesbaar profiel voor Marstek Venus E 3.0 toe via bestaande Home Assistant-entiteiten. Getekend AC-batterijvermogen, tekenrichting en bevestigde meetdekking zijn vereist; SoC en bekende fase zijn optioneel. Geen automatische bronbinding of nieuwe UDP-/Modbuspolling.
- Controleert voor de ondersteunde native Marstek-bron de gekoppelde entiteit/coordinator, oorspronkelijke ES-statusuitlezing, bronkwaliteit en werkelijk ontvangen AC-/SoC-velden. HA-herpublicatie of een gedeeltelijk antwoord zonder het veld verjongt geen oude waarde; nieuw passend veldbewijs kan stabiele 0 W vernieuwen. Kort bewaard bewijs behoudt zijn oorspronkelijke ontvangsttijd en bronleeftijd. Geen extra RPC of polling.
- Houdt het Marstek-profiel hard read-only, ongeacht algemene bedieningstoestemmingen of achtergebleven actuatorvelden. Geen laad-, ontlaad-, modus- of reserveopdracht en geen SolarPilot-SoC-reserveprioriteit.
- Verrekent actuele ontlading eenmaal als batterijbijdrage; laden zit al in P1 en wordt niet extra bij zonneoverschot geteld. Ontbrekende of verouderde power is onbekend, geen nul. 5,12 kWh is de nominale fabrikantcapaciteit, geen gegarandeerde bruikbare AC-energie.
- Benoemt de betrokken toestel-/vermogensoverdracht in de waarschuwing. Eerdere vastgehouden herstelwacht blijft apart; een tijdlijn of meetpunt verklaart geen onzekere opdracht automatisch hersteld.
- Behoudt de SG-correcties, vijftienminutenwolkenbuffer, bestaande minimumduur en harde grenzen uit beta.112. Werkt actuele uitleg, optiehulp, installatie/rollback, bronreview en overdracht bij. Zie BETA113_INSTELLEN.md en TESTRESULTATEN_BETA113.md.

## 1.0.0-beta.112 — SG blijft doorlopen bij moduleren en korte wolken

- Verwijdert de startvermogensdrempel uit het behoud van een lopend automatisch algemeen SG-contact. Nog actueel bruikbaar P1-/HP-/EV-zonnebudget na import, batterijcorrectie en huisbuffer kan een modulerende warmtepomp laten doorlopen; starten behoudt zijn eigen drempel en stabiliteit.
- Herstelt de beoordeling van niet-gelijktijdige bronrapporten. Het opnieuw bruikbaar worden van een actuele warmtepompmeting mag de oudste tijd van het gezamenlijke budget verlagen zonder onmiddellijke tekortstop vóór minimum of wolkenbuffer. Oorspronkelijke actualiteit, rapportvoortgang en vaste tekortdeadlines blijven afzonderlijk gecontroleerd.
- Vergroot op verzoek de gedeelde gewone zonne-/importbuffer naar vijftien minuten (900 seconden). Zet de vroegere standaard van 300 seconden eenmaal om; andere bewaarde aangepaste waarden en latere eigen keuzes blijven behouden. Minimumduur blijft twintig minuten en de zachte importgrens 600 W. De zonnebuffer begint wanneer het geldige bruikbare budget nul is; de importbuffer blijft apart op echte P1 werken. Herstel wist de betreffende klok, zonder starttijdreset, verplichte uurstop of verlenging van handmatige eindtijden.
- Behoudt actuele harde net-, fase-, kwartier-, batterij-, bron-, koel-, contact- en timercontroles en vaste SG-zonnevoorrang op autonoom Wallboxladen. Geen nieuwe Panasonic- of Wallboxopdracht; alleen de beschreven eenmalige standaardbuffermigratie.
- Benoemt de actieve zonnebuffer en resterende minimumduur in de actuele SG-reden. Werkt actuele uitleg in Home Assistant, veldhulp, installatie/rollback, testverslag, upstreamreview en overdracht bij. Zie BETA112_INSTELLEN.md en TESTRESULTATEN_BETA112.md.

## 1.0.0-beta.111 — doorlopend SG-zonbedrijf en vaste zonnevoorrang

- Laat een toegestaan automatisch algemeen SG-AAN-contact aanblijven zolang actuele voorwaarden voldoen. Geen verplichte uurstop of administratieve reset van start/elapsed; de korte lokale toestemming wordt telkens actueel gecontroleerd. Handmatige en andere begrensde routes houden hun oorspronkelijke maximum/eindtijden.
- Behandelt ook onvoldoende gezamenlijk bruikbaar zonnebudget als begrensd tekort bij lage ruwe P1-afname. Nacht of ontbrekende bronkwaliteit krijgt geen eindeloze toestemming; minimum, tekortduur, lokale timer en afzonderlijke harde voorwaarden blijven behouden.
- Geeft SG vaste toegang tot actueel coherent bevestigd autonoom Wallbox-zonnelaadvermogen, onafhankelijk van centrale of tijdelijke Wallboxvoorkeuren. Gewone toestelvolgorde en eigen overnamerechten blijven behouden. SG verdwijnt als afzonderlijk Wallboxvoorrangdoel.
- Laat het complete actuele EV-vermogen in de gemeten energiebalans meetellen vóór aftrek van bestaande import en marges; feitelijke overname en reactie-episode blijven afzonderlijk begrensd. Oude, handmatige, onbekende of tegenstrijdige laadgegevens geven geen EV-credit.
- Voegt voor het bevestigde algemene profiel een afzonderlijke actuele bruikbare-zonherstart toe na een automatische sessielimiet of onbekende reactie. Geen verplichte eerdere zonnedip of gewijzigde native context voor deze route. Actuele UIT, minstens twee nieuwe oorspronkelijke bronrapporten en eenmaal de ingestelde startstabiliteit blijven vereist.
- Maakt vóór afloop alleen volledig bewezen verzoekrust vervangbaar, met passende oorspronkelijke opdrachtidentiteit en UIT na het einde. Na gewone rust kan de huidige geldige configuratie met verse stabiele bronnen een nieuwe aanvraag dragen zonder permanent oudhashslot. De volgende aanvraag krijgt een nieuwe gecontroleerde lokale timer; automatisch algemeen zonbedrijf heeft daarna geen uurstop, handmatige en andere begrensde routes behouden hun eindtijd. Native voltooiing, aantoonbaar geen opname, handmatige UIT en onzekere opdrachten houden hun afzonderlijke voorwaarden.
- Beëindigt na bewezen fysieke firmware-UIT de oude automatische algemene contactepisode en beoordeelt een werkelijk nieuwe aanvraag op verse gewone startstabiliteit, actuele controles en een nieuwe korte lokale lease. Een oude uurcap of verlopen automatische firmwarewacht blokkeert die beoordeling niet blijvend. Doorlopend AAN behoudt oorspronkelijke start/elapsed; handmatige en andere begrensde routes behouden hun eindtijden.
- Toont echte vrije injectie, HP-bijdrage, voorwaardelijke EV-zonnebijdrage en het gezamenlijke budget apart, met concrete bronreden en begrensde herstartteller. Behoudt firmwareherstel, actuele elektrische grenzen, beschermde cycli en het ontbreken van toekomstige toestelreserves.
- Werkt actuele uitleg, optiehulp, installatie/rollback, testverslag, upstreamreview en overdracht bij. Zie BETA111_INSTELLEN.md en TESTRESULTATEN_BETA111.md.

## 1.0.0-beta.110 — echt huidig overschot en SG-totaalraming

- Reserveert geen toekomstige afwas-, thermostaat- of andere toestelpieken in de actuele zonnepot of elektrische ruimte. P1 bevat hun huidige verbruik al. Wachtende aanvragen houden geen vermogen vooruit vast; werkelijk startklare passende kandidaten volgen de centrale volgorde.
- Maakt de SG-raming expliciet het totale warmtepompvermogen met SG, standaard 3000 W. Bestaande getallen blijven behouden. Alleen complete verse exclusieve HP-meting verlaagt de getoetste mogelijke extra opname; ontbrekend bewijs behoudt de volle raming.
- Neemt de begrensde SG-/Wallboxreactie op: standaard 240 seconden met oorspronkelijk plafond en absolute eindtijd, actueel coherent EV-bewijs en nieuw herstelbewijs. De gewone wolkenbuffer loopt parallel op ruwe P1; afzonderlijke actuele grenzen blijven gelden.
- Behandelt firmwareversiewijzigingen als informatieve melding zonder blokkade of handmatige herbevestiging. Verifieert dezelfde fysieke uitgang en actuele configuratie/timer automatisch en herstelt een oude firmware-only-latch bij passend bewaard bewijs en verse geldige uitlezing. Echte fysieke wijzigingen blijven afzonderlijk. Bewaart oorspronkelijke beschikbare verschillen voor diagnose; geen nieuwe Panasonic- of Wallboxopdracht.
- Voorkomt ook een blijvende handmatige-UIT-pauze na een bewezen firmware-update met Shelly-herstart binnen een bestaande eigen SG-toestemming. Alleen passend sessie-, hardware-/binding- en actueel tijd-/uptimebewijs geeft normale actuele zonnebeoordeling met startstabiliteit opnieuw kans; oorspronkelijke sessie-/handmatige eindtijden blijven staan. Geen blinde AAN-herhaling en geen versoepeling van echte handmatige UIT zonder bewijs.
- Behoudt beschermde cycli, pending-/ACK-/settle-serialisatie, late bronhercontrole en de compacte recordergegevens van beta.109. Werkt actuele uitleg, veldhulp en overdracht bij. Zie BETA110_INSTELLEN.md en TESTRESULTATEN_BETA110.md.

## 1.0.0-beta.109 — kleine Wallbox-meetgegevens en recorderherstel

- Publiceert alleen power_w bij de laadvermogensensor; watt- en meetmetadata blijven behouden.
- Behoudt volledige actuele Wallbox-statusinformatie, maar schrijft grote laadprofielen, activiteitsdetails, reserveringsblokkades en prioriteitsgegevens niet naar de recorder.
- Voegt regressies toe met grote fictieve profielen, nulvermogen en ontbrekende metingen. Geen nieuwe apparaatopdrachten, instellingen of bronrapporttijden.
- Installatie, rollback en bewijs: BETA109_INSTELLEN.md en TESTRESULTATEN_BETA109.md.

## 1.0.0-beta.107 — coherent SG-zonnebudget en verklaarde netgrens

- Laat een recent maar met actuele P1/PV tegenstrijdig Wallboxrapport geen voorwaardelijke SG-startbijdrage leveren. De complete actuele warmtepompmeting telt mee in de coherentiecontrole; 250 W tolerantie vangt kleine tijdverschillen op.
- Behoudt werkelijk gemeten restoverschot, al toegelaten SG-aanvragen en alle bestaande elektrische grenzen, minimumduur en wolkenbuffer. Verhoogt geen limiet of buffertijd.
- Benoemt de effectieve SG-/Wallboxvolgorde correct en legt uit dat de afzonderlijke totale netgrens SG direct kan vrijgeven, ook als de Wallbox nog laadt.
- Breidt snelle analysewaarnemingen en nieuwe SG-toestandsovergangen uit met begrensd oorspronkelijk net-/PV-/Wallboxbronbewijs. Oude ontbrekende gegevens blijven onbekend.
- Werkt actuele uitleg, optiehulp, installatie-/rollbackdocument en overdracht bij. Zie BETA107_INSTELLEN.md en TESTRESULTATEN_BETA107.md; de vijf bestaande exacte publicatiegates blijven verplicht.

## 1.0.0-beta.106 — centrale voorrang en automatische SG-overname

- Verwijdert de vaste Wallbox-vóór-SG-beperking; pijltjes en slepen kunnen SG en gewone toestellen langs de Wallbox verplaatsen.
- Zet automatisch gegenereerde defaults eenmaal op Auto laden als laatste; bewaart bewust opgeslagen keuzes en beschermde afwasvoorrang.
- Laat SG vóór de Wallbox actuele bevestigde autonome zonnelaadruimte gebruiken; houdt werkelijk overschot en fysieke net-/fase-/kwartiergrenzen apart.
- Neemt extern handmatig SG-AAN waar met een oorspronkelijke vijftienminutendeadline. Na afloop volgt actuele automatische voortzetting zonder UIT-puls of gerichte vrijgave. Geen nachtboost, timerreset bij herstart of automatische herinschakeling na handmatig UIT.
- Verwijdert drie ongebruikte helpers en oude documentatie-overrides; actualiseert startuitleg, handleiding en overdracht.
- Voegt regressies en een verplichte browsercontrole voor de gemelde bediening en SG-afteller toe. Zie BETA106_INSTELLEN.md en TESTRESULTATEN_BETA106.md.

## 1.0.0-beta.105 — eigen afwasmachinemeter zonder cloudafhankelijkheid

- Optionele exclusieve vermogens- en cumulatieve energiemeter bij de bestaande afwasmachinekoppeling.
- Read-only activiteit met instelbare start-/stildrempels, originele rapporttijden en onbekende meetgaten; handmatige/externe sessies kunnen ook zonder cloudstatus zichtbaar worden.
- Geregistreerde dag-/sessie-deelenergie uit tellerstappen, zonder reset-, gat-, herstart- of middernachtinterpolatie.
- Meterwaarneming bevestigt geen START, verbruikt geen ticket, bewijst geen programma-einde en verleent geen actuator- of volledige cyclusleerrechten.
- Onafhankelijke meting op kaart en historiek; bronrechten en bestaande beta.104-isolatie blijven behouden.
- 53 gerichte lokale regressies; volledige commitgebonden releasegates blijven verplicht. Zie `docs/BETA105_INSTELLEN.md` en `docs/TESTRESULTATEN_BETA105.md`.

## 1.0.0-beta.104 — niet-blokkerende bronwachttijden en gerichte foutcontrole

- Gewone offline bronwachters en onbekende source-only herstartleases zijn geen algemene UIT-voorwaarde voor Controle afronden. Hun status, eigendom, wachttijden en tickets blijven bewaard.
- Alleen betrokken echte fouten worden afgewikkeld. Een onzekere verzonden opdracht vereist actuele niet-restored UIT-terugmelding na de opdracht; lopende batterijopdrachten worden niet gewist.
- Verouderde of directe reset zonder echte fout is een no-op, zonder foutmelding, opslag of toestelopdracht.
- Ontbrekende Wallbox-telemetrie is een informatieve wachtstatus zonder foutkleur of resetknop; dubbele koppeling blijft zichtbaar als configuratieprobleem.
- Behoudt gewone P1-restzonverdeling, harde net-/fase-/kwartiergrenzen, beschermde cycli en alle gegevens. Geen nulaanname voor onbekend vermogen.
- Zestien nieuwe synthetische regressies; installatie/rollback en bewijsgrenzen staan in `docs/BETA104_INSTELLEN.md` en `docs/TESTRESULTATEN_BETA104.md`.

## 1.0.0-beta.103 — afgeleide warmtepompstatus op de kaart

- Verwerkt de actuele Aquarea 1.8.1-bronreview en toetst de bestaande uitlezing van oorspronkelijke UTC-energieperioden bij de uitgestelde maandrollover. SDK-/taakbetekenis, meetdekking en regelingsrechten blijven gelijk.
- Herstelt het oude special_status-only frontendfilter: beide bestaande exacte broncontracten kunnen de al geldige backendafleiding tonen. Provider, binding, actualiteit, cache- en metergrenzen blijven vereist.
- Behoudt het label Afgeleid en laat Details en historische bronbijschriften aansluiten op de werkelijke semantiek. De split operation_status-route krijgt geen oude special-status- of globale-UIT-uitleg.
- Verandert geen backendregels, leren, SG/controllers, timers, instellingen, opslag of historische meetgegevens. Rollback naar beta.102 gebruikt dezelfde gegevens en brengt de oude frontendfout terug; geen migratie.
- Installatie/rollback: `docs/BETA103_INSTELLEN.md`; uitgevoerde gerichte tests en nog openstaande definitieve suite-, Core-, browser- en publicatiecontroles: `docs/TESTRESULTATEN_BETA103.md`.

## 1.0.0-beta.102 — analysecorrecties en waterbronactualiteit

- Gebruikt voor de PV-kwaliteitswaarschuwing dezelfde daglicht-MAE, minstens twaalf vergelijkingen en strikt meer dan 700 W als de leervraag. Ontbrekend bewijs blijft onbekend; cijfers, kwaliteitsscore, reserves en plannerbeleid veranderen niet.
- Voorkomt dat het bekende Aquarea operation_status-enablementcontract actuele taak of bevestigd leerbewijs suggereert. Oorspronkelijke bron- en meterinformatie begrenzen een afleiding tot model_eligible=False; oude onafhankelijke contracten en opgeslagen modellen blijven behouden. Geen wijziging van SG- of Panasonic-bevoegdheden.
- Herkent boilerdalingen vanaf 2 °C over kleine stappen binnen dertig minuten, zonder overlappende tellerintervallen of liters. Nieuwe watermeetgaten houden hun gesloten bronrol; generieke of ongeldige rollen, herstart, reset en echte teller-/temperatuurgaten blijven grenzen. Geen toesteltoerekening of geschatte warmwaterliters.
- Toont afzonderlijke actualiteit van gekoppelde debiet- en lekbronnen, ook na veroudering in de frontend. Een totaalteller verleent geen actualiteit aan andere kanalen. Geen nieuwe periodieke melding, foutpauze, MQTT-/force_update-aanpassing of kraanbediening.
- Voegt waterinschakeling, effectieve instellingen en bronkwaliteitsdiagnose toe aan de export. De implementatiecatalogus bevestigt uitsluitend drie generieke voorstellen op exacte inhoud en geladen versie; een importclaim bewijst geen installatie.
- Behoudt instellingen, timers, opslag, modellen, historie en userfiles. Beta.101 kan waterschema 1 lezen, maar laat de nieuwe optionele source_role bij een volgende opslag weg; een volledige privéback-up bewaart deze aanvullende herkomst voor terugkeer naar beta.102.
- Installatie/rollback: `docs/BETA102_INSTELLEN.md`; lokale validatie met **8443 geslaagde tests**, beide echte Core-fixtures en vier Chromiumgates, plus nog vereiste brongebonden CI/tag-/assetcontroles: `docs/TESTRESULTATEN_BETA102.md`.

## 1.0.0-beta.101 — watermonitor en gedeelde waterhistorie

- Voegt een standaard uitgeschakelde watermonitor toe met bewust gekozen bestaande meterstand-, debiet- en/of lekbronnen. De actuele weergave en bronhistorie zijn alleen-lezen en behouden HA-bronrechten.
- Scheidt cumulatieve meterstand, bruikbare tellerdelta's, direct debiet en native lekindicatie. Het eigen vermoeden van langdurige stroming vraagt standaard 0,1 L/min gedurende zestig minuten met nieuwe passende rapporten; dit stelt geen fysiek lek vast.
- Bewaart gedeeltelijke lokale dagsommen en werkelijke meetpunten binnen dertig lokale dagen, met vaste punt-/interval-/gebeurtenisgrenzen. Reset, bronwissel, herstart en meetgaten maken geen negatieve of verzonnen liters, volledig dagtotaal of nieuwe bevestigingstijd. Echte nul blijft nul.
- Vergelijkt vastgelegde waterwaarnemingen met passende boiler-/afwascontext zonder huishoudelijke liters aan die toestellen toe te schrijven. Ontbrekende context en oude bronidentiteiten worden niet ingevuld; historische leesrechten blijven behouden.
- Houdt eigen HA-waarschuwingen per episode bij, met herstartbestendige ontvangstbewaring en passende nieuwe rapporten voor vrijgave. Oude of onder dezelfde rapporttijd gewijzigde gegevens kunnen geen waarschuwing wissen of opnieuw activeren; een vervangen bron levert geen vrijgave voor de oude episode.
- Behoudt de lichte SG-bediening uit beta.100 en bestaande Panasonic-/SG-grenzen, afwasbescherming, overige apparaten, instellingen, timers, modellen, historie en userfiles. Water bedient geen afsluiter of toestel en wijzigt geen gatewayfirmware.
- Installatie/instellingen/rollback: `docs/BETA101_INSTELLEN.md`; bewijs en nog openstaande definitieve suite-/browser-/publicatiecontroles: `docs/TESTRESULTATEN_BETA101.md`. De actuele upstreamcontrole en vijf afzonderlijke PR- én main-gates blijven vereist.

## 1.0.0-beta.100 — lichtere uitlezing van de SG-bediening

- Leest de beschikbaarheid van de tijdelijke SG-bediening rechtstreeks uit haar bestaande configuratie en stand/duur/afloop via het lichte handmatige overzicht. Elk van de drie getters vermijdt zo de vroegere aanroep van het volledige SG-/Panasonic-overzicht.
- Hergebruikt de bestaande handmatige projectie met de actuele klok: Automatisch, Aan/Uit voor 30/60 minuten, oorspronkelijke absolute eindtijd en automatische afloop behouden hun betekenis. Er komt geen SG- of controllercache en de echte uitvoeringsroute behoudt alle actuele controles.
- Behoudt beta.99: klikbare toestel-/sturingsgeschiedenis, directe boilerbronhistorie, compacte warmtepompperioden, bronrechten en verwerking van nieuwe Aquarea-berichten. Instellingen, timers, modellen, historie en userfiles blijven behouden.
- Beperkt de prestatieclaim tot de vermeden berekeningen in deze bediening. Andere statussensorvertragingen, externe integratiefouten en live installatietijden zijn hiermee niet als opgelost bewezen.
- Installatie/rollback: `docs/BETA100_INSTELLEN.md`; uitgevoerde en nog openstaande validatie: `docs/TESTRESULTATEN_BETA100.md`. De bestaande actuele upstreamcontrole en alle vijf releasegates blijven vereist.

## 1.0.0-beta.99 — klikbare geschiedenis en nieuw bronbericht behouden

- Opent met een tik op de huidige boilertemperatuur of het ingestelde doel direct de bijbehorende Home Assistant-bronhistorie; de bron volgt de werkelijk getoonde waarde.
- Maakt gewone en gearchiveerde toestelgeschiedenis en Wallbox-laadperioden aanklikbaar. Aanvullende gekoppelde metingen en sturingen openen hun eigen Home Assistant-bronhistorie met bestaande bronrechten; geen nieuwe recorder, ongefilterd analysearchief of historische terugval op actuele waarden.
- Toont lange warmtepompsessies met een compacte samenvatting en alle oorspronkelijke taakperioden uitklapbaar. Details tonen seconden en duur; een los meetpunt krijgt geen fictieve looptijd. Onbekende perioden, aparte elektrische ondersteuning en gemeten dagenergie blijven behouden.
- Verhindert dat een tussentijdse uitlezing een nog te bevestigen geldig Aquarea-bronbericht al verbruikt. Cachedata, in-place wijzigingen, mislukte polls en bronwissels geven geen nieuw bewijs; een werkelijk nieuw passend LIVE-bericht herstelt de waarneming.
- Controleert opnieuw Aquarea 1.8.0 en SDK 1.4.0: geen nieuwe upstreamwijzigingen sinds beta.98. De geladen-codecontrole en bestaande Panasonic-/SG-bevoegdheden blijven gelijk.
- Installatie/rollback: `docs/BETA99_INSTELLEN.md`; uitvoeringsbewijs: `docs/TESTRESULTATEN_BETA99.md`.

## 1.0.0-beta.98 — aanraakbare warmtepompgeschiedenis en nieuwe Aquarea-bron

- Maakt de historische tijdsbalken bereikbaar voor horizontaal schuiven, muis en toetsenbord. Een gezamenlijke markering toont het werkelijke geselecteerde meetpunt met beschikbare temperatuur, doelen, vermogen, taak en SG-stand. Meetgaten, oude ontbrekende totaalwatts en onvolledige bronnen blijven herkenbaar.
- Bewaart aanvullend gevalideerd totaalvermogen op nieuwe bestaande vergelijkingspunten. Geen achteraf opgetelde deelmetingen, historische aanvulling, extra continue opname of energie per taak. Dagverbruik en meetdekking blijven apart. Bronrechten en tijdzone-/daggrenzen blijven behouden.
- Verwerkt Aquarea 1.8.0 en SDK 1.4.0 met een eigen gecontroleerde parser-/statusbetekenis naast het historische specialStatus-contract. Alleen werkelijk LIVE-getypeerde status mag nieuwe actualiteit leveren; een geslaagde cachepoll volstaat niet. Native Panasonic-bediening en SG-rechten worden niet uitgebreid.
- Behoudt de SG-herhaalwachtcorrectie van beta.97, overige regelgrenzen, huidige bronkoppelingen, modellen en geschiedenis. Installatie/rollback: `docs/BETA98_INSTELLEN.md`; validatie: `docs/TESTRESULTATEN_BETA98.md`.

## 1.0.0-beta.97 — minder onnodige SG-herhaalwacht

- Vijf minuten nieuwe voldoende werkelijke restinjectie kunnen de resterende SG-herhaalwacht vervangen na een aantoonbaar eigen beëindigde algemene aanvraag met onbekend effect. De vorige opdracht moet bij de huidige uitgang passen; opnieuw bevestigd UIT-contact en alle actuele voorwaarden blijven vereist. De gewone startvertraging volgt daarna.
- Houdt andere voltooiingsredenen, het sessiemaximum, Uitsluitend tapwater, handmatige overname en onzekere herkomst op hun bestaande afzonderlijke route. Bewaart instellingen, opslag, modellen en historie; reload levert geen nieuw bewijs of schakelrecht.
- Benoemt de wachttijd als SG-herhaalwacht en verduidelijkt wanneer nieuwe overschotbevestiging die kan vervangen. SG-toestemming wordt geen compressorstart of technische compressorrust.
- Controleert de nieuwe Aquarea 1.7.0 en werkelijke SDK 1.3.1. Zes regressies voorkomen dat het toegevoegde `auto_mode`-attribuut actief bedrijf, actualiteit of vrijgave suggereert.
- Installatie/rollback: `docs/BETA97_INSTELLEN.md`; brongebonden validatie: `docs/TESTRESULTATEN_BETA97.md`.

## 1.0.0-beta.96 — snellere presentatie en actuele HA-apparaatkoppelingen

- De vijf Panasonic-sensoren en het Panasonic-detail van de algemene status delen een presentatie per publicatie. Waarde en attributen herhalen dezelfde zware berekening niet; oorspronkelijke rapporttijden blijven staan. Directe controllerlezingen en SG-contactwaarnemingen blijven actueel.
- Registreert de bestaande virtuele hub vóór koppeling via `via_device_id`. Apparaatopzoeking is op moderne Home Assistant-versies beperkt tot de eigen configuratie-entry; oudere ondersteunde Core-versies houden hun terugvalroute. Bestaande apparaat- en entiteitsidentiteiten blijven behouden.
- Beoordeelt de actuele Aquarea 1.6.0-bronwijziging: vroegere dagsensoren zijn nu intervaldelta's. Een regressie borgt dat deze geen dagperiodebewijs krijgen. De werkelijk gepubliceerde SDK blijft 1.3.1; open PR12 wordt niet als geïnstalleerd beschouwd.
- Legt de eerder lokale integratiecorrecties vast in dezelfde versiegebonden GitHub-/HACS-releaseprocedure. Privé Home Assistant-configuratie hoort niet in deze repository.
- Installatie/rollback: `docs/BETA96_INSTELLEN.md`; brongebonden validatie: `docs/TESTRESULTATEN_BETA96.md`.

## 1.0.0-beta.95 — actuele status en concrete diagnose

- Vergelijkt visuele SG-voorstellen met effectieve instellingen, zodat oude standaardwaarden en dezelfde ruimtebronnen in een andere volgorde geen onterechte wachtrij veroorzaken. Echte regel- en bronwijzigingen houden hun veilige grens.
- Scheidt actuele afwasstatus van historische voltooiing. Onbereikbaar blijft onbekend; een ontbrekende rapporttijd wordt geen geldig UIT-bewijs.
- Bewaart concrete afgewezen SG-hercontroles bij nieuwe stops. Oude generieke oorzaken blijven onbekend; expliciete contactonbereikbaarheid krijgt een passende categorie.
- Markeert onvolledige PV-dekking in dagelijkse EMS-cijfers zonder ontbrekende productie als nulmeting te boeken of oude dekking te verzinnen.
- Toont een ontbrekend berekend SG-doel met uitleg en directe instelroute. Geen automatische 115%-bevestiging of Panasonic-write.
- Controleert actuele Aquarea- en SDK-bronnen en stabiele releases: geen nieuwe onverwerkte wijzigingen. Installatie/rollback: `docs/BETA95_INSTELLEN.md`; validatie: `docs/TESTRESULTATEN_BETA95.md`.

## 1.0.0-beta.94 — rusttijd voortzetten na herstart

- Bewaart de bevestigde UIT-tijd met passende toestel-/bronkoppeling. Een herstart of herladen telt voortaan alleen de resterende minimale rusttijd; verstreken herstarttijd telt mee en herhaalde herstarts verlengen de oorspronkelijke deadline niet.
- Gebruikt dat bewijs pas na een betrouwbare actuele UIT-controle. Een echte nieuwe uitschakeling begint opnieuw de volledige rusttijd. Onbekende of herstelde placeholders, onzekere opdrachten, gewijzigde bronnen en onbruikbare tijdgegevens geven geen verkorting.
- Oudere versies bewaarden geen UIT-tijd. Bij de eerste upgrade kan daarom eenmaal de volledige rusttijd gelden. Lopende minimumlooptijden, toestelvoorwaarden, elektrische grenzen en de afzonderlijke zonne-stabiliteitsbuffer blijven beschermd.
- Aquarea- en SDK-defaultbranches en laatste stabiele releases opnieuw online gecontroleerd: geen nieuwe bronwijzigingen. Installatie/rollback: `docs/BETA94_INSTELLEN.md`; uitvoeringsbewijs: `docs/TESTRESULTATEN_BETA94.md`.

## 1.0.0-beta.93 — taakherkenning en vrije zonnestroom

- De vijfminuten-hercontrole van statische Aquarea-bronmetadata wist niet langer tijdelijk de nog passende bronherkenning terwijl de achtergrondinspectie loopt.
- Alleen dezelfde geladen module en semantiek mogen de korte begrensde overgang gebruiken. Een gewijzigde, mislukte of onbruikbare koppeling trekt het bewijs in.
- Echte poll-/meteractualiteit, conflicten, oorspronkelijke rapporttijden, model- en stuurvoorwaarden blijven gelijk. Eerdere onbekende historie wordt niet achteraf ingevuld.
- Ontbrekende of oude Wallbox-laadgegevens blokkeren gewone lasten en SG niet meer. Werkelijke P1-restinjectie blijft leidend zonder fictieve nul, EV-krediet, geforceerde gewone stop of oude SG-cap. Bewezen actuele laadvoorrang en alle harde grenzen blijven gelden.
- Actuele Aquarea- en SDK-defaultbranches en stabiele releasecommits opnieuw gecontroleerd: geen relevante nieuwe bronwijzigingen. De beta.92-meldingscorrectie blijft behouden.


## 1.0.0-beta.92 — alleen urgente meldingen

- Algemene **Analyse nodig**-meldingen vervallen, ook bij een eerder ingeschakelde voorkeur, nieuwe bevindingrevisies of een verstreken dag. Meetkwaliteit, export en lokaal onderzoek blijven werken.
- Oude analysemeldingen worden gericht opgeruimd met herpoging bij tijdelijk transportverlies; fouten bij melding/opslag onderbreken de regeling niet.
- Dringende regelingsfouten en bewezen Aquarea-incompatibiliteit houden hun bestaande gerichte, gededupliceerde melding en herstelroute.
- Aquarea-/SDK-defaultbranches en laatste stabiele releases opnieuw gecontroleerd: geen nieuwe bronwijzigingen. Alle beta.91-regelings- en bronverbeteringen blijven behouden.


## 1.0.0-beta.91 — bronvaste analyse en correct herstel

- Vervangt exacte versie-allowlists door controle van de geladen Aquarea-/SDK-parser en actiebetekenis. Compatibele toekomstige versies blijven functioneren; bewezen contractbreuk geeft één afzonderlijke melding zonder nieuwe actuatorrechten.
- Controleert bij iedere update de actuele Aquarea- en bibliotheekbron tegen een publiek reviewcheckpoint. Onbeoordeelde nieuwe commits/releases of mislukte broncontrole blokkeren publicatie. Relevante verschillen gaan met regressies mee; de bestaande onderhoudstaak is hiervoor bijgewerkt.
- Verhindert dat een oud toestelrapport dat door datetime-afronding minder dan één microseconde later lijkt, een mislukte opdracht bevestigt.
- Controleert het exacte Aquarea 1.5.4/aioaquarea-ng 1.3.1-presentatiecontract met oorspronkelijke rapporttijden, bronbinding, conflicten en onbekende waarden; geen nieuwe native schrijfrechten of SG-koelvrijgave.
- Exporteert uitsluitend werkelijk uitgelezen cloudenergieperioden met provider, bronsoort, UTC-begin en exclusief einde. Geen herdatering van oude dagen of gelijkschakeling van cloud- en eigen meters.
- Toont de twee minuten leerstabilisatie als tijdelijke informatieve wacht met begin/einde; houdt langdurige warmtepompcontextuitsluiting afzonderlijk.
- Legt voorspellingen vooraf onveranderlijk vast per doel, bronbinding en vooruitkijktermijn. Banden delen dezelfde oorspronkelijke meting; daglicht, unieke doelen/dagen en afhankelijkheid blijven apart. Geen retrospectieve selectie of nieuwe vaste PV-factor.
- Bewaart SG-versie, effectieve policyhash, eigenaarschap, opdrachtidentiteit en oorspronkelijke bronrapporten bij sessiestart. Stopreden en transport zijn afzonderlijk; timerafloop en externe overname leggen ook hun eigen einde vast. Herbevestigingswacht toont oorspronkelijke en actuele reden.
- Houdt een geldig berekend SG-tapwaterdoel zichtbaar wanneer het contact onbekend is. Het reeds ingestelde brongebonden percentage blijft leidend: 50 °C × 115% = 57,5 °C. Een ontbrekende lokale weergavekoppeling is rechtstreeks bereikbaar; geen universele 115%-aanname of Panasonic-write.
- Scheidt fysieke schakel-/meterwaarneming van planning en eigendom; legt herstel en minimumlooptijd vast en verdeelt werkelijk geregistreerde dekking per release/bron.
- Herstelt een regelbug bij herstart: een geldig opgeslagen number-doel onder nominaal wordt niet meer verhoogd en daardoor als externe overname verworpen. Volledige minimumlooptijd en huidige stopvoorwaarden blijven gelden.
- Bouwbasis: beta.90 `ab872c236516e2121535f073380a6363aee228a5`. Upgrade/rollback: `docs/BETA91_INSTELLEN.md`; bewijs: `docs/TESTRESULTATEN_BETA91.md`. Privé-export en woningwaarden worden niet gepubliceerd.

## 1.0.0-beta.90 — rustig herstellen bij tijdelijke toestelonbereikbaarheid

- Behandelt tijdelijke onbereikbaarheid van gewone toestellen als informatieve herstelwacht en herbeoordeelt elke 300 seconden. Na bronherstel worden vraag, tijden, prioriteit, globale modus, eigenaarschap en actuele elektrische ruimte opnieuw getoetst; geen oude opdracht blind afspelen.
- Laat Automatisch regelen als globale modus kiezen wanneer één toestel op herstel wacht. Dat toestel houdt zijn eigen uitvoeringsblokkering; gezonde andere lasten kunnen onder hun eigen actuele voorwaarden en gedeelde harde grenzen verder. Het gemeten P1-overschot is leidend, zonder extra geschatte verbruiksreserve voor het tijdelijk geïsoleerde offline toestel.
- Houdt mogelijk al uitgevoerde opdrachten onzeker tot passende nieuwe terugmelding volgt. Onbekend wordt geen gemeten nul; geen tweede afwas-START, herarmde APP-aanvraag of gewiste echte configuratie-, authenticatie-, toestemmings-, interne of fysieke fout.
- Behoudt beta.89-restzonverdeling, Wallbox-voorkeuren en eindtijden, minimumtijden, beschermde cycli, SG-/batterijgrenzen, Panasonic-read-only en bestaande gegevens. Geen nieuwe sensor, timerinstelling of fysieke bediening door deze update.
- Bouwbasis: gepubliceerde beta.89 `18a052933a6178b2772022fac57e6d29dc70d5d5`, tree `3855933360b4924990a9e37011f96e2a1cdb2408`. Eigen bewijs: `docs/TESTRESULTATEN_BETA90.md`; upgrade/behoud/rollback: `docs/BETA90_INSTELLEN.md`. Eerdere resultaten zijn geen beta.90-validatie.

## 1.0.0-beta.89 — restzon benutten naast een lopende afwasbeurt

- Scheidt het zachte zonnebudget van de toekomstige afwaspiek voor gewone onderbreekbare `switch`-, `number`- en gecontroleerde `script`-lasten. Alleen een actuele betrouwbare actieve native afwasstatus zonder gekoppelde afwasmeter en zonder bronisolatie geeft deze versoepeling. Werkelijk resterende actuele/gefilterde zon na huisreserve en batterijontlading moet de nieuwe last plus startmarge nog steeds dekken.
- Behoudt de volledige toekomstige piekraming in de totale elektrische net-/kwartierberekening. De bestaande fasecontroles blijven gelijk; onbemeterd betekent geen bekend toekomstig faseprofiel. SG, beschermde lasten, overige comfort-/isolatie-/onbevestigde reserves en een gekoppelde maar onbruikbare afwasmeter behouden hun strengere bescherming.
- Maakt de geschatte toekomstige piek, het voor een geschikte last versoepelde zonnedeel, het toegepaste zonnebudget en de elektrische ruimte afzonderlijk zichtbaar. Een schatting wordt geen gemeten verbruik. Minimumtijden en start-/stopbuffers blijven gelden; een latere verwarmingspiek kan tijdelijk netafname geven.
- Beoordeelt verse status en ruimte ook na wachtende opdrachtopslag opnieuw. Geen nieuwe configuratie, meterplicht, afwas-stoprecht, gewijzigde APP-deadline, Wallbox-write of Panasonic-bediening. Behoudt beta.88-voorkeurskeuzes en eindtijden, bestaande SG-regels, instellingen, modellen en historie.
- Bouwbasis: gepubliceerde beta.88 `cd334cc779f78634e24aa4244128eacd4fad4040`, tree `956e2ae8558db13c908fcac032a0c043932541d7`. Eigen bewijs: `docs/TESTRESULTATEN_BETA89.md`; upgrade/behoud/rollback: `docs/BETA89_INSTELLEN.md`. Eerdere resultaten zijn geen beta.89-validatie.

## 1.0.0-beta.88 — tijdelijke Wallbox-voorrang algemeen en per toestel

- Voegt **Wallbox voorrang geven** toe: 30 min, 1, 2, 3, 4 of 5 uur, of **tot ik terug op automatisch zet**, met echte resterende tijd voor tijdelijke keuzes. De oorspronkelijke eindtijd blijft na herladen en herstart staan.
- Een algemene keuze wordt naar de dan aanwezige ondersteunde flexibele toestellen en optionele SG-zonneboost gekopieerd. Individuele keuzes blijven daarna onafhankelijk wijzigbaar. Algemeen terug naar Automatisch, handmatig of bij afloop, wist alle individuele uitzonderingen; een aparte reset blijft beschikbaar wanneer alleen individuele uitzonderingen actief zijn.
- Automatisch gebruikt de bestaande opgeslagen rangorde zonder die te herschrijven. De afwasmachine krijgt deze voorkeur niet en krijgt er geen nieuwe startblokkering door. Bestaande APP-toestemming, deadline en fysieke voorwaarden blijven gelden; een lopende beurt blijft beschermd.
- Wallbox blijft read-only. De voorkeur werkt via de bestaande actuele EV-vraag, hysterese, klein-overschot- en overdrachtvoorwaarden. Geen gedwongen autostart, nieuwe native warmtepomp- of batterijbediening, verkorte gewone minimumtijd of ruimere elektrische grens. De nieuwe tijdelijke voorkeur blokkeert nieuwe SG-starts en respecteert de oorspronkelijke bevestigde lopende SG-minimumduur; alle bestaande vroege vrijgavegronden blijven ongewijzigd. Native comfort blijft zelfstandig. SG-Aan/Uit blijft afzonderlijk; minimum twintig minuten voor zachte import- en nieuwe voorkeursvrijgave, 600 W/vijf minuten, lokale lease en overige harde guards blijven gelden.
- Bouwbasis: gepubliceerde beta.87 `a16a3f368149cf631cf7fb9a74247322e8f99232`, tree `9e03dbc6dd8368c2defaf270b7066dbbcf0d4c56`. Eigen bewijs: `docs/TESTRESULTATEN_BETA88.md`; upgrade/behoud/rollback: `docs/BETA88_INSTELLEN.md`. Eerdere resultaten zijn geen beta.88-validatie.

## 1.0.0-beta.87 — negatieve warmtepompverbruikswaarden als nul

- Gebruikt uitsluitend verse eindige negatieve W/kW-waarden van toegewezen HP-verbruiksmeters binnen het bestaande plausibele bereik als 0 W, na alle gewone bron-/eenheids-/actualiteits-/dekkingscontroles. Ruwe bronwaarde/watts en normalisatiemarkering blijven in diagnose beschikbaar.
- Ontbrekend, stale, NaN/oneindig, toekomstig, estimated/restored, overlap, verkeerde eenheid en incomplete dekking blijven onbekend; een onvolledig paar wordt geen compleet totaal. P1/net/export/PV/batterij/fasen houden hun tekenbetekenis. Geen tekenflip, bewezen kalibratie, bedrading- of causale warmteclaim; oude historie/exports worden niet herschreven.
- Behoudt beta.86-GENERAL/response_unknown-restzonherbeoordeling en actuele getypeerde Aquarea-displayroute, andere echte holds/koelguards, beta.85-callbackfix, beta.84-tijdelijke bediening/herstart/leases/min20/600 W300 s en alle overige gegevens. Volledige HA-herstart/browserrefresh; interne foutpauze blijft beschermd.
- Bouwbasis: gepubliceerde beta.86 `d1e64c816b5ed4ebb2ccc866ef7efa949185fc23`, tree `fd936c26b37bce51fa0ec7754a59596bfcd0177d`. Eigen bewijs: `docs/TESTRESULTATEN_BETA87.md`; upgrade/behoud/rollback: `docs/BETA87_INSTELLEN.md`. Eerdere resultaten zijn geen beta.87-validatie.

## 1.0.0-beta.86 — herbeoordelen op verse resterende zon

- Voegt alleen binnen het lokaal bevestigde algemene SG-profiel voor `response_unknown` het bewijs `fresh_residual_surplus` toe: na bestaande rust (standaard 900 s) gedurende 300 s minstens twee nieuwe oorspronkelijke verse rapporten met werkelijk resterend overschot vanaf `max(threshold_w, expected_power_w)`. Daarna geldt de bestaande gewone startvertraging (standaard 120 s) en volledige actuele vrijgave. Geen warmtepompcredit, oude samples of herstart als nieuw bewijs.
- Ontbrekende warmtepompvermogensmeting is aanvullend en geeft geen credit, compleet totaal of fictieve nul. De volledige conservatieve extra-vraagraming blijft binnen harde ruimte gereserveerd. Essentiële net/PV/batterij/fase/koel/contact/timerbronnen blijven vereist; terugkerende HP-bronnen worden op nieuwe actuele kwaliteit beoordeeld. Negatieve meting blijft ongeldig, zonder automatische tekenomkering.
- Uitsluitend voor Aquarea-presentatie gebruikt het gecontroleerde broncontract de actuele getypeerde providerpoll wanneer legacy-zoneobjecten nog een eerdere momentopname houden. Verse geregistreerde bindingen en HA-bronovereenkomst blijven vereist; onbekende/conflicterende context blijft onbekend. Geen providerobjectmutatie, native-/koelguardwijziging of herindeling van oude historie.
- Behoudt bewezen `no_uptake`, `native_completed`, `session_limit`, `profile_changed` en overige echte handmatige/communicatie-/veiligheidswachtstanden. Geen nieuwe quota, instellingen, causale warmteclaim of verlaging van fysieke grenzen.
- Behoudt beta.85-callbackfix, alle beta.84-tijdelijke Aan/Uit-/Auto-/deadline-/herstart-/startbufferregels, minimum20/import600/300 s, korte lokale lease, SG-only Panasonic, Wallbox-read-only, AEG-start/deadline en overige instellingen, modellen en historie. Een bestaande interne foutpauze blijft beschermd; volledige HA-herstart en browserrefresh blijven nodig.
- Bouwbasis: gepubliceerde beta.85 `c9b3a1cce40fa60301d6e7a3bced4351a6b9f8cf`, tree `166ca0498702ed2f1657880cc29da86ddcb920f7`. Eigen bewijs: `docs/TESTRESULTATEN_BETA86.md`; upgrade/behoud/rollback: `docs/BETA86_INSTELLEN.md`. Eerdere resultaten zijn geen beta.86-validatie.

## 1.0.0-beta.85 — herstel van tijdelijke SG-dispatchopruiming

- Herstelt een vroege terugkeer bij begrensde lokale SG-toestemming: alleen een niet-lege tijdelijke `before_on`-controle die door dezelfde aanroep is geplaatst wordt opgeruimd. Een nog niet vervangen bestaande controle blijft intact; volgende regelrondes krijgen geen ontbrekend-attribuutfout uit deze route. De oorspronkelijke finale veiligheidscontrole blijft gelden.
- Behoudt alle beta.84-bediening: tijdelijke Aan/Uit 30/60 min, absolute deadline, terugkeer naar Auto, oorspronkelijke sessiegrenzen/importtimer, vijfminutenbuffer van de inschakelklok, verse matching herstart, korte lokale lease en harde guards. Geen native Panasonic-write, gegevensreset of automatische opheffing van foutpauze.
- Upgrade vereist volledige HA-herstart en browser/app-herlading. Een bestaande interne foutpauze blijft beschermd: eerst de concrete fout controleren en Controle afronden, daarna bewust Automatisch regelen. Bron-/kaart-/geladen moduleversie moeten afzonderlijk worden gecontroleerd; bestandsinhoud bewijst geen geladen runtime.
- Bouwbasis: gepubliceerde beta.84 `e83bc7027454af1366a490977ddcac70f37a215d`, tree `8f20df320827c54cb43d6d643cf93e95137da91b`. Eigen beta.85-bewijs: `docs/TESTRESULTATEN_BETA85.md`; upgrade/behoud/rollback: `docs/BETA85_INSTELLEN.md`. Eerdere beta.84-resultaten zijn geen beta.85-validatie.

## 1.0.0-beta.84 — tijdelijke SG-bediening en rustige herstart

- Voegt Automatisch, Aan · 30/60 minuten en Uit · 30/60 minuten toe aan de warmtepompkaart en native HA-select. De absolute eindtijd wordt bewaard en keert bij afloop automatisch terug naar Automatisch; herstart begint de tijd niet opnieuw.
- De bestaande inschakelklok loopt tijdens een korte zachte zondip of tijdelijk ontbrekende/verouderde meting maximaal vijf minuten door. Zij start pas fysiek bij opnieuw verse complete vrijgave; nul resterend tijdens de onderbreking betekent wachten op herstel. Een langere onderbreking of bekende harde-/modus-/bindingblokkering reset. Ontbrekend is geen nul of bewezen wolk.
- Tijdelijk Aan is een bewuste SG-vraag die zonne-start, startvertraging, gewone rust, anti-herhaalbeleid en zachte importstop vervangt. Alle harde elektrische-, bron-, lokale timer-, profiel-, koel-, prioriteits-, eigendoms- en globale modusvoorwaarden blijven leidend. Een bestaande sessie houdt haar oorspronkelijke start, minimum en harde maximum; de gekozen duur garandeert geen contact- of compressorlooptijd.
- Een echte Home Assistant-herstart kan een matching nog AAN gemeld eigen contact met een volledig bevestigd beta.84-checkpoint en verse passende voorwaarden zonder onnodige UIT/AAN-cyclus voortzetten. Oude beta.83-journals zijn release-only; geen blinde oude AAN-replay, sessiereset of vernieuwde bronactualiteit. Gewoon integratie-unload, verwijderen en externe overname behouden hun veilige vrijgave.
- Terugkeer van tijdelijk Aan naar Automatisch behoudt een passende AAN zolang actuele automatische voortzetting geldig is; tijdelijk Uit onderdrukt uitsluitend de eigen SG-vraag tot haar eindtijd. Kaart, native select en beheerdersservice delen dezelfde gevalideerde mode-/duurroute.
- Behoudt de korte lokale 300 s-toestemming/60 s-vernieuwing, normale SG600/vijf minuten/minimum twintig minuten, SG-only Panasonic, read-only Wallbox, AEG start-only/deadline, bron-/doelweergave, PV-diagnose, instellingen, bindings, prioriteiten, modellen en oude historie. Geen native Panasonic-, heater-, programmasetpoint- of HA-installatiewrite.
- Bouwbasis: gepubliceerde beta.83 `39b52464ec14d22f61be888c828c2db2fc989774`, tree `0403a7678f933494405a8815937a3a1788d410c0`. Brongebonden tests/publicatiebewijs: `docs/TESTRESULTATEN_BETA84.md`; installatie/behoud/rollback: `docs/BETA84_INSTELLEN.md`. Niet uitgevoerde checks worden niet als geslaagd voorgesteld.

## 1.0.0-beta.83 — Aquarea-bronsemantiek, berekend SG-doel en consistente diagnose

- Read-only taakweergave herkent de gecontroleerde Aquarea 1.5.2/1.5.3 met aioaquarea-ng 1.3.1, waarin globale OFF uit een presetveld kan ontstaan. Alleen verse getypeerde pomp-, richting-, zone- en tankvelden ondersteunen een passende afleiding; onbekende providers en oude/optimistische data geven geen uitzondering. Geen upstream-object-, leer- of SG-guardwijziging.
- Nieuwe lokaal bevestigde SG capaciteit 1-tapwaterwaarde berekent een doel uit het verse gewone Panasonic-doel. Werkelijk gemeld contact blijft apart: AAN toont berekend SG-doel, UIT de vergelijking voor bij AAN. Geen aparte native doelterugmelding vereist voor de formule, geen native instelling/afronding/grens afleiden, geen huidige factor op oude geschiedenis.
- Onderzoek houdt eerdere beoordeling en actuele bronwaarneming afzonderlijk en samenhangend. Gewone nieuwe meterberichten worden niet als gewijzigde bronidentiteit of policy voorgesteld. Ongeldige/nul/sentinel forecastuitgifte blijft onbekend; vooruit-PV-scores onderscheiden daglicht en nacht met eigen populaties en foutmaten.
- Openbaar upstream-register bewaart vaste commits, actuele releases/PR's en de afzonderlijke geautoriseerde wekelijkse ontwikkeltaak. Geen achtergrond-AI of automatische provider-/apparaatupdate in de integratie.
- Behoudt SG600/vijf minuten/minimum twintig minuten, korte leases en alle harde guards, SG-only Panasonic, read-only Wallbox, AEG start-only/deadline, instellingen, bindings, prioriteiten, modellen en oude historie. Nieuwe aanvullende doel-/diagnosevelden vragen behoud van de volledige privéback-up bij rollback naar oudere code.
- Bouwbasis: gepubliceerde beta.82 `a1b051d9c780ba1027ee48c261c9fafa2388f561`, tree `6e5205c1d3acc800b60551e68d8bd78f63e797b0`. Brongebonden tests/publicatiebewijs: `docs/TESTRESULTATEN_BETA83.md`; installatie/behoud/rollback: `docs/BETA83_INSTELLEN.md`; openbare bronnen: `docs/UPSTREAM_BRONNEN.md`. Alleen volledig geïmplementeerde geteste voorstelbetekenissen krijgen vertrouwde release-/digeststatus.

## 1.0.0-beta.82 — werking herkennen, SG-contactbalk en boilerwaarden

- Eén afzonderlijke read-only bedrijfsweergave voor Verwarmen, Boiler opwarmen, Koelen en Ontdooien. Verse werkelijke Panasonic-actie blijft taakbewijs; ontdooien houdt voorrang. Exacte tankroute plus actieve toegewezen voeding kan tankopwarming afleiden; een gekozen verwarmings-/koelstand vereist daarnaast verse expliciete tankrust en actieve hoofdvoeding.
- Een bruikbare deelmeting kan presentatie ondersteunen zonder onbekend totaal, energie of conservatief leer-/SG-bewijs compleet te maken. Elektrische ondersteuning staat aanvullend naast de primaire taak en vervangt die niet. Oude opgeslagen taakperioden worden niet heringedeeld of teruggevuld.
- Warmtepompgeschiedenis krijgt een eigen SG-contactbalk AAN/UIT/ONBEKEND op dezelfde tijdas, met oorspronkelijke bevestiging en afloop. Aanvraag, contact en ontvangen SG blijven apart; herstart of oud bewijs geeft geen fictieve voortzetting.
- Huidige en gewenste gewone boilerwaarde staan bij de geschiedenis. Historische temperatuur-/doelpunten behouden oorspronkelijke brontijd en meetgaten; geen huidig doel op een vorige dag, effectief SG-/hygiënedoel of bewezen sterilisatie afleiden.
- Behoudt 600 W/vijf minuten/minimum twintig minuten, korte leases, alle harde guards, SG-only Panasonic, read-only Wallbox, AEG start-only/deadline, instellingen, bindings, prioriteiten, modellen en eerdere historie. Nieuwe aanvullende opslag vergt behoud van een volledige privéback-up bij rollback naar oudere code.
- Bouwbasis: gepubliceerde beta.81 `8083e3647e7bb0e09620da8194dd2ca9e157afe6`, tree `46d3f51af9b1d3dcdb6bcccbfac47a874aa6c92f`. Brongebonden tests/publicatiebewijs: `docs/TESTRESULTATEN_BETA82.md`; installatie/behoud/rollback: `docs/BETA82_INSTELLEN.md`. Geen fysieke apparaatacceptatie of compressor-/levensduurbewijs uit softwareproeven.

## 1.0.0-beta.81 — SG-onderzoek, oorspronkelijke tijden en controleerbare historie

- Herstelt de bewezen tijdtypefout op de echte runtime-grens naar SG-onderzoek; de bestaande warmtepompgeschiedenis houdt haar aware datumtype. Nieuwe sessies worden werkelijk onderzocht, zonder oude ontbrekende sessies als complete registratie terug te vullen.
- Bewaart een begrensd historisch onderzoekscheckpoint met expliciete onderbreking en onbekende vergelijkbaarheid. Controllerafsluiting, oorspronkelijk contactbewijs en concrete transportfase blijven afzonderlijk; geen actieve cursor, lease, opdracht, retry of eigendom wordt hersteld.
- Voegt een read-only Wallbox-brondossier en net/PV-coherentiediagnose met oorspronkelijke tijden en onvolledige bron-/producentdekking toe. Onbekende afhankelijkheden blijven onbekend; geen tekenomkering, nulcorrectie, heartbeat, binding of stale-versoepeling.
- Maakt per PV-kwartier geldige/afgekeurde onderdelen en redenen inspecteerbaar. Houdt oorspronkelijke forecastuitgifte, lokale ontvangst en vooruit vastgelegde horizonvergelijking apart. Bestaande PV-modellen, planner en leercriteria veranderen niet.
- Toont een native tank-/programmatijdlijn en afzonderlijke korte elektrische activiteitsweergave naast ruwe historie. Gewoon doel, effectief doel en native resultaat houden hun bewijsgrenzen; geen compressor- of sterilisatiebewijs uit alleen watts of temperatuur.
- Behoudt SG600 W/300 s/minimum1200 s, alle harde guards, beta.80-provider-/koelcorrecties, AEG-deadline, Wallbox-read-only, instellingen, modellen, tickets en historie. Geen extra installatie, dependency of apparaatwrite.
- Bouwbasis: gepubliceerde beta.80 `cc700aa26bc26e35d310225e24b4737498230901`. Brongebonden tests/publicatiebewijs: `docs/TESTRESULTATEN_BETA81.md`; installatie/behoud/rollback: `docs/BETA81_INSTELLEN.md`. Alleen volledig geïmplementeerde geteste voorstelbetekenissen krijgen een vertrouwde releasebadge.

## 1.0.0-beta.80 — betrouwbare Aquarea-bedrijfsstand en gerichte SG-koeldiagnose

- Herstelt de programme-uitlezing van de ondersteunde oudere Aquarea-provider naast de moderne runtime_data-route. Exacte entry/device/zone-identiteit en een nieuwe geslaagde getypeerde providerpoll blijven vereist; cached startup, foutpoll en lokale optimistische verandering geven geen nieuwe toestemming.
- Onderscheidt in SG-details werkelijk koelbedrijf, ontbrekende/verouderde geconfigureerde bronnen, onbekend AUTO-programma, conflicten en lokale condensbevestiging. Bronverval blijft zichtbaar zonder nieuw HA-schermbericht; diagnosevelden zijn uitsluitend uitlezen.
- Legt met afzonderlijke regressies vast dat geplande, actieve of onbekende sterilisatiemeldingen geen SG-start, verlenging of eigen contact blokkeren; echte bron-/koel-/elektrische voorwaarden blijven gelden.
- Behoudt de bestaande koelvoorwaarde, instellingen, SG-percentages/koelwaarde, korte leases, SG600/5 min/minimum20, elektrische grenzen, afwasdeadline, APP-aanvragen, modellen en historie. Geplande of actieve sterilisatie is geen afzonderlijk SG-veto. Geen automatische condensbevestiging, nieuwe bronbinding, extra installatie of tweede regelaar.
- Bouwbasis: gepubliceerde beta.79 `1aab2043fa7a446e3f814bf515e4e9480a1cd6a2`, tree `c3025c593ac2185d2b9c8062dcf7d0e4d3dfe169`, main-run `38256645498`. Nieuwe installatie/behoud/rollback: `docs/BETA80_INSTELLEN.md`; brongebonden controles/publicatiebewijs: `docs/TESTRESULTATEN_BETA80.md`.

## 1.0.0-beta.79 — brede code-audit en herstel van gereproduceerde fouten

- Toont bij een wachtend toestel het werkelijk toegewezen startvermogen apart van actueel overschot, filter, toekomstige beschermde cycluspieken, eerdere toewijzingen en elektrische ruimte. Een reeds apart gereserveerde onbemeterde afwaspiek telt bij toestel-/deadline-/batterijdispatch één keer; de bestaande cyclusbuffer blijft gelden.
- Toetst batterijopdrachten die import verhogen vóór en na opslag aan actuele vaste net-, kwartier- en ingeschakelde fase-importgrenzen, inclusief nog niet gemeten eigen verplichtingen. De bestaande neutrale vrijgave en fasebeleidskeuze blijven behouden.
- Beschermt alle gekoppelde/geregistreerde AEG-uitgangen tegen generieke en geneste scripts; alleen de actuele native START-route gebruikt haar eigen duurzaam verbruikte, brongebonden aanvraag. Onleesbare START-opslag blijft exact bewaard en geeft geen nieuwe toestemming. Toekomstige of extreme APP-rapporttijden kunnen geen actuele START bevestigen.
- Finaliseert onzekere/geannuleerde SG-opdrachten zonder blind herhalen. Aantoonbare handmatige timerovername blijft beschermd; ontbrekende timergegevens blijven onzekerheid. Geldige numerieke SG-teksten worden alleen in de gekopieerde runtimeweergave naar hun bestaande getalswaarde genormaliseerd.
- Behoudt ook onbekende advies- en warmtepompmodelschema’s exact; consumer-/analysesluiting annuleert oude opslagcallbacks. Toekomstige analysetelemetrie geeft geen verzonnen meetdekking. README-configuratie bewaart volgende secties; publicatietools stoppen op iedere native fout en weigeren afwijkende fetch-/pushbestemmingen.
- Controleert gewone vermogensverhogingen opnieuw vóór verzending en na asynchrone opslag, met actuele net-/fase-/kwartierruimte, bronnen, apparaatvoorwaarden, APP-aanvraag en toestemming. Een aantoonbaar niet-verzonden intent wordt gericht ingetrokken; een onzekere werkelijk verzonden opdracht krijgt geen blind retry. Batterijopdrachten bewaken dezelfde veranderde uitvoeringscontext zonder nieuw actuatorrecht.
- Respecteert handmatige SG-contact-/timerwijzigingen tijdens transportvoorbereiding en hernieuwing. Ontbrekende startup-evidence kan bij een later echt rapport alsnog één passende vrijgave ondersteunen, zonder oude AAN-replay. Disabled native bronnen worden niet opnieuw als actueel taakbewijs gebruikt; native UIT, sterilisatie en afgeleide taak behouden dezelfde bewijsgrenzen in presentatie/leren/export.
- Handhaaft de read-only Wallboxgrens ook wanneer monitoring uit staat, bij native geregistreerde laderactuators en via indirecte gewone/batterijscripts. Laadprofielen weigeren ongeldige booleans, niet-eindige of geschatte/restored bronwaarden; terugvalwaarden worden niet als live bevestiging voorgesteld.
- Valideert volledige plannerslots tegen venster en deadline, respecteert uitgeschakelde prijsoptimalisatie, voorkomt dubbele zonallocatie aan lagere toestellen en berekent de zachte piekpenalty naar slotduur. Nieuwe cyclusprofielen vereisen gemeten dekking; faseherkenning gebruikt geen verdwenen/bijkomende meter als geïsoleerd bewijs. P90-profielen blijven aan de actuele apparaatbinding gekoppeld.
- Begrensde restore houdt geldige modelvelden en historie bruikbaar, zonder booleans of niet-eindige waarden tot geldig vermogen te maken. Onbekende versiegebonden kosten-, PV- en besparingssnapshots blijven privé opgeslagen en worden niet door lege actuele modellen overschreven. Onleesbare bestaande historie-/analyse-/adviesopslag wordt niet stil vervangen.
- Begrensde zonneboekhouding schrijft niet meer energie aan PV toe dan gemeten zon na export; onverklaarde geregelde energie staat apart. Directe-PV-kosten integreren de werkelijk positieve bijdrage bij een tussentijdse nuldoorgang zonder verzonnen besparing.
- Valideert gewiste optionele bronvelden vóór opslag tegen de werkelijk gekozen waarden. Een gewone plannerwijziging behoudt verborgen bestaande instellingen, waaronder `joint_optimisation=False`. Wachtende PV-/leer-/prioriteits-API-acties en exports controleren de runtime na wachten opnieuw.
- Bewaart historische bronherkomst bij dezelfde verbruiker na rebind. Niet-beheerders hebben volledige leesrechten op actuele en historische bronnen nodig; oude historie zonder betrouwbare oorspronkelijke herkomst blijft behouden en voor beheerders toegankelijk. Publieke HA-diagnostiek bevat generieke samenvattingen/tellingen zonder geneste apparaatnamen of bron-ID’s.
- Verwerpt late browserantwoorden na sluiten, herladen of contextwijziging, bewaart actuele rapport-/popupcontext en behandelt ongeldige scalars als onbekend. Een tijdens een lopende aanvraag verwijderde instellingenpopup sluit ook haar native dialoog, zodat opnieuw openen bruikbaar blijft. Concrete foutmeldingen onderscheiden opslag-/herkomstproblemen van bestandsgrootte. Meldingstransport mag de regelcyclus niet laten crashen.
- Behoudt geldige instellingen, bronbindings, prioriteiten, APP-tickets/deadlines, PV-factoren, modellen, onderzoeken, adviesrapporten en historie. Panasonic blijft SG-only, Wallbox read-only en AEG maximaal één native START. SG600/5 min/minimum20, korte leases en alle harde guards blijven leidend. Geen extra installatie, controller of algemene gegevensreset.
- Bouwbasis: gepubliceerde beta.78 `8fadcad54d2b7f9d792f2d09d0e107c44c8ffae5`, tree `e72d89f67aa10087eda9b8aaf8b3fb85feb81eec`; vijf brongebonden gates en vier release-assets gecontroleerd in main-run `38231547557`. Nieuwe auditdekking: `docs/AUDIT_BETA79.md`; exact nieuw software-/publicatiebewijs: `docs/TESTRESULTATEN_BETA79.md`; installatie/behoud/rollback naar beta.78: `docs/BETA79_INSTELLEN.md`. Oudere resultaten bewijzen geen beta.79-validatie; deze audit garandeert geen afwezigheid van alle mogelijke fouten of hardwareproblemen.

## 1.0.0-beta.78 — afwasdeadline zonder zonnevoorwaarde

- Staat voor een geldige vastgelegde APP-startdeadline netstroom toe, ook zonder zonneoverschot en bij oudere `solar_only`-/`allow_grid=False`-vlaggen. Zonne-stabiliteit, zonne-Wallboxvoorkeur, prijsplanning of lage batterij-SoC mogen deze deadline niet uitstellen. De realtime APP-deadline gaat vóór uitstellend planneradvies; geen automatische configuratiewrite.
- Behoudt de oorspronkelijke geplande dag, deadline en bronbindings van bestaande aanvragen. Een codeupdate of reload maakt geen nieuwe belading, verschoven deadline of tweede START.
- Bewaart alle harde net-/fase-/kwartier-/vermogensgrenzen, bronbetrouwbaarheid, deur-/apparaatvoorwaarden, Pauze/regelmodus en pending/settling. Een nog niet verzonden start wordt binnen de bestaande grace opnieuw beoordeeld, standaard 120 minuten met behoud van expliciete waarden. Een al verzonden onzekere START wordt nooit blind herhaald.
- Benoemt de concrete net-/vermogensblokkering bij onvoldoende actuele ruimte, met benodigde en bruikbare watts. Andere concrete bron-/apparaat-/handmatige-/foutredenen blijven intact. Een in dezelfde regelronde geldige geselecteerde START veroorzaakt geen nieuw vals gemiste-deadlinealarm.
- Verwijdert de achterhaalde deadlinewaarschuwing bij een passende nieuwe native Running-bevestiging voor dezelfde aanvraag en bewaart de verbruikte aanvraag met oorspronkelijke deadline en beschikbare startcontext bij de lopende beurt. Een verzend-/waarnemingstijd wordt geen bewezen fysieke starttijd; de beurt wordt niet opnieuw gestart of onderbroken.
- Behoudt PV-kalibratie/namiddagdiagnose uit beta.77, gezamenlijke planner, batterijadvies, executorbeveiliging, onderzoek, adviesupload, modellen, tickets en historie. Panasonic blijft SG-only, Wallbox read-only; SG600/5 min/minimum20 en alle harde guards blijven staan. Geen extra installatie, tweede controller of gegevensreset.
- Bouwbasis: gepubliceerde beta.77 `1e40d95632c6c301ac9fb88cf44cd08a4df73ed4`, tree `22a945a9a26595b9734e40f351916aec19cdcb96`. Nieuw brongebonden bewijs: `docs/TESTRESULTATEN_BETA78.md`; installatie/behoud/rollback naar beta.77: `docs/BETA78_INSTELLEN.md`. Oudere resultaten of screenshots bewijzen geen beta.78-validatie of oorzaak van een historische startvertraging.

## 1.0.0-beta.77 — terugkerende PV-overgangen en inzicht per kwartier

- Behoudt zonnestand-/tweemaandsseizoenvakken en kwartierfallback; voegt geen vaste 16:00-regel toe. Alleen volledig verse, geldige en complete kwartieren zonder clipping kunnen een snelle overgang als kandidaat bewaren.
- Vraagt herhaling op de bestaande minimumhoeveelheid verschillende vergelijkbare dagen, normaal minstens vijf, met consistente richting, overgangsfase en stabiele niveaus ervoor/erna. Een kandidaat is geen bewijs van een boom of uitgesloten bewolking.
- Behoudt bestaande kalibratietoestemming, presets en factorgrenzen; normaal maximaal ±0,05 wijziging per leerdag met factorondergrens 0,35. Uitgeschakelde functies en bewuste keuzes blijven gerespecteerd.
- Voegt het optionele begrensde en gevalideerde `edge_evidence`-veld binnen bestaande versie-1-opslag toe zonder bestaande bins/factoren te resetten of oude historie achteraf tot overgangsbewijs te maken.
- Toont `factor_details` en de lokale periode 15:00–18:00 per kwartier in PV-diagnose, met factor, ruwe/gecorrigeerde voorspelling, relevante vergelijkbare dagen en de reden voor toepassing of behoud. Globale leerdagen zijn geen bewijs voor elk afzonderlijk kwartier.
- De bestaande planner blijft de volledige gecorrigeerde curve binnen zijn horizon gebruiken. Gezamenlijke planning, batterijadvies, onderzoek, adviesupload, histories, SG600/5 min/minimum20, alle harde guards, Panasonic SG-only en read-only Wallbox blijven behouden. Geen extra installatie, actuator- of beleidswijziging.
- Bouwbasis: gepubliceerde beta.76 `da26ee3c5b4920b3d6526a2138dca1e839484264`, tree `f552cc3a9ea63cd758d96a34fe7eace52613e5e4`. Nieuw brongebonden bewijs: `docs/TESTRESULTATEN_BETA77.md`; installatie/behoud/rollback naar beta.76: `docs/BETA77_INSTELLEN.md`. Oudere resultaten gelden niet als beta.77-validatie.

## 1.0.0-beta.76 — ingebouwde gezamenlijke toestelplanning

- Voegt een dependencyvrije gezamenlijke verbeterstap toe na de bestaande prioriteitsplanning. Begrensde verschuivingen en uitwisselingen vergelijken de volledige voorspelde huishoudelijke import-/exportkost plus zachte piekpenalty; alleen een gevalideerde verbetering wordt overgenomen.
- Behoudt minstens de al ingeplande energie per toestel, centrale voorrang, vensters, deadlines, bestaande nettoestemming en lopende beschermde cycli. Geen globale MILP-optimaliteitsclaim of gegarandeerde werkelijke besparing.
- Rekent buiten de HA-eventloop met een geïsoleerde momentopname en maximaal één lopende berekening. Gewijzigde configuratie en afgesloten runtime maken resultaten ongeldig; fout of ontbrekende verbetering valt terug op het bestaande bruikbare plan.
- Voegt `joint_optimisation` toe, standaard aan. Uitschakelen slaat alleen de gezamenlijke verbeterstap over. Geen EMHASS-pakket, externe solver, add-on, aparte dienst of handmatige dependency-installatie.
- Rekent het afzonderlijke batterijadvies chronologisch door met SoC, capaciteit, aparte laad-/ontlaadgrenzen en de bestaande ingestelde roundtrip-efficiëntie, standaard 80% zonder passende ingestelde waarde. Geen toekomstlenen, netladen, batterijopdracht of gezamenlijke toestel-plus-batterijoptimaliteitsclaim; de aparte batterij-what-if behoudt haar instellingen.
- Behoudt Panasonic SG-only, autonome read-only Wallbox, AEG-startbescherming, SG600/5 min/minimum20, alle harde guards, configuratie, modellen, tickets, onderzoek, geschiedenis en adviesupload. Geen actieve thermische Panasonic-planning.
- Bouwbasis: beta.75-commit `289bfc27ff486028bc69037b3d97ef4e771b12ff`. Actueel brongebonden software-/publicatiebewijs: `docs/TESTRESULTATEN_BETA76.md`; installatie/behoud/rollback naar beta.75: `docs/BETA76_INSTELLEN.md`. Eerdere tests of publicatie bewijzen geen beta.76-validatie.

## 1.0.0-beta.75 — automatisch lokaal onderzoek met onderbouwde voorstellen

- Beoordeelt lokaal de bestaande warmtepompmeters, Wallboxsessiebron, PV-voorspelling en toestelmetingen. Per onderwerp: status, beschikbaar bewijs, mogelijke oorzaken als hypotheses, concrete voorstellen en een volgende actie.
- Herbeoordeelt de vier brononderwerpen maximaal eenmaal per minuut en bewaart begrensde voortgang. Alleen nieuwe werkelijke bruikbare bronrapporten leveren nieuwe meterwaarnemingen; herhaalde uitlezing, reload en oude/restored rapporten vormen geen nieuw bewijs.
- Voegt een afzonderlijke read-only SG-beoordeling toe met de bestaande minimum-/wolkenbufferinstellingen en grenzen van het beschikbare sessie-/reactiebewijs. Oude sessies valideren geen nieuwe timers; watts of contactstand bewijzen geen causale extra SG-opname.
- Toont onderzoeksstatus en voorstellen onder Meetkwaliteit en neemt ze mee in een bewuste lokale export. Niet-logische geïmporteerde adviezen tonen hun categorie zonder een toegepaste instelling of opgelost onderzoek te claimen.
- Behoudt importbuffer 600 W/5 min, minimum twintig minuten, zonne-resetgrens 300 W, korte leases, alle harde guards en SG-only actuatoreigendom. Geen automatische meterreparatie, tekenomkering, sensorkoppeling, instellingenwrite, softwareontwikkeling of upload.
- Behoudt Panasonic-native instellingen, overige apparaten, configuratie, modellen, tickets en geschiedenis. Bouwbasis: gepubliceerde beta.74 `0f7e35e1f894a8706ccb5aa744a20db61a5b61ed`, alle vijf gates plus Publish en vier teruggedownloade assets gecontroleerd. Nieuwe brongebonden bewijzen: `docs/TESTRESULTATEN_BETA75.md`; installatie/behoud/rollback naar beta.74: `docs/BETA75_INSTELLEN.md`.

## 1.0.0-beta.74 — gerichte diagnose van wachten, bronkwaliteit en bedrijf

- Verbergt een herhaalde laag-zon-resetcountdown nadat de lage zonne- of rustige native resetfase al bevestigd is. Werkelijk lopende teruggekeerde-zon/native bevestiging en startvertraging blijven apart. Controllerrolling bewijs, timers, guards en starttoestemming blijven gelijk.
- Benoemt oude/onbekende/ongeldige gekoppelde Wallboxsessiebronnen als concrete vraagoorzaak. Geen stale-grensverlenging, Full Solar-aanname, extra EV-krediet of Wallboxwrite.
- Houdt native ruimte-/zone-UIT binnen het gemelde bereik. Bij onvolledig warmtepomptotaal en onbewezen globaal UIT blijft de bedrijfsweergave onbekend; geldige deelwaarde nul is geen verzonnen totaal. Native taakovergangen bewijzen geen causale SG-energie of compressorbedrijf.
- Behoudt de 600 W/5 minuten wolkenbuffer met minimum 20 minuten, zonne-resetgrens 300 W, korte veilige leases, harde guards, één SG-uitgang, Panasonic-native instellingen, alle apparaten, modellen, tickets en geschiedenis. Geen meter-tekenomkering of fysieke storingsdiagnose.
- Bouwbasis: gepubliceerde beta.73 `37729bce6dc679e8b18bea6a5f44c9d2348f5aab`, alle vijf gates plus Publish en vier teruggedownloade assets gecontroleerd. Nieuwe software-/publicatiebewijzen: `docs/TESTRESULTATEN_BETA74.md`; installatie/behoud/rollback naar beta.73: `docs/BETA74_INSTELLEN.md`.

## 1.0.0-beta.73 — 600 W-wolkenbuffer gedurende vijf continue minuten

- Voegt een afzonderlijke `import_threshold_w` toe, standaard 600 W. Gewone actueel gemeten netafname moet daar strikt boven blijven gedurende standaard 300 s; op of onder de grens vervalt de lopende tekorttimer.
- Laat de tekorttijd samenvallen met minimum20: vanaf minuut 18 pas minuut 23; eerder voltooide vijf minuten kunnen bij minuut 20 al gelden. Minimumafloop zonder tekort is geen verplichte stop.
- Vernieuwt korte lokale leases veilig tijdens geldige wolkenwachttijd, ook na het minimum, zonder relaiscyclus. Harde guards, geverifieerde native beëindiging, handmatige overname, transport/leasefouten en het behouden hardmaximum blijven vroeg vrijgeven.
- Houdt `hysteresis_w` apart als behouden zonne-resetgrens, standaard 300 W. Zonder nieuwe importoptie wordt alleen de oude standaardcombinatie 300 W/60 s effectief 600 W/300 s; andere oude beleidscombinaties en expliciete nieuwe importwaarden blijven behouden. Runtime-normalisatie doet geen optieswrite of gegevensreset.
- Behoudt minimum vanaf bevestigde AAN, hardmax-/ACK-/opslag-/netwerkgrenzen, alle apparaten, Panasonic-native instellingen, modellen, tickets en geschiedenis. Geen compressor- of levensduurgarantie.
- Bouwbasis: gepubliceerde beta.72 `060249c6aa44656d8ecac119df5316e0bcb6437a`, alle vijf gates plus Publish en vier teruggedownloade assets gecontroleerd. Nieuwe software-/publicatiebewijzen: `docs/TESTRESULTATEN_BETA73.md`; installatie/behoud/rollback naar beta.72: `docs/BETA73_INSTELLEN.md`.

## 1.0.0-beta.72 — minimale SG-aanvraagduur van twintig minuten

- Voegt `min_session_s` toe, standaard 1200 s vanaf bevestigde contact-AAN. Gewone aanhoudende netafname stelt vrijgave uit tot dit effectieve minimum; de bestaande tekortvertraging loopt intussen door, zonder verplichte extra 60 s daarna.
- Vernieuwt tijdens uitsluitend deze minimumwacht de korte lokaal aflopende toestemming veilig zonder UIT/AAN-cyclus. Geen lokale twintigminutentimer, minimumreset door vernieuwing of nieuwe minimum-/AAN-toestemming bij reload.
- Behoudt alle vroege harde bron-/elektrische-/batterij-/koel-/prioriteits- en transportvrijgaven, handmatige overname, Pauze, geverifieerde native voltooiing, bevestigd geen extra opname en het harde maximum. Het effectieve minimum is hoogstens de na bevestigde AAN resterende maximumtijd; een eerder korter maximum wordt niet verhoogd.
- Alleen een ontbrekende nieuwe optie krijgt de standaard. Expliciete minimumwaarden inclusief nul, alle overige instellingen, Panasonic-native percentages/koelwaarden, één SG-uitgang, apparaten, modellen, tickets en geschiedenis blijven behouden. De minimumduur betreft geen compressorlooptijd.
- Bouwbasis: gepubliceerde beta.71 `03ff51bfbe710eb9d20e40834b703fc68febf85e`, alle vijf CI-gates plus publicatie en vier teruggedownloade assets gecontroleerd. Actueel software-/publicatiebewijs: `docs/TESTRESULTATEN_BETA72.md`; installatie/behoud/rollback naar beta.71: `docs/BETA72_INSTELLEN.md`.

## 1.0.0-beta.71 — afzonderlijke SG-wachtfasen en juist historiekvenster

- Toont de bestaande 300 seconden bevestiging van een nieuwe SG-zonneperiode of native aanleiding apart van de ingestelde startvertraging. Details benoemen bewijsfase, rapporten en actualiteit. Een verlopen bevestigingsteller blijft wachten op het passende nieuwe eindrapport; nul startvertraging wacht op de bestaande actuele beoordeling. Renderen geeft geen starttoestemming.
- Corrigeert het warmtepompdeel van de privé-analyse-export: de echte bewaartermijn blijft dertig lokale kalenderdagen, los van de gevraagde 1, 24 of 168 uur. Alle overlappende lokale datums worden opgenomen, ook bij lokale middernacht en 23/25-uursdagen.
- Benoemt volledige geregistreerde kalenderdagtotalen en gedeeltelijke grensdatums expliciet. Geen evenredige energieknip, ingevulde meetgaten of gewijzigde opslagretentie; alle exportonderdelen gebruiken hetzelfde eindtijdstip.
- Behoudt SG-timings, bron-/koel-/fase-/net-/voorrangsgrenzen, de ene toegewezen SG-uitgang en Panasonic-only native regeling. Instellingen, bevestigingen, overige apparaten, APP-tickets, modellen, geschiedenis en userfiles blijven staan.
- Bouwbasis: gepubliceerde beta.70 `630b0f3d260b0af91fbbcb81392eb903485f82e9`, alle vijf CI-gates plus publicatie geslaagd. Nieuwe uitvoeringsbewijzen horen in `docs/TESTRESULTATEN_BETA71.md`; installatie en rollback naar beta.70 in `docs/BETA71_INSTELLEN.md`.

## 1.0.0-beta.70 — lokale warmtepompgeschiedenis

- Voegt een afzonderlijke lokale warmtepompgeschiedenis over maximaal dertig HA-kalenderdagen toe. De Geschiedenis-popup toont gekozen dag, geregistreerde activiteit/starts/stops, taakperioden, meetdekking en 7/30-dagenbalken. Native, afgeleide en onbekende taken blijven herkenbaar; de popup blijft tijdens verversen open en bedient niets.
- Integreert uitsluitend de gehele warmtepompenergie tussen complete actuele bevestigde exclusieve metingen van dezelfde binding, met maximaal dertig seconden waarnemingsafstand. Nul blijft nul; oude/onvolledige/negatieve/geschatte of overlappende meting, gaten, herstart en bronwijziging leveren geen verzonnen energie of doorlopende sessie.
- Bewaart SG-aanvraag, gemelde contactstand en echte ontvangen SG-status afzonderlijk. Activiteit is geen compressorlooptijd; samenloop bewijst geen extra SG-kWh, energie per taak, COP of causale besparing.
- Gebruikt nieuwe aparte HA-opslag en on-demand alleen-lezen details met bestaande bronleesrechten. Registratie begint na installatie; bestaande verbruikerhistorie, modellen, analyse, tickets, instellingen en userfiles blijven behouden. Onleesbare of onbekende opslagschema's worden niet stil overschreven.
- Behoudt autonome Panasonic-regie, uitsluitend één bestaande SG-uitgang en de beta.69-startbijdrage, fysieke grenzen, Wallboxvoorrang, lease-/commandobescherming en alle andere apparaatfuncties. Geen nieuwe verplichte sensor of configuratiemigratie.
- Bouwbasis: gepubliceerde beta.69 `99249a68863432bec3e0a86081a5c218ed7ad400`. Actuele validatie staat in `docs/TESTRESULTATEN_BETA70.md`; installatie/behoud/rollback naar beta.69 in `docs/BETA70_INSTELLEN.md`.

## 1.0.0-beta.69 — warmtepompzon voor SG, taak- en bronbewijs

- Telt voor de SG-startdrempel de actuele complete bevestigde warmtepompbijdrage mee in de PV-begrensde zonnebalans. Een draaiende warmtepomp hoeft de volledige drempel niet opnieuw als extra injectie te hebben. Werkelijk restoverschot blijft afzonderlijk; actuele import, batterijontlading en beschermde reserves worden verwerkt. Oude/onvolledige/overlappende meters krijgen geen credit. Bestaande SG-drempel en aparte conservatieve extra-vraagraming blijven staan.
- Handhaaft actuele P1, vaste import-, fase- en kwartiergrenzen voor de volledige mogelijke extra SG-vraag; HP-credit vergroot geen elektrische capaciteit. Een eigen read-only SG-Wallboxprioriteitsguard voorkomt EV-overname, onafhankelijk van rechten van gewone lasten. Definitieve dispatch herleest actuele bronnen/Wallbox; lagere eigen lasten leveren pas na bevestigde UIT en nieuwe meting vrij vermogen.
- Scheidt gezamenlijke startbijdrage van echte restinjectie voor nieuwe-zonneperiodebewijs, tekort/vrijgave en vernieuwing; geen constante-HP/reload-herstartlus, contactpulsen of Panasonic-writes.
- Onderscheidt DeviceAction OFF voor ruimtebedrijf van geverifieerd globaal UIT. Alleen eenzelfde verse getypeerde poll met main OFF, tank ON en WATER plus complete verse actieve hoofdmeting/passende tankroute kan Boiler opwarmen afleiden. Ruwe melding/bereik blijven in Details/export; globale UIT, onbekend bereik, conflicten, ontdooien, oude/partiële en heater-only blijven begrensd. SG-native/koelcontext blijft ongewijzigd.
- Scheidt gekozen programma, native taak en afgeleide taak in classificatie, sampling en leren. Afgeleide voorbeelden blijven begrensde diagnose; nieuwe stabiele bevestigde overgangen krijgen eigen gevalideerde modelpools. Oude voorbeelden/dagen blijven bewaard zonder ontbrekende herkomst als bevestigd te behandelen. Geen historische backfill, modelreset of geleerd vermogen in realtime netruimte.
- Bewaart echte rapportagetijd, tijdsoort, eenheid, oorspronkelijke waarde en concrete afkeurreden per vermogensbron. Gemeten nul blijft onderscheiden van ontbrekend/oud/negatief/ongeldig. Details en nieuwe geschiedenis/export houden dit bewijs; Recorder krijgt geen zware herhaalde kwaliteitskopieën.
- Toont theoretisch kwartierbudget apart van werkelijk begrensde instantane elektrische ruimte en concrete SG-blokkeerredenen. Verouderde broninformatie verliest ook zonder nieuw HA-event zijn actuele claim.
- Registreert vier exact inhoudgebonden generieke logische voorstellen als geïmplementeerd vanaf beta.69. Een rapportupload verleent geen code-/instellings-/bedieningsrecht; privé-exportidentiteiten en huishoudelijke metingen komen niet in publieke code/pakketten.
- Behoudt instellingen, gebruikersvolgorde, bevestigingen, overige apparaten, APP-tickets, modellen, historie en userfiles. Bouwbasis beta.68, commit `bb8852d6516fd6df4b79a5dac79263648b2e4499`; nieuwe tests in `docs/TESTRESULTATEN_BETA69.md`, installatie en rollback naar beta.68 in `docs/BETA69_INSTELLEN.md`.

## 1.0.0-beta.68 — dynamische warmtepomptaak en compacte kaart

- Leidt Verwarmen of Koelen af uit complete actuele gevalideerde meting, verse actieve hoofdvoeding en passende verse eenduidige gekozen verwarmings-/koelcontext. Een afzonderlijke cloud-idle/rustmelding verdringt die afgeleide taak niet meer; expliciete actuele UIT of oude niet gespecificeerde inactiviteit geeft deze idle-afleiding niet. De oorspronkelijke native melding blijft in Details/export. Een werkelijke tapwater-/ontdooitaak houdt voorrang en bestaande tankroute-afleiding blijft behouden. Watts of gekozen stand alleen, partiële/oude/conflicterende gegevens en heater-only geven geen afgeleide ruimtefunctie.
- Maakt de warmtepompweergave in Overzicht, Toestellen en Warmtepomp compacter. Taak, voedingswaarden, bijverwarming en de gemelde SG-contactstand blijven duidelijk; uitgebreide bronuitleg, profielaannamen en onzekerheden staan in Details/export. Korte taaklabels zijn Verwarmen, Koelen, Boiler opwarmen en Ontdooien met alleen Afgeleid voor een afleiding. Compressor-/native bronbewijs blijft afzonderlijk behouden, zonder meteractiviteit tot warmteproductie of SG-ACK te maken.
- Behoudt automatisch gebruikte bestaande koppelingen en de standaard 200 W zonder nieuwe gebruikersinvoer. Animaties, Verminderde beweging, incomplete/nulmeting, SG-mismatchwaarschuwing, ontvangen SG alleen bij echte verse bron en stabiele open Details behouden hun betekenis.
- Behoudt de complete beta.67-analyseflow: Meetkwaliteit, Analyse nodig, éénklikexport van de beschikbare zeven dagen, exact bron-/bevindingrevisiegebonden read-only antwoordrapport, private rapportopslag en vertrouwde logische voorstelopvolging. Geen wijziging aan instellingen, modelrechten, apparaatbediening of automatische code-uitvoering door upload.
- Verandert uitsluitend presentatie-afleiding en uitleg. SG-policy, bronvalidatie, lease/timer, koel-/native vrijgave, Panasonic read-only bevoegdheden, overige apparaten en privédata blijven behouden. Een ongewijzigde geldige beta.67-installatie vraagt geen herbevestiging wegens de update.
- Bouwbasis is gepubliceerde beta.67, commit `ed9d6fe421c5fa940f910503082fb458d897f6e8`, alle vijf CI-gates plus publicatie en vier teruggedownloade assets bevestigd in workflow 38091919639. Nieuwe beta.68-resultaten staan afzonderlijk in `docs/TESTRESULTATEN_BETA68.md`; installatie, herladen en rollback naar beta.67 in `docs/BETA68_INSTELLEN.md`.

## 1.0.0-beta.67 — automatisch warmtepompinzicht, animaties en analysefeedback

- Scheidt de actuele warmtepomptaak, gemeten elektrische activiteit en elektrische bijverwarming in de drie warmtepompweergaven. Verse werkelijke native taakmeldingen blijven herkenbaar als Panasonic meldt, onafhankelijk van een lage/nul/partiële of ontbrekende totaalmeter. Tankroute-afleiding vereist verse actieve hoofdvoeding én compleet actueel totaal; heater-only met niet actieve hoofdvoeding geeft geen thermische functie. Meter-/contextafleiding en alleen een tankroute of gekozen stand behouden hun eigen bronuitleg; oude of tegenstrijdige context geeft geen eenduidige functieclaim. Gecontroleerde verse ontdooimelding onderdrukt gewone functieclaims; een gekozen COOL+Tank-programma is op zichzelf geen conflict met een echte tankactie.
- Gebruikt automatisch het herkenbaar benoemde Panasonic-voedingsprofiel op het bestaande verschillende sensorpaar: voeding 1 warmtepomp inclusief regeling/pompen, voeding 2 elektrische bijverwarming. Dit is een presentatie-aanname, geen bevestigde bedrading of aparte compressor-/heaterterugmelding. Eerder bewust gekozen afwijkende rollen blijven behouden; een enkelvoudige meter krijgt geen automatisch rollenpaar. De standaard 200 W en bestaande bindings werken zonder nieuwe gebruikersinvoer. Alleen complete actuele bevestigde niet-overlappende dekking vormt het totaal.
- Toont de ondersteuningsvoeding apart als Bijverwarming aan · afgeleid, Geen verbruik, Basisverbruik of Geen actuele meting, volgens haar eigen verse geldige waarde. Opgenomen watts onderscheiden geen backupheater en tapwaterbooster. Fabrikantdocumentatie kent modelverschillen; profielaanname en meterdekking blijven onderscheiden.
- Animeert actieve toestelvisuals. De warmtepompventilator mag bewegen bij verse elektrische activiteit van de hoofdvoeding, ook bij afzonderlijk 0 Hz-bewijs; zij beweert geen echte compressor- of ventilatorbeweging. Bij alleen actieve bijverwarming en niet actieve hoofdvoeding blijft de ventilator stil en beweegt het verwarmingssymbool. Oude/ongeldige betrokken bronnen stoppen activiteit; Verminderde beweging onderdrukt animaties. Native compressor-/taakbewijs blijft apart leesbaar.
- Toont de echte gemelde SG-contactstand prominent, de aanvraag in Details en ontvangen SG uitsluitend met een actuele bevestigde bron. Bekende aanvraag/contactafwijkingen blijven zichtbaar als waarschuwing; geen watt-, taak- of animatiebewijs als ontvangen-SG-ACK gebruiken. Behoudt afzonderlijke SG-aanvraag, gemelde contactstand/lokale timer en ontvangen SG. Taak-/vermogen-/voedingsuitleg en beweging veranderen geen SG-policy, bronvalidatie, lease, koelvrijgave, prioriteiten, lokale bevestigingen of apparaatbediening. Bestaande gegevens, Recorder-begrenzing en overige apparaten blijven behouden; een ongewijzigde upgrade vraagt geen herbevestiging.
- Breidt de lokale JSON.GZ-export uit met gerichte analysis_request voor warmtepompinstellingen, SolarPilot-keuzes en logische verbeteringen, voedings-/taak-/ontdooi-/SG-geschiedenis, kwaliteit en bronherkomst, instellingswijzigingen, Aquarea-versie en het adviesrapportformaat. Een bijbehorend template met de exacte bronhash is apart downloadbaar. Automatische begrensde zeven dagen/vijfminutenregistratie gebruikt bestaande bronnen; korte pieken, meetgaten en profielaannamen blijven beperkingen.
- Vervangt de prominente Leren & vragen-flow door Meetkwaliteit en Analyse nodig: één klik maakt een export van de beschikbare zeven dagen met open bevindingen. Geen nieuwe leervragen, configuratie of beleidkeuzeknoppen. Optionele HA-analysemeldingen verwijzen naar Export.
- Voegt een optionele beheerderupload van een UTF-8 JSON-adviezenrapport toe, maximaal 1 MiB/honderd adviezen. Het rapport ondersteunt ook maximaal honderd question_answers. Exact bij de export én nog actuele id/revision passende antwoorden verwerken uitsluitend reviewstatus: reviewed afgehandeld, needs_more_data open; sampling-/aanpassingsbeleid en modelrechten blijven onveranderd. Het laatste rapport wordt lokaal read-only bewaard en exact id/hash/versie/datum met maximaal vijftig succesvolle exportidentiteiten vergeleken; niet gekoppelde herkomst blijft ongeverifieerd. Dubbele/onbekende velden worden geweigerd. Het rapport verandert nooit automatisch instellingen, code, servicecalls of Panasonic-bediening. Een gewenste actie houdt haar eigen aparte toestemming/voorwaarden en een codeverbetering haar eigen geteste release.
- Koppelt optionele stabiele proposal_id van logische suggesties aan exact dezelfde identiteit én adviesinhoud in een vertrouwd publiek implementatieregister en de geïnstalleerde release. Alleen dat bewijs kan uitvoering tonen; een upload kan geen eigen implemented-status of uitvoerbare wijziging aanleveren. Het rapport blijft bij een gewone update bewaard, bron-/huidige versie blijven apart en beschikbare nog open logische voorstellen gaan mee in volgende analyse. Het register start zonder uitgevoerde teruggelezen voorstellen; verdere uitvoering vereist een afzonderlijke geteste release.
- Bouwbasis is gepubliceerde beta.66, commit `16d78d94cd95063211d86ef6524dee43156188eb`; haar vijf CI-gates en publicatie zijn geslaagd in workflow 38085386498. Nieuwe beta.67-resultaten staan afzonderlijk in `docs/TESTRESULTATEN_BETA67.md`; oude resultaten worden niet als nieuwe validatie gebruikt. Installatie/herladen en rollback naar beta.66 staan in `docs/BETA67_INSTELLEN.md`.

## 1.0.0-beta.66 — warmtepompactiviteit uit beide metingen begrijpelijk tonen

- Voegt een afzonderlijke read-only meetactiviteitslaag toe die automatisch bestaande bronkoppelingen gebruikt, zonder nieuwe instelling of leesentiteit voor deze update. Volledig actueel gemeten totaal vanaf de instelbare grens toont Warmtepomp werkt, met herkenbare uitleg dat dit uit verbruik is afgeleid en geen aparte compressor-/warmteproductiemeting is. Totaal nul heet Geen elektrisch verbruik; positief verbruik onder de grens heet Basisverbruik.
- Combineert complete actieve meting met passende verse native actie voor Sanitair water opwarmen of Ruimte verwarmen/koelen. Tapwater vereist expliciete verse tankactiviteit of geverifieerde HEATING_WATER uit een verse poll van het exact gebonden Aquarea-apparaat, automatisch gelezen via de bestaande binding. Alleen een gekozen heating-tankstand geeft geen tapwaterclaim. Dezelfde strict actuele native binding leest automatisch HEATING (2)/COOLING (3) voor ruimtefunctie en HEATING_WATER (4) voor tapwater, uitsluitend naast complete actieve meting en een verse beschikbare gebonden warmwaterentiteit. Tegenstrijdige werkelijke native acties geven geen functieclaim; de controllerprogrammalezing verandert niet. Oude of conflicterende context geeft geen functieclaim. Een onvolledige splitmeting behoudt deelwaarden en kan alleen Actief verbruik op voeding X aangeven; zij bewijst geen totale inactiviteit of afgeleide functie.
- Voegt Actief verbruik vanaf (W) — alleen weergave toe, standaard 200 W en bereik 10–2000 W, en een optionele afzonderlijke uitleesrol per voeding: onbevestigd, hoofdcircuit of elektrische ondersteuning. Standaard 200 W en neutrale voedingsrollen werken zonder gebruikerconfiguratie. Volledige niet-overlapdekking bewijst deze rollen niet automatisch. Neutrale Voeding 1/2-labels blijven behouden zonder rolbewijs.
- Behoudt bewijsgebonden compressor-/native activiteit. Blauwe grafische activiteit mag herkenbare afgeleide meetactiviteit tonen; ventilatorrotatie vereist verse bevestigde compressorfrequentie. Actief verbruik blijft leidend bij native rust/0 Hz, met de afzonderlijke compressorstilstand zichtbaar in de uitleg en zonder rotatie. Geen prominente Werking onbekend-badge of apart onbekend-bedrijfsblok in Overzicht, Warmtepomp en Toestellen. Metingen, tank-/SG-informatie, beslisreden, Details en technisch bronbewijs blijven beschikbaar.
- De nieuwe opties beïnvloeden alleen uitlezing en gebruiken bestaande bronnen. SG-policy, bronvalidatie, timer, sessie-/koel-/prioriteitsvoorwaarden, apparaten, bestaande lokale bevestigingen, Recorder-begrenzing en privégegevens blijven behouden. Geen extra apparaatbediening, nieuwe leesentiteit of herbevestiging door de update.
- Bouwbasis is gepubliceerde beta.65, commit `e5bff1f81a1ba9e50da060fc961bbe7722d7da63`; haar vijf CI-gates en publicatie zijn geslaagd. Nieuwe beta.66-resultaten worden afzonderlijk vastgelegd in `docs/TESTRESULTATEN_BETA66.md`; oude resultaten worden niet als nieuwe validatie gebruikt.

## 1.0.0-beta.65 — warmtepomp zichtbaar en afzonderlijk SG-bewijs

- Herstelt Warmte & comfort: de actuele Panasonic-/SG-weergave vervangt de meldingen over vervallen boiler- en klimaatregeling. De warmtepomp verschijnt ook tussen de overige blokken in Overzicht en Toestellen, met vermogen, bedrijfsrichting, tankinformatie en duidelijke wacht-/blokkeerreden waar bekend.
- Voegt een afzonderlijke read-only bedrijfsstatus toe. Verse gevalideerde compressorfrequentie is leidend; alleen zonder gekoppelde compressorbron kan verse passende native hvac_action bedrijf of rust bevestigen. Vermogen, WATER/klepstand of gekozen HEAT-programma bewijst geen activiteit. Oude/onbeschikbare bronnen geven onbekend en worden niet door verse andere data verhuld.
- Grafische activiteit markeert bevestigd bedrijf. SG-aanvraag, gemelde contactstand/lokale timer en werkelijk ontvangen SG-status krijgen afzonderlijke labels; een aanvraag of gesloten contact bewijst geen ontvangen SG of extra warmteopname.
- Het zijbalkpaneel laadt de bij deze release horende kaart, ook als de browser een oude paneelweergave kende. Backend- en geladen kaartversie staan afzonderlijk zichtbaar met herlaadadvies bij verschil. De gewone Lovelace-kaart krijgt nieuwe code na volledig herladen van pagina/app.
- Sluit uitsluitend de nieuwe veranderlijke waarnemingstijdstippen van de warmtepomppresentatie uit van de herhaalde Recorder-attributenkopie. Zo veroorzaakt een onveranderde rusttoestand geen nieuw detailrecord bij iedere vijfsecondenronde. Actuele sensorwaarden, live attributen, eigen metingen en export blijven behouden; geen retentiewijziging.
- Voegt een vijfde CI-gate toe voor de echte browserweergave. De werkelijk uitgevoerde resultaten worden apart vastgelegd; het toevoegen van de gate is geen geslaagde browsertest.
- Behoudt de bestaande SG-policy, timer, sessie-/koel-/bron-/prioriteitsvoorwaarden, toestellen, lokale bevestigingen en privégegevens. Geen fysieke actie door renderen en geen algemene herbevestiging door een ongewijzigde upgrade. Canonieke uitleg, hulp, overdracht en installatie/rollback worden samen bijgewerkt. Nieuwe verificatie hoort in `docs/TESTRESULTATEN_BETA65.md`; beta.64-resultaten zijn geen beta.65-testbewijs.

## 1.0.0-beta.64 — algemene SG-zonneboost en betrouwbare observatie

- Voegt een lokaal bevestigd toepassingsbereik toe: uitsluitend tapwater of algemene SG-boost volgens Panasonic-bedrijf. Geen automatische algemene toestemming bij upgrade en geen wijziging van lokaal ingestelde Panasonic-SG-waarden. De aparte bevestiging van bestaande condens-/dauwpuntbeveiliging beschermt extra koeling; AUTO/onbekende context is geen bewijs van veiligheid.
- Behoudt de tapwater-only tankafkoelregel. Het algemene profiel gebruikt geen verplichte tankmeting, maar na iedere beëindigde/onderbroken algemene sessie betekenisvol nieuw bewezen zon-/native bewijs en rust. Constante zon, dezelfde samples, tijd, timerafloop, bronverlies, netvrijgave of reload geeft geen eindeloze herstartlus. Oude tankhold-herkomst blijft privé bewaard; echte handmatige, transport- en veiligheidsblokkeringen blijven afzonderlijk beschermd.
- Ondersteunt één bestaande bevestigde meter of twee bevestigde volledige niet-overlappende voedingen. Split totaal alleen bij beide actuele gevalideerde W/kW-bronnen; bekende deelwaarden blijven zichtbaar bij ontbrekend totaal. Geen heaterdubbeltelling of totaal als vrij te maken flexvermogen. Optionele echte compressorfrequentie en ontvangen SG-status verbeteren read-only observatie; compressorbedrijf bewijst geen SG-effect.
- Behoudt één SG-only actuator, lokale 300 s-toestemming/60 s-vernieuwing zonder relaiscyclus, sessiebegrenzing, immutable/geneste HA-opties, overige toestelregels, geschiedenis en gebruikersvolgorde. Geen laagvermogenpulsen, reboottruc of Panasonic-writes. De oorzaak van eerdere verschillende bedrijfsmomenten blijft onbeslist.
- Canonieke uitleg/mirrors, hulp, installatie/upgrade/rollback, overdracht en nieuw testverslag horen samen bij beta.64. Nieuwe volledige software-/Core-/CI-/pakketgates staan in `docs/TESTRESULTATEN_BETA64.md`; historische beta.63-tellers worden niet als nieuw bewijs gebruikt.

## 1.0.0-beta.63 — opstarten met echte Home Assistant-configuratie

- Herstelt de beta.62-opstartfout bij Home Assistant `ConfigEntry.options`: HA levert een onveranderbare mapping; SolarPilot kopieert die nu als een gewone lokale dictionary vóór deepcopy en migratie. De migratie accepteert ook deze mapping en bewaart geneste opties in het privéarchief, zonder het originele HA-object te wijzigen.
- De fout is lokaal gereproduceerd met de onveranderbare mappingvorm die HA voor opties gebruikt. Een afzonderlijke echte HA-startupproef wordt vóór publicatie geregistreerd. De aanvullende regressies dekken laden, optiebehoud en de grens vóór migratie/opslag. Er zijn geen live gebruikersgegevens uitgelezen of apparaten bediend.
- SG-only bevoegdheden, bewuste ingebruikname, andere apparaatfuncties, voorrang, modellen en retentie blijven gelijk. Een normale upgrade met volledige HA-herstart volstaat; geen configuratie- of gegevensreset.
- Actuele uitleg, helpmetadata, overdracht en installatie-/testdocumenten horen bij beta.63. Beta.62-tag en release-assets blijven ongewijzigd.

## 1.0.0-beta.62 — Panasonic zelfstandig, één SG-zonneboost

- Verwijdert de actieve directe tankdoel-, nacht-/voorraad- en klimaat-AUTO/UIT-regeling, inclusief exclusieve ACK-, eigendom-, retry-, herstel- en dashboardpaden. Panasonic blijft eigenaar van comfort, compressor, elektrische ondersteuning en fabrikantprogramma’s.
- Eén expliciet gekozen bestaande Shelly-uitgang met native lokaal aflopende toestemming is de enige warmtepompactuator. Nieuwe automatische SG staat uit tot juiste mapping/native basis, één eigenaar en echte timerproef bevestigd zijn. Aanvraag, relais en Panasonic-reactie blijven apart; geen universele tanktemperatuurformule.
- Begrensde SG-start/stop/rust/sessies en leasevernieuwing, actuele P1/PV/fasevoorwaarden en centrale prioriteiten voorkomen oude opdrachtreplay en hergebruik van onbewezen ruimte. Gedeelde/partiële warmtepompmetingen en elektrische ondersteuning worden niet dubbel of volledig terugwinbaar gerekend.
- Idempotente privéarchivering van oude configuratie/opslag en relevante fout-/opdrachtgegevens. Geen fysieke opdracht door migratie; behoud gebruikersvolgorde, globale hervatkeuze, AEG-tickets, batterij-/toestelfouten, modellen en bestaande retentie. Uitsluitend aantoonbaar vervallen writerfouten verliezen gerichte blokkade, zonder fysiek herstel te claimen.
- Eén compacte Warmtepomp — Panasonic-regeling, read-only native bronnen, begrijpelijke SG-redenen en vaste openstaat-ids. Oude tank-/heater-/klimaatknoppen en optiehulp verdwijnen; overige PV/netkleuren, Recorder/presentatie, historie en privé-export blijven behouden.
- Behoud change-only gerichte HA-controlemeldingen; vervallen DHW-/klimaatreviewbijdragen verdwijnen. Een echte SG-fout meldt de lokale controle zonder gezonde andere lasten algemeen te pauzeren. Herstart kan een verdwenen blijvende melding eenmaal opnieuw aanmaken met hetzelfde stabiele id.
- Contractmapping en nieuwe SG-/migratie-/single-owner-/UI-regressies onderscheiden bewuste functieverwijdering van behouden apparaten. Software/publicatie en lokale fysieke timer-/Panasonicacceptatie blijven afzonderlijke bewijslagen. Definitieve uitkomsten in `docs/TESTRESULTATEN_BETA62.md`; upgrade/ingebruikname/rollback met passende privé-opslag in `docs/BETA62_INSTELLEN.md`.
- Na de maximale sessie (standaard één uur) voorkomt een bewaarde wachtstand herhaling zonder nieuw bewijs. Na rust laat minstens 2 °C tankafkoeling ten opzichte van de verse same-binding eindmeting, bevestigd door twee nieuwe rapporten over vijf minuten, opnieuw zon beoordelen. Dit bewijst opslagruimte, geen SG-succes. Ontbrekende/gewijzigde/onbetrouwbare tankdata houden vast; bewuste hervatting na controle blijft mogelijk. Gewone importvrijgave kan na rust automatisch opnieuw worden beoordeeld.
- Definitieve lokale softwaregate: **2809 tests geslaagd in 31,45 s**. Publieke preflight, SG-grens, overdracht, actuele uitleg/mirrors, syntax en diff zijn groen. Publicatie krijgt eigen nieuwe CI-/tag-/download-/hashbewijs; volledige browser/render-, Home Assistant- en fysieke Shelly-/Panasonicacceptatie zijn niet uitgevoerd.

## 1.0.0-beta.61 — 2026-10-07

- Herbeoordeelt bekende DHW-bevestigings-/servicefouten automatisch met een apart persistent same-binding hersteljournal. Late werkelijk nieuwe requested-targetrapportage na de fout kan bevestigen; twee gelijke nieuwe normale native doelrapportages over minstens 60 seconden kunnen onzeker eigendom veilig loslaten. Geen temperatuurwrite of oude opdrachtreplay in de hercontroleronde.
- Laat vervolgens uitsluitend de actuele gewone policy een nieuwe toegestane poging kiezen na een nieuwe P1-rapportage en met verse PV, huidige prioriteiten, reserves, serialisatie, target- en fabrikantguards. Foutwachttijd loopt van 300 naar 900 naar 3600 seconden, met bij herhaling hoogstens één nieuwe poging per uur en behoud van bestaande opdrachtrust. Betrouwbaar vastgesteld native doel laat andere veilige lasten doorgaan tijdens lokale DHW-cooldown. Herstart omzeilt het journal of foutreeks niet.
- Houdt onbekende fouten, bewuste handmatige boilerpauze, gewijzigde koppelingen en bron-/fabrikantbescherming apart. De gerichte Pauze-/boilercontrole blijft optionele fallback met duidelijke voorwaarden en resultaat; generic ordinary-reset geeft bij alleen DHW geen vals succes.
- Bundelt echte resterende handmatige controlefouten in de aparte HA-melding SolarPilot: controle nodig, met wat en waar. Alleen gewijzigde inhoud wordt bijgewerkt en opgeloste fouten verdwijnen; korte automatische hercontrole, tijdelijke gewone bronwacht/isolatie, hygiëne en gewone gebruikersbediening blijven uitgesloten. Een bekende ACK-fout die minstens vijftien minuten op betrouwbaar nieuw bron-/doelbewijs wacht vraagt verbinding/doel te controleren; automatische checks lopen door, zonder verplichte reset. Een herprobeerwachttijd op zichzelf blijft stil. Meldingtransport stopt de regelaar niet. Echte bronconfiguratiefouten verwijzen naar bronkoppelingen/exclusieve meter/eenheid; werkelijke dubbele regeling vraagt één regelaar te kiezen, zonder automatische uitschakeling van oude regelaars.
- Bewaart één laatste begrensd foutdiagnoserecord met werkelijk aangevraagd/gemeld doel, tijd en reden, ook na beoordeling. Auditbewijs is geen opdrachttoestemming; geen onbeperkt archief of gewijzigde meetretentie. Adapterbevestiging na minstens tien seconden en timeout na 180 seconden blijven behouden. Screenshot of HA-doelbericht bewijst geen fysieke foutoorzaak of vatopwarming. Nieuwe fout-/herstelgebeurtenissen behouden daarnaast een gestructureerde diagnosekopie in het bestaande onderzoekslog, binnen zeven dagen en vaste aantallimieten; geen onbeperkt archief en logfouten stoppen de regelaar niet.
- Behoudt beta.60-verklaringen, leren-schakelaar-/sensor-Recordercorrecties, presentatiecache, bestaande gegevens, gezamenlijke warmtepompmeting en alle herstart-, prioriteits-, klimaat-, boiler-, afwas- en Wallboxgrenzen. Code, actuele uitleg/hulp, installatie/rollback, testverslag en alle handoffsecties worden samen bijgewerkt. Definitieve lokale gate: **3814 tests geslaagd in 46,62 s**, inclusief **184 nieuwe regressies**; publieke preflight, actuele uitleg/hulp, overdracht, repository-, mirror-, syntax- en diffcontroles zijn groen. Eigen CI/publicatie-/pakketcontrole volgen na upload; bewijs in `docs/TESTRESULTATEN_BETA61.md`. Gepubliceerde beta.60 is bron- en rollbackbasis.

## 1.0.0-beta.60 — 2026-10-06

- Breidt het centrale overzicht uit met uitklapbare start-/wacht-/uitvoeruitleg per toestel en regeling. Hergebruikt de gewone toesteldiagnose en toont actuele boiler-, ruimte-, Wallbox- en batterijvoorwaarden. Vervulde gates krijgen positieve tekst; voorstellen/advies blijven gescheiden van uitgevoerde acties.
- Toont waar bekend wattage met gemeten/geschat/onbekend brononderscheid. Warm water en ruimteverwarming/koeling wisselen elkaar af op dezelfde warmtepomp; één gezamenlijke meting, niet apart opgeteld. Uitgeklapte uitleg blijft bij verversen en gewijzigde rijvolgorde aan hetzelfde onderdeel gekoppeld.
- Laat de native lokaal-leren-schakelaar het bestaande gedeelde leerpresentatieoverzicht gebruiken en sluit grote detailpakketten uit van de herhaalde Recorder-kopie. Volledige actuele attributen, eigen leer-/modelopslag en beschikbare export behouden; geen leer-/datareset of gewijzigde bewaartermijn.
- Behoudt beta.59-crash-/kleur-/sensor-Recorder-/cachecorrecties en alle herstart-, voorrangs-, warmwater-, klimaat-, afwas- en elektrische/fabrikantbescherming. Uitleg openen geeft geen fysieke toestemming; geen configuratie- of rangordemigratie.
- Werkt versie, canonieke HA-uitleg, releasegebonden hulp, installatie/rollback, testverslag en alle handoffsecties samen bij. Eigen gate: `docs/TESTRESULTATEN_BETA60.md`; gecontroleerde beta.59 is bron- en rollbackbasis.

## 1.0.0-beta.59 — 2026-10-06

- Voorkomt te grote Recorder-attribuutpakketten door ontbrekende zware model-/leer-/analyseattributen uitsluitend van de herhaalde HA-historiekkopie uit te sluiten. De volledige actuele sensorinhoud, eigen opslag en directe exportmodellen blijven behouden; geen data-/leerreset of gewijzigde bewaartermijn. Extra schijfruimte vergroot de 16 KiB-limiet per Recorder-pakket niet.
- Hergebruikt EMS-/leerpresentatie per publicatieronde voor sensorupdates en bouwt aangevraagde pakketten één keer vóór listeners. Controllers en analyse blijven directe actuele overzichten gebruiken; minder herhaald opbouwwerk zonder nieuwe regelvrijgave.
- Herstelt een reproduceerbare `NameError` in de warmwater-avondvoorraadvoorspelling: `_comfort_forecast` gebruikte `timedelta` zonder import. De gewone zonnige forecast-/voorraadroute kan daardoor weer berekenen zonder deze interne foutpauze. Een live screenshot zonder traceback bewijst de specifieke oorzaak niet; de echte runtime-/opdrachtfoutbescherming blijft intact.
- Geeft de actuele tegels **Zonnepanelen** en **Net** een kleurenschaal met gekleurde rand, zachte achtergrond en horizontale kleurverloopindicator. PV loopt van rood naar groen ten opzichte van de ingestelde AC-omvormergrens; injectie is groen, nul lichtgroen en grotere netafname geel/oranje/rood.
- Gebruikt de positieve ingestelde netafnamegrens of anders de omvormergrens alleen als visuele importreferentie. Geen Wp/forecast als productieschaal en geen nieuwe vermogensvrijgave. Tekst, eenheden en afname/injectie blijven leesbaar; oude, ontbrekende of ongeldige bronnen blijven grijs.
- Voegt een kleine betekenislegenda toe; de blauwe activiteitstatus blijft afzonderlijk. De kaart neemt read-only bronbewijs en schaalreferenties over, zonder nieuwe toestelactie, configuratie- of rangordemigratie. Automatisch hervatten uit beta.58 en alle eerdere regelingen blijven behouden.
- Werkt versie, canonieke HA-uitleg, releasegebonden hulp, installatie/rollback, testverslag en overdracht samen bij. Eigen gate: `docs/TESTRESULTATEN_BETA59.md`; de gecontroleerde gepubliceerde beta.58 is bron- en rollbackbasis.

## 1.0.0-beta.58 — 2026-10-06

- Voegt **Na herstart automatisch hervatten** toe bij de dashboardmodi en als native Home Assistant-schakelaar, standaard Aan. Een gewone opgeslagen Pauze vraagt na HA-herstart of integratieherlading Automatisch regelen via de bestaande reconciliatie en bron-/opdracht-/DHW-controles. Met Uit blijft Pauze staan; opgeslagen solar behoudt haar gewone herstelpad. Alleen bekijken en eerste installatie krijgen geen automatische activering.
- De voorkeur wijzigen verandert de huidige modus niet. Een nieuwe Pauze-keuze annuleert een nu wachtende hervatting; bij de volgende herstart geldt de voorkeur weer. De kaart onderscheidt automatische wachtreden, blijvende Pauze en echte vereiste controle.
- Bewaart interne fout-/verwijderpauzes met oorzaak en reden; voorbereiden van verwijderen en bekende echte opdrachtfouten of boilerreview worden niet automatisch gepasseerd. Een gezonde volgende regelronde wist een interne foutreden niet. Oudere Pause zonder reden wordt alleen via het gewone beveiligde pad beoordeeld; er wordt geen vroegere pauzeoorzaak verzonnen.
- Behoudt alle beta.57-warmwater-, klimaat-, voorrangs-, shared-HP-, export- en activiteitfuncties, geldige leerdata, koppelingen, APP-aanvragen en dashboardoverrides. Geen oude fysieke opdracht herhalen, algemene fout-/leerreset of nieuwe rangordemigratie. Code, hulp, actuele uitleg, installatie/rollback, testverslag en handoff horen samen bij beta.58. Eigen gate: `docs/TESTRESULTATEN_BETA58.md`; gepubliceerde beta.57 is basis en rollback.

## 1.0.0-beta.57 — 2026-10-06

- Maakt de bekende sterilisatieplanning informatief: geen klok-only blokkering van een gewoon 60 °C-tankdoel. Panasonic kan intern naar 62 °C gaan zonder het normale HA/display-doel te wijzigen. Echte gekoppelde hygiene/manual/unknown en overige fabrikant-/opdrachtbescherming blijven gelden; geen sterilisatieinstelling of Force-DHW-opdracht.
- Migreert bij een geconfigureerde boiler extra DHW éénmalig achter Wallbox en alle afwasrijen, vóór gewone flexibele lasten. Marker57 bewaart latere expliciete saves. Opgeslagen EV-toestemming blijft behouden maar is onder Wallbox niet effectief. Nieuwe gewone toestellen blijven onderaan.
- Laat extra warm water veilige lager geplaatste eigen onderbreekbare lasten met verse echte meting vrijmaken, pas na prospectieve stabiliteit, bevestigde UIT, nieuwe P1 en verse PV. Geen stopintentie als gratis watts; minimumlooptijd/manual/boost/deadline beschermd. Geen afwascyclus, klimaatlast of Wallbox voor extra DHW stoppen.
- Voegt afzonderlijke zonne-AUTO-beschikbaarheid toe vanaf 2500 W werkelijk restoverschot gedurende 60 s plus nieuwe P1/PV. Geen modelscore of temperatuurvraag vereist; verse bekende programmastand en overige guards blijven. Alleen bevestigd eigen zonne-AUTO houdt vanaf 2000 W met eenmaal verse gedeelde warmtepompvraag, begrensd door echte PV. Dashboard/externe rust, minimum aan-/uittijden, pending/fout en legacyoptout behouden hun betekenis.
- Begroot ruimteklimaat en tapwater als één fysieke warmtepomp: werkelijk P1-verbruik eenmaal, gezamenlijke prospectieve taakreserve en expliciete meterscope hele warmtepomp/exclusieve tank. Geen gedeelde meter als specifieke DHW-opwarming tonen; onbekende/oude stroom geeft geen add-back. Na fysieke verandering nieuwe P1, verse PV en meetrust.
- Maakt bevestigde activiteit op het hoofdscherm grafisch zichtbaar met doorlopend blauw. AUTO-beschikbaarheid of een werkelijk hoger gemeld tankdoel is gestippeld blauw; voorstellen, globale HP-watts of oude bronnen geven geen fictieve warmteactiviteit.
- Behoudt beta.56-drempel/stabiliteit, passieve trends, comfortbevestiging, versiegebonden diagnoselog en gecomprimeerde privé-export. Code, optiehulp, actuele uitleg, installatie/rollback, testverslag en overdracht worden samen bijgewerkt. Definitieve gate: `docs/TESTRESULTATEN_BETA57.md`; gecontroleerde beta.56 is rollbackbasis.


## 1.0.0-beta.56 — 2026-10-05

- Verlaagt de standaard extra-DHW-startdrempel naar 3000 W en accepteert de exacte grens. Een éénmalige gemarkeerde migratie zet de oude standaard 3500 W om; afwijkende gebruikerswaarden blijven behouden. De afzonderlijke geschatte opwarmbelasting van standaard 3200 W, fysieke grenzen, reserves en Wallboxbeleid worden niet verlaagd.
- Maakt de actuele DHW-uitvoering en haar voorwaarden zichtbaar naast het beleidsvoorstel. Normaal doel, gemeld hoog Panasonic-doel en gemeten tanktemperatuur blijven afzonderlijk; een gemeld 60 °C-doel bewijst geen eigen opdracht, compressorstart of al warm vat. Fabrikant-hygiëne blijft beschermd, ook zonder actieve ruimtekoeling; de standaard maandagplanning begint om 12:00 met drie uur SolarPilot-bescherming.
- Toetst iedere nieuwe autonome AUTO-vraag aan het werkelijke Panasonic-programma. Lage kamertemperatuur start niet AUTO bij COOL/AUTO_COOL; koelvraag evenmin bij HEAT/AUTO_HEAT. Onbekend programma blokkeert nieuwe autonome AUTO met zichtbare reden. Een read-only observer controleert exacte Aquarea-entry/device/zone en een nieuwe geslaagde native update; een optionele expliciete programmabron is beschikbaar. HA AUTO/UIT kan door de onderliggende integratie globaal worden vertaald; er is geen garantie dat de programmakeuze ongewijzigd blijft.
- Voorkomt dat een actieve of gemengde ruimtetemperatuurtrend als passieve UIT-trend wordt gebruikt. Actuele richtingscontext gebruikt actueel buitenbewijs; later voorspeld buitenweer maakt geen huidige koel-/verwarmvraag. Bestaande zelfstandige comfortbewaking, relevant modelbewijs, gebruikersoverrides, minimumtijden en opdrachtbescherming blijven gelden.
- Onderscheidt bij pending AUTO een ongelabelde terugmelding van de bewezen oorspronkelijke UIT-stand van een echte nieuwe externe OFF-opdracht. Het journal bewaart de oorspronkelijke stand; expliciete gebruikers-/automatiseringsopdrachten blijven beschermd en oude onzekere journals blijven conservatief. Ongeldige DHW-rapportagetijden leveren een ontbrekende-bronreden in plaats van een afgebroken regelronde.
- Bewaart begrensde beslis- en opdrachtdiagnose per zone en de geladen versie op nieuwe meetpunten. Oude records zonder versiebewijs worden niet achteraf aan de huidige release toegeschreven. Dit onderbouwt latere diagnose en claimt geen bewezen oorzaak van een eerdere fysieke AUTO-actie.
- Levert grote analysebestanden als lokale gecomprimeerde JSON.GZ-download via een geauthenticeerde beheerderroute; de WebSocket draagt alleen de downloadinformatie. De volledige beschikbare geschiedenis binnen de bestaande bewaartermijnen blijft behouden, met dekking, bronprivacy en consistente pseudoniemen. Geen stille periodeverkorting of automatische upload.
- Behoudt alle beta.55-correcties, gebruikersinstellingen en geldige leerdata, read-only Wallbox, afwasbescherming en elektrische/fabrikantgrenzen. Code, actuele uitleg/hulp, installatie/rollback, testverslag en handoff worden samen bijgewerkt. De werkelijke beta.56-gates staan in `docs/TESTRESULTATEN_BETA56.md`; de gecontroleerde gepubliceerde beta.55 is de rollbackbasis.

## 1.0.0-beta.55 — 2026-10-05

- Scheidt de strikte dertigminutencontrole van actuele buitentemperatuur van de uurlijkse weersforecast. Een beschikbare correct gekoppelde °C-bron met bruikbare toekomstige curve blijft binnen de leeftijd van de laatste geslaagde forecastopvraag bruikbaar; de cachegrens is `max(1800 seconden, 2 × verversingsinterval)`, standaard twee uur. Een oudere weerstatusheartbeat wist niet uitsluitend daarom de curve.
- Behoudt de oorspronkelijke cacheleeftijd bij mislukte forecastopvragen; poging en succesvolle opvraag hebben afzonderlijke tijden. Ontbrekende/mislukte data krijgt begrensd na één minuut een nieuwe poging. Onbeschikbaar/restored, verkeerde eenheid, gewijzigde binding, ongeldige rapportagetijd, cacheverloop en ontbrekende opeenvolgende toekomstige dekking blijven beschermd. Een bewaard DHW-koeladvies toetst die geldigheid vóór hergebruik; een nieuwe succesvolle forecasttijd maakt de vijfminutencache direct opnieuw te beoordelen.
- Verankert ongedateerde native PV-bronnen voor vandaag/morgen/resterend aan hun werkelijke lokale rapportagedag en huidige-/volgende-uurtellers aan het verstreken uur. Oude rapporten verlopen bij middernacht of de uurgrens, inclusief het herhaalde wintertijd-uur, tot nieuw native bewijs terugkomt. Expliciet gedateerde curves en geldige opgeslagen leerdata blijven behouden; ontbrekende dekking wordt geen nulopbrengst.
- Verwerpt oude, restored, onbeschikbare en ongeldig/toekomstig gedateerde klimaatacties bij warmtepompclassificatie. Een idle/off-zone met een onbeschikbare tweede zone wordt zonder bewezen actieve richting onbekende warmtepompactiviteit, geen normale rustsample. PUMP blijft bewust onbekend voor gewone basislastleren, ook wanneer betrouwbare native idle de afzonderlijke DHW-guard vrijgeeft.
- Telt ongeldige P1/PV-metingen en stabilisatierust onder hun werkelijke basislastafwijsredenen (`site_source`/`settling`) in plaats van ze als onbekende warmtepompactiviteit te presenteren. Een geldige meting met onbekende warmtepompcontext blijft afzonderlijk beschermd; geen cosmetische herclassificatie of leerreset.
- Herkent een AEG die na een oude opgeslagen lopende cyclus met betrouwbaar actuele verbonden **Ready To Start** opnieuw gereed meldt. Alleen de oude cyclus wordt `end_unconfirmed`; een verbruikte aanvraag keert niet terug. Een volgende expliciete APP-overgang kan één nieuwe aanvraag maken. Onzekere attempted START, Running/Paused/Drying-/onbekende bronlocks en deurannulering blijven beschermd. De ingevulde maandagdeadline blijft leidend; het softwarepad maandag 08:30 → 10:00 claimt geen bewezen live APP-chronologie of fysieke start.
- Behoudt autonome zonebediening, dashboardoverrides, boilerbeleid, toestelisolatie, reserves, beschermde cycli en volledig read-only Wallbox. Een oude of semantisch onjuiste externe effectieve-sessiesensor vraagt installatiecontrole; native zonne-instelling alleen geeft geen nieuw sessiebewijs. PV-kalenderherstel claimt geen betere dagvoorspelling of nieuwe fysieke acceptatie.
- Code, actuele uitleg/hulp, installatie/rollback, testverslag en overdracht worden samen bijgewerkt. De werkelijke beta.55-softwaregate en afzonderlijke publicatie-/pakketstatus staan in `docs/TESTRESULTATEN_BETA55.md`; beta.54-resultaten worden niet als nieuw bewijs gebruikt. De rollbackbasis is de gecontroleerde gepubliceerde beta.54.

## 1.0.0-beta.54 — 2026-10-04

- Regelt de vrijgegeven Panasonic-ruimtezone afzonderlijk tussen AUTO en UIT. Een geldige native UIT-stand bij start is onder automatische zonebediening geen verplichte handmatige uitschakeling; er is geen voorafgaande handmatige AUTO-keuze nodig. Actuele temperaturen en passende comfortvraag blijven bruikbaar terwijl het thermische model nog leert.
- Voorkomt een permanente AUTO-keuze alleen wegens winter-/zomerweer. Iedere zone beoordeelt of de temperatuur zonder ruimtebedrijf veilig blijft en wanneer AUTO weer nodig is. Een warme ruimte die vanzelf naar het doel afkoelt krijgt niet alleen wegens koud toekomstig buitenweer een koelvraag.
- Voegt per zone dashboardbediening toe voor expliciet handmatig AUTO of UIT en terugkeer naar automatische regeling. Die bewuste override blijft bewaard over herstarts. Externe native wijzigingen krijgen tijdelijke bescherming; vaste HEAT/COOL, onzekere opdrachten en ontbrekende bronnen worden niet overschreven.
- Baseert voorspellende hervatting op de werkelijk geleerde relevante verwarm-/koelrespons en vertraging, binnen de echte opeenvolgende forecastdekking. Leerbewijs en voorspelfout blijven afzonderlijk; een sampletelling wordt geen 98% nauwkeurigheid. Een toekomstige hittegolf is zonder passend responsbewijs geen opdracht om nu de bouwschil te koelen. Panasonic kiest HEAT/COOL en het thermostaatdoel blijft behouden.
- Behoudt beta.53-toestelisolatie, reserves, beschermde cycli, boilerbeleid, bronversheid en opdrachtbevestiging. Code, actuele uitleg/hulp, installatie/rollback, testverslag en overdracht worden samen bijgewerkt. De definitieve volledige suite behaalt **2877 geslaagde tests in 30.62 s**, inclusief 206 nieuwe model-/runtime-/dashboard-/integratie-/servicegevallen. Syntax van 65 Python-productiemodules, vier JSON-bestanden en beide JavaScript-bestanden is groen, evenals publieke preflight, handoff, actuele uitleg en repository-/diffcontrole. Afzonderlijke publicatie-/pakketcontrole staat bij `docs/TESTRESULTATEN_BETA54.md`; eerdere publicatie geldt niet als beta.54-bewijs. Geen live Home Assistant- of fysieke klimaatacceptatie wordt geclaimd.

## 1.0.0-beta.53 — 2026-10-04

- Beperkt tijdelijke onbeschikbaarheid van een eerder beheerd toestel tot dat toestel. De overige beschikbare toestellen kunnen hun opgeslagen automatische modus hervatten zodra globale net- en veiligheidsbronnen geldig zijn; een ontbrekende status veroorzaakt geen blinde OFF of tweede START.
- Behoudt de eerdere beheerinformatie en controleert automatisch opnieuw. Betrouwbare terugmelding laat het toestel vanzelf terugkeren onder de bestaande deelname, prioriteit, minimumlooptijden, handmatige moduskeuze en bescherming van lopende cycli.
- Reserveert mogelijk onbekend of later toenemend verbruik conservatief naast het werkelijk in P1 opgenomen verbruik. Ontbrekende lastdata levert geen vrije vermogenscredit op. Echte opdrachtfouten, onzekere opdrachten en ongeldige globale bronnen blijven beschermd.
- Behoudt actieve elektrische fasebegrenzing bij ontbrekende of ongeldige actuele fasemetingen, ook met een aangeleerde fasekaart. Alle eerdere boiler-, paneel-, export-, klimaat- en veiligheidsreparaties blijven behouden. Actuele uitleg/hulp, installatie/rollback, testverslag en overdracht worden samen bijgewerkt. De definitieve volledige suite behaalt **2671 geslaagde tests in 24.56 s**, inclusief 113 nieuwe runtime-/reserve-/fase-/UI-/statusgevallen. Syntaxcontrole van 65 Python-productiemodules, vier JSON-bestanden en beide JavaScript-bestanden is groen, evenals publieke preflight, handoff, actuele uitleg en repository-/diffcontrole. Publicatie blijft afzonderlijk: `docs/TESTRESULTATEN_BETA53.md`; geen fysieke verbindingsreparatie of live toesteltest wordt geclaimd.

## 1.0.0-beta.52 — 2026-10-04

- Onderscheidt tijdelijke bronwacht van een echte opdrachtfout. Na oude, ontbrekende of onbeschikbare toesteldata toont de kaart een automatische broncontrole zonder misleidende Controle afronden-knop. Het bestaande opnieuw uitlezen en herstel blijft automatisch; verkeerde vereiste koppelingen vragen gerichte configuratiecontrole.
- Houdt echte opdrachtfouten, handmatige overname en onzekere opdrachten apart. Geen onzekere replay, reset bij een onbekende/aanstaande last, kortere bronversheid, gewijzigde minimumlooptijd of onderbreking van beschermde cycli.
- Leest de effectieve analyseconfiguratie en gekoppelde entiteitsbronnen ook uit read-only mappings. Voorkomt een onterecht niet-ondersteund configuratieblok en ontbrekende expliciete bronnen naast forecastmetadata; privacyfilters, bronlimieten en pseudoniemen blijven behouden.
- Behoudt alle eerdere boiler-, klimaat-, prioriteits-, paneel- en veiligheidsreparaties. Code, actuele uitleg/hulp, installatie/rollback, testverslag en overdracht worden samen bijgewerkt. De definitieve volledige suite behaalt **2558 geslaagde tests in 22.09 s**, met 37 nieuwe bronclassificatie-/UI-/mappinggevallen. Syntaxcontrole van 65 Python-productiemodules, vier JSON-bestanden en beide JavaScript-bestanden is groen. Publieke preflight, handoff, actuele uitleg en repository-/diffcontrole zijn groen. Publicatie blijft afzonderlijk: `docs/TESTRESULTATEN_BETA52.md`. Een diagnosecorrectie bewijst niet de specifieke fysieke verbindingsstoring of de oorzaak van een later screenshot zonder bijbehorende export.

## 1.0.0-beta.51 — 2026-10-04

- Registreert het zijbalkpaneel met `module_url`, gelijk aan de automatisch beschikbare kaartmodule. Voorkomt de klassieke/module-loadercombinatie en botsende globale declaraties bij klassieke lading van verschillende release-URL's.
- Houdt de eigen kaartcatalogusitems enkelvoudig bij herhaalde module-evaluatie en ruimt alleen eigen bestaande duplicaten op. De gedeelde catalogusarray, volgorde en inhoud van andere integraties blijven behouden; custom elements worden niet opnieuw gedefinieerd.
- Behoudt alle beta.50-boilerstabiliteit, opdrachtrust, uitvoeringswachtreden en eerdere toestel-/bron-/veiligheidsregels. Geen datareset, extra fysieke opdracht of veranderde toestemming. Actuele uitleg/hulp, installatie/rollback, testverslag en handoff worden samen bijgewerkt. De definitieve volledige suite behaalt **2521 geslaagde tests in 18.76 s**, inclusief tien nieuwe module-/frontendregistratiegevallen. Syntax- en releasecontroles zijn groen; de volledige browsergate is niet uitgevoerd. Details: `docs/TESTRESULTATEN_BETA51.md`; geen bewijsclaim voor de specifieke live HTTP-/WebView-oorzaak, geladen appkaart of fysieke toestelactie.

## 1.0.0-beta.50 — 2026-10-04

- Herstelt de herhaalde boilerstabiliteitscontrole tijdens de bestaande rust tussen doelopdrachten. Een voltooide kandidaat blijft geldig zolang het actuele zonne- en guardbewijs geldig blijft; werkelijk verloren zonnebewijs, koeling en te grote meetgaten behouden hun bescherming.
- Behoudt de minimumtijd van standaard 1800 seconden sinds de laatste werkelijk verstuurde doelopdracht, ook normaal herstel of verlaging. Een onuitgevoerd hoog voorstel krijgt geen eigendoms- of start-hystereserechten.
- Het overzicht en de warmwaterdetailkaart geven de actuele uitvoeringswachtreden voorrang op een gunstig beleidsadvies. Een gunstig zonneadvies verbergt de opdrachtrust of andere echte blokkering niet meer; voorstel, native doel en tanktemperatuur blijven afzonderlijk.
- Behoudt alle beta.49-instellingen, geldige leerdata en bron-, koel-, comfort-, ACK-, AEG-, prioriteits- en Wallboxregels. Actuele uitleg/hulp, installatie/rollback, testverslag en handoff worden samen bijgewerkt. De definitieve samengestelde suite behaalt **2511 geslaagde tests in 17.08 s**, inclusief 31 werkelijke Node VM-kaartweergaven. Syntax- en releasecontroles zijn groen; volledige browserproeven zijn niet opnieuw uitgevoerd. Details: `docs/TESTRESULTATEN_BETA50.md`; geen live installatie of fysieke opwarming geclaimd.

## 1.0.0-beta.49 — 2026-10-04

- Serialiseert pending batterijopdrachten met gewone laststarts/verhogingen, AEG-deadline-START, vermogensoverdracht en veilige klimaatvrijgave bij verwijderen. Nieuw P1-bewijs en de bestaande wachttijd blijven na batterijactie vereist; veilige reductie en beschermde cycli blijven behouden.
- Vereist verse passende batterijvermogenrapportage van ná de opdracht, duurzame intentie vóór actuatie en geldige actuele SoC. Neutrale verwijdering vraagt werkelijk neutraal vermogen én een neutraal numeriek doel; ontbrekende bronnen en fouten geven geen automatische retry. Ondersteunde input_number-actuatoren gebruiken hun juiste domein; gekoppelde Wallbox-actuatoren/scripts worden geweigerd.
- Behoudt ontbrekende forecasturen/staart als onbekend, zonder fictief nulbewijs in voorspelling of kwaliteit. Verstreken UTC-tijd voorkomt dubbele/overgeslagen planuren bij zomer-/wintertijd. Replay vraagt volledige werkelijke lokale dagen van 92/96/100 kwartieren en bewaart nulprijzen.
- Behoudt structuur, eenheden en enums bij consistente pseudonimisering van exportnamen, IDs en verwijzingen, inclusief korte en historische labels.
- Beveiligt setup/unload en startafbreking tegen achterblijvende callbacks of opslag van gedeeltelijk geladen gegevens. Ongeldige afzonderlijke pending-/optie-/archiefrecords blokkeren geldige andere records niet. Klimaatdeactivatie en zonebindingswijzigingen wachten ook bij een tijdelijk onbereikbare eigen coastzone.
- Vereist veilige vrijgave vóór overschakelen naar Alleen bekijken. Pauze geeft uitsluitend eigen coast of een passend bevestigd eigen numeriek batterijdoel terug; handmatige bediening/scripts blijven beschermd. Vervangende batterijdoelen verrekenen eigen gemeten flow, readonly/foutstromen en native actuatorgrenzen. Ontbrekend actueel PV-vermogen wordt geen thermische nulmeting.
- Behoudt alle beta.48-beschermingen, instellingen en geldige leerdata zonder algemene reset of nieuw actuatorrecht. Actuele uitleg, optieshulp, handoff, installatie/rollback en testverslag worden samen bijgewerkt. De definitieve samengestelde suite behaalt **2464 geslaagde tests in 13.90 s**, inclusief dertien werkelijke Node VM-klimaatkaartweergaven. Lokale release-/syntaxcontroles zijn groen; volledige browserproeven zijn niet opnieuw uitgevoerd. Details: `docs/TESTRESULTATEN_BETA49.md`; geen live installatie of fysieke toestelactie geclaimd.

## 1.0.0-beta.48 — 2026-10-03

- Wijzigt bewust het beleid voor handmatige OFF-zones: zij blijven uit tot de gebruiker zelf AUTO kiest, ook bij harde comfortoverschrijding, verlopen rusttijd, herstart of verwijderen. De oudere harde-comfortuitzondering vervalt; alleen bewezen eigen OFF/coast-zones mogen automatisch worden vrijgegeven.
- Herstelt klimaatopdrachtbeheer met per-zone persistent eigendom/bescherming en geen replay van pending of onzekere opdrachten. Een vertraagde AUTO-terugmelding na gebruikers-OFF die pending AUTO annuleerde herstelt geen automatische controle; expliciete gebruikers-AUTO blijft vereist. Ontbrekende/ongeldige ruimteactie wordt niet als idle-leerbewijs gebruikt.
- Beoordeelt coastzekerheid op de werkelijk benodigde voorspelde respons: passief en zon waar gebruikt, verwarm-/koelrespons plus bestaande reactievertraging bij relevante comfortgrens. Ontbrekende ongebruikte koelervaring blokkeert een voldoende geleerd verwarmingspad niet; de legacy volledige confidence blijft vergelijkingsinformatie.
- Maakt modelstatus, actuele relevante zekerheid en echte samples/dagen/episodes zichtbaar en benoemt winter-/zomerweer als context zonder actieve vraag te claimen. Winter-/zomercoast blijft standaard uit.
- Verwerpt restored, toekomstige en ongeldige operationele bronwaarden voor vermogen, Wallbox en boiler. Een onzekere AEG-START wordt alleen met een nieuwe betrouwbare fase-terugmelding van ná START opgelost. Handmatige toestelvraag kan een fout of interlock niet overrulen; bestaande minimumlooptijden en beschermde cycli blijven gelden.
- Laat ongeldige of meer dan 36 uur oude dynamische prijsbronnen terugvallen op het ingestelde vaste tarief en behoudt tijdposities bij ontbrekende prijsrijen.
- Voorkomt foutieve geleerde fasetoewijzing wanneer andere gemeten toestellen tijdens een gecontroleerde vermogensstap veranderen. Bij upgrade worden uitsluitend oude gecontroleerde fasewaarnemingen zonder dit isolatiebewijs niet hergebruikt; geldige passieve/nieuwe geïsoleerde waarnemingen, handmatige hints en instellingen blijven behouden. Ongeldige opgeslagen leerregels worden afzonderlijk overgeslagen zonder geldige andere gegevens te wissen.
- Behoudt beta.47-herstartherstel en bestaande actuatorgrenzen zonder algemene leerreset of nieuwe DHW-/AEG-/Wallboxopdracht. Werkt actuele uitleg, optieshulp, overdracht, installatie/rollback en testverslag samen bij. De definitieve samengestelde suite behaalt **2170 geslaagde tests in 8.72 s**, inclusief acht werkelijke Node VM-kaartweergaven; lokale release-/syntaxcontroles zijn groen. Volledige browserproeven zijn niet opnieuw uitgevoerd. Details: `docs/TESTRESULTATEN_BETA48.md`; geen live installatie of fysieke klimaatrespons geclaimd.

## 1.0.0-beta.47 — 2026-10-03

- Herhaalt gewone herstartcontrole automatisch wanneer eerder beheerde toestelbronnen later laden en hervat daarna de bewaarde gebruikersmodus. Die hervatkeuze blijft persistent; een bewuste latere Alleen bekijken-/Pauze-keuze vervangt haar. Minimumlooptijden beginnen bij de echte nieuwe waarneming.
- Laat een gewone boilerherstartcontrole modulelokaal automatisch afronden met verse temperatuur-, doel- en beschermingsdata, zonder oude doelopdracht te herhalen. Pending doelen vereisen een nieuwe rapportage na herstart en de bestaande adapterwachttijd; gewijzigd doel, echte fout en handmatige overname blijven beschermd.
- Lost uitsluitend een door herstart ontstane AEG-START-onzekerheid op wanneer betrouwbaar lopend of voltooid bewijs terugkeert. Geen tweede START, geen nieuwe APP-aanvraag en geen algemene foutreset.
- Respecteert tijdens herstart gewijzigde numerieke instellingen door eigendom los te laten en de bestaande handmatige rusttijd te behouden. Bevestigde lopende/voltooide AEG-cycli verbruiken ook hun APP-aanvraag; later Idle kan geen oude belading herarmen. Open boilerherstel telt als busy voor veilig verwijderen.
- Repareert éénmalig oude tijdelijke Observe-opslag zonder hervatmarker: alleen zonder echte fout/handmatige boilerbescherming én met een onderbroken lease van een bekend Auto-toestel of schoon routine-DHW-hersteljournal. De nieuwe marker, ook leeg, beschermt latere expliciete Observe-/Pauze-keuzes tegen opnieuw afleiden van Auto.
- Behoudt echte handmatige/fabrikantbescherming, fouten, onzeker opdrachtbewijs, minimumlooptijden, beschermde cycli en alle beta.46-DHW-/klimaat-/Wallboxgrenzen.
- Vernieuwt versie, actuele Home Assistant-uitleg, optieshulp, handoff, installatie/rollback en testverslag. De volledige samengestelde suite behaalt **1884 geslaagde Python-tests in 5.67 s**, inclusief 71 nieuwe herstartregressies; drie Node VM-rendergevallen zijn groen. Volledige browserproeven zijn niet uitgevoerd. Details staan in `docs/TESTRESULTATEN_BETA47.md`; live installatie of fysieke toestelactie wordt niet geclaimd.

## 1.0.0-beta.46 — 2026-10-03

- Corrigeert de onnodige extra-DHW-blokkering in Panasonic AUTO/HEAT_COOL: bij exact geregistreerde `aquarea` is een actuele native `hvac_action=idle/off` betrouwbaar. Een algemene `PUMP`-taak of oude/niet herkende optionele taakdata overschrijft die actie niet.
- Behoudt fail-closed bescherming voor ontbrekende, oude, restored of onbeschikbare klimaatbronnen en de oudere `panasonic_cc`-AUTO-ambiguïteit; daarvoor blijft actuele expliciete `IDLE/WATER`-taakinformatie vereist. Echte koeling en actieve ruimteverwarming/preheating/defrosting houden hun bestaande voorrang.
- Laat alleen bewezen koeling de koeluitloop starten of verlengen. Onbekende informatie blokkeert terwijl zij ontbreekt, maar veroorzaakt na betrouwbaar bronherstel geen nieuw verzonnen halfuur wachttijd.
- Behoudt ruwe taakdiagnostiek en conservatief leren: `PUMP` bewijst geen compressoractie en wordt geen normale rustsample. Alle beta.45-ACK-, review-, eigendoms-, comfort-, hygiëne-, AEG-, prioriteits- en Wallboxgrenzen blijven intact.
- Werkt versie, actuele uitleg, optieshulp, installatie/rollback en het actuele overdrachtsdossier samen bij. De volledige samengestelde suite behaalt **1813 geslaagde Python-tests in 6.79 s**; lokale release-/syntaxcontroles zijn groen. Browsercontroles zijn niet opnieuw uitgevoerd. Details staan in `docs/TESTRESULTATEN_BETA46.md`; live installatie en fysieke opwarming worden niet geclaimd.

## 1.0.0-beta.45 — 2026-10-02

- Corrigeert de exacte adapterherkenning voor vertraagde boilerdoelbevestiging: zowel `aquarea` als `panasonic_cc`, via geregistreerde integratieherkomst en zonder naamheuristiek. De live Aquarea Smart Cloud 1.0.61-koppeling publiceert optimistisch en vraagt pas na tien seconden geforceerd op; beta.44 miste het domein `aquarea`.
- Accepteert voor deze water-heateradapters geen onmiddellijke lokale doelweergave als opdrachtbevestiging. Een passende latere Home Assistant-rapportage blijft vereist en bewijst geen fysieke opwarming of onafhankelijk LIVE apparaatbericht.
- Behoudt de native read-only taakbron, alle handmatige/eigendoms-/review-, koel-, hygiëne- en elektrische beveiligingen en het bestaande contract van andere water-heateradapters. Geen nieuwe Powerful-/Force DHW-, Wallbox- of klimaatmodusopdrachten.
- Werkt versie, actuele uitleg, optieshulp, installatie/rollback en testverslag samen bij. De definitieve softwaregate behaalt **1773 Python-tests in 10.05 s** en **veertien browsercontroles** met nul fysieke actuatoroproepen. Beta.44 blijft een onveranderlijke gepubliceerde en geladen release; beta.45-publicatie, installatie en latere live-doelbevestiging zijn nog open.

## 1.0.0-beta.44 — 2026-10-02

- Maakt de effectieve starttoewijzing na hogere prioriteiten en reserves zichtbaar, naast de ruwe vrije injectie.
- Reserveert geen EV-vermogen bij verse geldige lage laadkracht plus expliciet geen laadvraag, geen verbonden auto of bekende inactieve status. Herkent Zonne-auto · wacht op auto compatibel zonder eigen waardelijsten te herschrijven; Wallbox blijft read-only.
- Verdeelt een lopende AEG-beurt en extra 60 °C proportioneel met conservatieve toestel-/comfortreserves, echte net-/PV-ruimte en geen Wallboxkrediet voor extra 60 °C.
- Scheidt gemeld en voorgesteld boilerdoel en beschermende pauze op het dashboard; ondersteunt een expliciete native taakbron zonder HEAT/COOL- of compressorclaim. De eerste vertraagde ACK-guard herkende alleen `panasonic_cc`; het live domein `aquarea` vereist daarom de beta.45-correctie.
- Corrigeert opties opslaan zonder afhankelijkheid van `form.elements`. Softwaregate: 1760 Python-tests en veertien browsercontroles; publicatie, pakketten, HACS-installatie en geladen backend/kaart zijn afzonderlijk bevestigd.

## 1.0.0-beta.43 — 2026-10-02

- Toont werkelijk actieve toestellen en programma's in Overzicht. Werkelijk autoladen krijgt dezelfde actieve rand/status als andere toestellen; een gekozen laadmodus, oude meting of ingeschakelde regeling is geen bewijs van actief verbruik.
- Toont bij de Wallbox een actuele fabrikantwachtreden, de afzonderlijke SolarPilot-verdelingsregel en de laatst waargenomen laadstop. Bewaart maximaal 30 laadperioden; ontbrekende oorzaken, herstarts en meetonderbrekingen worden niet als bewezen laadstops ingevuld. Wallbox-bediening blijft uitgesloten.
- Voegt een zichtbare Terug-knop en veilige browser-/muis-Terug/Vooruit toe. Niet-opgeslagen invoer wordt beschermd; Vooruit herhaalt geen opslag of toestelopdracht.
- Houdt een aparte, maximaal 90 dagen bewaarde schatting bij van het financiële voordeel van automatisch gestuurd zonverbruik. Handmatige starts/boosts zijn uitgesloten; een ontbrekende vergelijking zonder SolarPilot blijft nadrukkelijk geen bewezen extra besparing.
- Voegt een optionele maandag-startdeadline voor de afwasmachine toe. Andere dagen houden hun gewone deadline; bestaande aanvragen veranderen uitsluitend na expliciete bevestiging, zonder herarming of herhaalde START.
- Maakt de startvermogensuitleg precies: vrije zonnestroom, voorwaardelijk beschikbaar vermogen van autoladen en het totaal voor dit toestel. Een ontvangen APP-aanvraag wordt niet als ontbrekend aangeduid alleen omdat de verbindingsterugmelding oud is; een lopende cyclus toont geen startchecklist.
- Maakt de avondvoorraad warm water apart zichtbaar onder Voorrang: deze mag indien nodig zonnestroom gebruiken waarmee de auto nu laadt, uitsluitend bij een bevestigde, actuele zonnelaadsessie. Het ingestelde maximum (standaard 55 °C) en alle comfort-, koel-, sterilisatie- en elektrische grenzen blijven gelden. Extra 60 °C blijft alleen echt restoverschot gebruiken; SolarPilot bedient de Wallbox niet.
- Publiceert onder een nieuw beta-versienummer met bijbehorende actuele uitleg, installatie/rollback en testverslag. Bestaande tags en releasepakketten blijven ongewijzigd. Softwareverificatie en werkelijke live acceptatie worden afzonderlijk vastgelegd.

## 1.0.0-beta.42 — 2026-10-02

- Voegt bij een herkende handmatige boilerpauze een gerichte **Hervat**-actie toe. Zij is alleen beschikbaar buiten Automatisch regelen en zonder wachtende opdracht, beëindigt uitsluitend de SolarPilot-rust en schrijft niet direct een temperatuur.
- Toont onder **Voorrang** de effectieve uitkomst naast de bewaarde Wallbox-toestemming. Een opgeslagen Ja blijft bewaard, maar is onder Auto laden zichtbaar niet effectief; verplaatsen of opslaan verleent geen actuatorrecht.
- Corrigeert zichtbare DHW- en Wallbox-termen en de hulptekst voor onmiddellijke terugval bij echte netafname, zodat interface en werkelijk beleid hetzelfde zeggen.
- Begrensd wissen van leergegevens wist alleen de bedoelde lokale afgeleide Wallbox-, toestelvermogen-, PV-, fase- en klimaatleerlagen. Instellingen, historische bootstrap, operationele klimaatveiligheid en andere modellen blijven behouden; resetten stuurt geen apparaat.
- Behoudt alle beta.41-klimaat-/DHW-eigendomsgrenzen en de beta.40-AEG-recovery zonder verruiming van fysieke rechten.
- Legt de bewezen live basis vast: SolarPilot beta.41 draaide werkelijk op Home Assistant Core 2026.9.4, veilige modules waren gericht geactiveerd en de oude 60/50-boilerautomatiseringen stonden uit.
- Claimt nog geen fysieke beta.42-test van actieve koeling of een echte AEG-belading. De live Wallbox-broncontrole/reload bevestigde actuele gestopte bronversheid zonder EV-krediet; zonne-auto- en manuele overgangen blijven nog te doorlopen en onbekend of oud blijft fail-closed.
- Definitieve samengevoegde suite: **1472 tests geslaagd in 8.88 s**; alle elf browsercontroles en de bron-/documentreleasechecks zijn groen. Release-ZIP's worden pas na de publicatieworkflow inhoudelijk en op checksum gecontroleerd.

## 1.0.0-beta.41 — 2026-10-02

- Maakt **Voorrang** één duidelijke verticale bron van waarheid: beschermde regels staan vast, flexibele regels zijn verplaatsbaar en per toestel staat één begrijpelijke uitkomst voor **Mag de auto minder laden?**.
- Verbergt de oude dubbele toestelprioriteit- en Wallboxvelden ook voor het actuele schema 2. Een formulier dat vóór de centrale omzetting werd geopend kan de centrale volgorde of toestemming niet terugschrijven.
- Toont per toestel de doorslaggevende actuele regelreden plus gestructureerde startvoorwaarden, benodigd/startmargevermogen en resterende stabiliteitstijd. De geschiedenis benoemt Startreden en Stopreden afzonderlijk en verzint geen ontbrekende externe oorzaak.
- Behoudt een handmatig of extern uitgeschakelde Panasonic-zone tijdens een gewone AUTO-beslissing. Alleen de werkelijk overschrijdende zone kan bij een harde comfortgrens naar Panasonic AUTO worden vrijgegeven; verwijdering herstelt uitsluitend door SolarPilot zelf ingezette coast-zones. SolarPilot kiest nooit HEAT of COOL.
- Beperkt DHW-overschothysterese tot een aantoonbaar door SolarPilot uitgegeven en teruggemeld hoog doel. Werkelijke netafname, actieve koeling of een onbeheerde/onbevestigde extra-doelbeslissing kan de 60 °C-luxe zonder terugvalvertraging laten vervallen; manual hold en fabrikantbescherming blijven schrijfblokkeringen.
- Documenteert de live Wallbox-koppeling via één effectieve-sessiebron met volledige zonne-auto-, manueel- en gestoptwaarden. Een Full Solar-instelling alleen is geen sessiebewijs en SolarPilot blijft read-only.
- Houdt activering bewust in lagen: eerst Alleen bekijken, daarna de gecontroleerde globale regeling en vervolgens per toestel Auto. Een update, migratie of opgeslagen prioriteitswijziging verleent geen nieuw actuatorrecht.
- Behoudt de volledige beta.40-AEG-recovery: maximaal tien minuten gericht na opstart, uitsluitend één complete same-device mapping, geen APP-ticket of START tijdens migratie en alle bestaande veiligheidslocks.
- Testaantallen worden pas na de definitieve bronboomcontrole ingevuld in `docs/TESTRESULTATEN_BETA41.md`; dit changelog vermeldt geen voorlopige of afgeleide aantallen.

## 1.0.0-beta.40 — 2026-10-01

- Herstelt de bewezen Home Assistant-opstartvolgordefout waardoor beta.39 bij zijn enige recoverycontrole nog geen legacy-dashboardmarker zag, `not_applicable` vastlegde en het later volledig aanwezige AEG-profiel niet meer aanmaakte.
- Houdt uitsluitend de bestaande legacy-afwasmachinemigratie na SolarPilot-start tijdelijk actief: maximaal tien minuten, met gerichte state-events en een begrensde periodieke hercontrole. Listeners stoppen na succes, timeout of unload.
- Een late recovery wordt persistent én live toegepast, zodat het profiel zonder integratie-reload onder **Toestellen** en volgens de bestaande voorkeursregel onder **Voorrang** verschijnt.
- Herstel blijft éénmalig en fail-closed: alleen één complete, eenduidige same-device mapping van START, ApplianceState, ConnectivityState, RemoteControl, DoorState en programmaselectie kan een profiel opleveren. Ontbrekende of ambigue rollen geven geen fysiek recht.
- Rolstatus wordt zonder private Home Assistant-device-id in `dishwasher_setup` zichtbaar. Een eerder hersteld en later bewust verwijderd profiel wordt niet automatisch opnieuw gemaakt.
- Alleen het exact als legacy-recovery gemarkeerde nieuwe profiel kan de eerder afgesproken eenmalige Auto-deelname krijgen wanneer voor die identiteit nog geen gebruikersmodus bestaat. Gewone nieuwe toestellen blijven Uitgesloten en bestaande keuzes worden niet overschreven.
- De migratie verstuurt geen START, maakt geen APP-aanvraag en wijzigt geen programma. Exacte nieuwe APP-`Enabled`-overgang, gesloten deur, geldig programma, Ready To Start, actuele verbinding, één START per belading en alle elektrische/comfortlocks blijven verplicht.
- De beta.39-fixes voor lange zonwachttijd, volledige beschermde cyclusfasen en de onbewezen automatische alarmbron blijven cumulatief behouden.
- Volledige regressiesuite: **1445 tests geslaagd**; gerichte afwasmachine-/recovery-/runtime-set: **353 tests geslaagd**. Ook release-, privacy-, syntax- en documentconsistentiecontroles zijn groen.

## 1.0.0-beta.39 — 2026-10-01

- Gebouwd op de geregistreerde beta.38-bron; geen terugval naar een oudere branch of losse GitHub-state.
- Herstelt automatische AEG-starts die na langer wachten op zon konden blokkeren doordat beta.38 alle statische startvoorwaarden afzonderlijk na 300 seconden als te oud beschouwde. Alleen ConnectivityState fungeert nu als actuele heartbeat; Ready To Start, exacte `Enabled`, gesloten deur en programmaselectie blijven bruikbaar zolang ze niet unknown/unavailable/restored of werkelijk gewijzigd zijn.
- Herstelt de eerder afgesproken beschermde fasen Washing, Prewash, Main wash, Rinsing, Drying en Ado Drying naast Running/Paused. AirDry blijft dus dezelfde lopende cyclus tot End Of Cycle.
- Nieuwe legacy-recovery koppelt de optionele numerieke AEG Alerts-sensor niet automatisch als veiligheidsbron zonder bruikbare technische `DISH_ALARM_*`-vlaggen.
- Eénmalige beta.39-reparatiemigratie wijzigt uitsluitend een profiel dat aantoonbaar door beta.38 zelf als recovered werd aangemaakt: verkorte faselijst wordt hersteld en alleen een onbewezen automatisch gekozen alarmbron wordt verwijderd. Handmatige profielen blijven onaangeroerd.
- APP-startregels blijven strikt: uitsluitend nieuwe exacte `Enabled`-overgang, vóór 13:00 vandaag / vanaf 13:00 volgende dag, deadline/nettoestemming ongewijzigd, één START per belading, geen blind retry, nooit STOPRESET/PAUSE/RESUME of stekkerrelais.
- End Of Cycle blijft eventgestuurd en persistent; Off/Unavailable/Disconnected alleen bewijst geen einde.
- Centrale prioriteiten, Panasonic/DHW, Wallbox-read-onlybeleid, PV/fase/planner/analyse/leren en bestaande configuratie/leerdata blijven cumulatief behouden.
- Volledige regressiesuite na implementatie: 1434 tests geslaagd.

## 1.0.0-beta.38 — 2026-10-01

- Herstelt de concrete regressie waardoor de bestaande AEG-afwasmachine niet automatisch kon starten: de beta.35-analyse toonde wel de afwaslogica maar geen actief dishwasher-device, geen APP-ticket en geen afwasprioriteit.
- Nieuwe conservatieve éénmalige herstelmigratie reconstrueert uitsluitend de reeds bedoelde AEG/Electrolux-koppeling wanneer één eenduidig Home Assistant-apparaat alle verplichte bronnen bevat. Dubbele oude START-entiteiten worden gefilterd; PAUSE, RESUME, STOPRESET en starttijd kunnen nooit als START worden gekozen.
- Een hersteld profiel krijgt de bestaande APP-regels terug: exact `Enabled`, vóór 13:00 vandaag, vanaf 13:00 volgende kalenderdag, deadline 13:00 met bestaande nettoestemming, één START per belading, geen retry na onzekerheid en eventgestuurd End Of Cycle. Startup met APP al Enabled maakt geen kunstmatige aanvraag.
- Alleen een werkelijk hersteld legacy-profiel wordt éénmalig op Auto gezet wanneer daarvoor nog geen opgeslagen gebruikerskeuze bestaat. De migratie zelf verstuurt geen fysieke opdracht en wijzigt geen programma.
- SolarPilot-status exporteert `dishwasher_setup`, zodat ontbrekende, ambigue en herstelde koppelingen zichtbaar worden in plaats van stil uit te vallen.
- Behoudt de geldige beta.37-verbeteringen: eenvoudige namen, één centrale voorrang, nieuwe gewone toestellen onderaan, Wallbox-vermogen alleen voor toestellen die én boven de Wallbox staan én toestemming hebben, en de éénmalige veilige activering van reeds gekoppelde leer-/regelmodules.
- Afgesproken prioriteiten blijven behouden: veiligheid/fabrikantregels en noodzakelijk comfort beschermd; voorkeur-AEG vóór Wallbox wanneer actief; Wallbox vóór lagere flexibele lasten en extra 60 °C-buffer volgens de centrale lijst.
- Volledige cumulatieve regressiesuite, release-uitleg, veldhulp, overdrachtsdossier en installatiepakket worden samen vernieuwd.

## 1.0.0-beta.37 — 2026-10-01

- Eenvoudigere dashboardnamen en configuratiegroepen voor niet-technische bediening.
- Centrale zichtbare volgorde werd leidend: Wallbox-zonnevermogen kan alleen worden gebruikt door een toestel dat boven de Wallbox staat én daarvoor expliciet toestemming heeft.
- Nieuwe gewone flexibele toestellen starten onderaan de lijst; een voorkeurs-AEG-profiel blijft vóór de Wallbox wanneer die logica van toepassing is.
- Eénmalig veilig activeringsprofiel voor analyse, planner en bestaande bronafhankelijke modules; geen ontbrekende bron, veiligheidsbevestiging of actuatorrecht wordt verzonnen.
- Analyse-logregistratie volgt live het aan/uitzetten van de analysefunctie.

## 1.0.0-beta.36 — 2026-10-01

- Basislastleren scheidt duidelijke Panasonic-ruimteverwarming, -koeling, tapwater en sterilisatie van gewone huishoudlast. Zonder aparte W-meter wordt alleen uit stabiele P1+PV-start/stops een begrensde planningsschatting geleerd; realtime elektrische ruimte blijft uitsluitend op echte metingen gebaseerd.
- Wallbox-sessieherkenning uitgebreid: ingestelde modus, effectieve sessie, laadvermogen en actuele terugnametoestemming zijn afzonderlijk zichtbaar. Een kandidaat-sessiesensor wordt alleen voorgesteld bij voldoende bewijs op hetzelfde Wallbox-apparaat; er wordt nooit een entity_id verzonnen.
- Centrale prioriteitenlijst wordt bij beta.35 → beta.36 automatisch leidend met behoud van de bestaande effectieve volgorde. Beschermd: elektrische/fabrikantbeveiliging en legionella, noodzakelijk warmwatercomfort en noodzakelijk ruimtecomfort. Flexibele standaardvolgorde blijft Wallbox → ontvochtiger → extra boilerwarmte 60 °C. Wallbox-rang en per-toesteltoestemming om laadvermogen terug te nemen zijn afzonderlijke instellingen.
- Ontvochtiger en andere binaire lasten krijgen geen dubbele turn_on wanneer alleen hun geleerde/planningsvermogen wijzigt. Bestaande minimumlooptijden en anti-pendelregels blijven gelden.
- DHW gebruikt één persistente configuratiebron. De afgesproken 50 °C normaal, 46 °C bewaakte comfortgrens, -5 °C Panasonic-differentie, 50 °C zonnebuffer, 60 °C extra PV-buffer, 50 °C maximum bij actieve koeling en Panasonic 62 °C-sterilisatie blijven behouden. Configuratie, inschakeling, veiligheidsbevestiging, regeltoestemming, SolarPilot-doelbezit, Panasonic-autonomie en handmatige override zijn afzonderlijk zichtbaar.
- Klimaatbetrouwbaarheid opgesplitst in passieve temperatuurverandering, zonnewinst, verwarmingsrespons, koelrespons, reactievertraging, weerscorrectie en coast/off-feedback. Ontbrekende onderdelen worden als Nog niet geleerd/Eerste metingen/Voorlopig getoond en kunnen geen 100%-vertrouwen veroorzaken.
- PV-kalibratie behoudt minimum vijf geldige dagen, 13.800 Wp, 10.000 W omvormerlimiet, lokale schaduwdetectie en realtime-PV als waarheid. Diagnostiek toont voortaan ook bias en fout per ochtend/middag/namiddag.
- Faseherkenning onderscheidt geleerd, voldoende betrouwbaar, gebruikt voor advies en werkelijk vrijgegeven voor regeling; de expliciete regelvrijgave blijft vereist.
- Analyse-export schema 2 toont aangevraagde periode, beschikbare ruwe periode, werkelijk gedekte meettijd, dekking, eerste/laatste bruikbare meting, herstarts, offline/gat-tijd en fast telemetry. Bootstrapdata, live leerdata, berekende profielen en actuele metingen worden afzonderlijk benoemd; planberekeningen zijn geen leerdagen.
- Kwaliteitspagina herwerkt naar begrijpelijke secties Metingen, Zonnevoorspelling, Huishoudelijk verbruik, Toestellen, Klimaat en concrete aanbevolen acties; geen losse misleidende totaalscore bovenaan.
- Bestaande AEG-afwasmachinebeveiligingen blijven behouden: kort End Of Cycle event-driven opslaan, Off/Unavailable/Disconnected niet als bewezen einde, AirDry niet als einde, exact Remote Control Enabled voor start en maximaal één start per aanvraag.
- Migratie bewaart gekoppelde entiteiten, prijzen, Wallboxinstellingen, apparaten, leerdata, fase/PV/klimaat/boilerdata, bevestigingen en prioriteitsvolgorde. Incompatibele warmtepompleerdata reset alleen dat model.

## 1.0.0-beta.35 — 2026-09-30

- Cumulatief op de aangeleverde beta.34, zonder automatische herordening of reset van instellingen/leerdata.
- Nieuwe centrale tab Voorrang, stabiele editor met slepen en toetsenbord-/mobielvriendelijke pijlen, per-toesteltoestemming om autoladen te verminderen, expliciete bevestiging en conflictcontrole.
- Bestaande regeling blijft leidend tot een echte centrale wijziging. Daarna volgen realtime toestelallocatie, planner, Wallbox-relaties en afwas-afbouw dezelfde gekozen rangorde.
- Comfort, hygiëne, minimale looptijden en gestarte programma's blijven beschermd. Extra boilerwarmte is sorteerbaar tussen lagere lasten maar blijft na Wallbox en voorkeur-afwas; geen EV-vermogen voor die buffer.
- Nieuwe verbruikers komen automatisch in de lijst zonder nieuwe startrechten. Oude numerieke/globale controles kunnen een actieve centrale lijst niet overschrijven.
- Eén Export-pagina met bestaande privacy-/tijdsvensterkeuze en uitgebreid compleet analysebestand; geen upload en geen vervanging van een back-up.
- Negen tabbladen, duidelijkere verwijzingen, actuele volledige uitleg en veldhulp in dezelfde release. Native instellingen tijdens Zonnestroom, APP-/deadlinegedrag, PV-correctie en fabrikantsturing blijven behouden.
- Software- en browsertests gebruiken lokale testdubbels/voorbeelddata. Geen fysieke installatie, GitHub-publicatie of HACS-release uitgevoerd.

## 1.0.0-beta.34 — 2026-09-30

- Cumulatief op de rechtstreeks aangeleverde beta.33; alle bestaande PV-, Wallbox-, AEG- en warmwaterregels behouden.
- Configuratie toegankelijk in Zonnestroom; finale bevestiging met live/deferred overzicht. Gewone opties zonder volledige herlading, zelfde runtime, timers en statuslisteners.
- Gevoelige wijzigingen per toestel opgeslagen tot veilige vrijgave; effectieve oude koppelingen blijven ook na herstart leidend. Voorstellen individueel annuleerbaar.
- Deadline/nettoestemming: expliciete keuze huidige APP-aanvraag of alleen volgende beurten; geplande dag en eenmalige toestemming behouden.
- Toestellen beheren: toevoegen, instellingen, koppelingen, planning, historie en vervangen. Categorie en technische adapter afzonderlijk.
- Vervangen krijgt nieuw ID, geen oude koppelingen, meetprofielen, APP-vrijgave of automatische deelname. Oud profiel gearchiveerd; bestaande bewaartermijn blijft gelden.
- Native virtuele entiteiten dynamisch toevoegen/verwijderen zonder bronapparaten te wijzigen; archiefhistorie en analyse-export uitgebreid.
- Optimistische samenvoeging, bronduplicaat- en opslagfoutcontroles; vraagtekens en één actuele release-uitleg bijgewerkt.
- Geen nieuwe generieke merkintegratie voor wasmachine/droogkast; geen wijziging van de fysieke installatie of publicatie uitgevoerd.

## 1.0.0-beta.33 — 2026-09-29

- Cumulatief bovenop beta.32: instelbare automatische EV-zonneverdeling voor geschikte voorrangsverbruikers, met behouden compressor-minimumtijden.
- Effectieve Wallbox-sessie naast ingestelde Full Solar; manueel/onbekend laden geeft geen EV-credit. Optionele 60 °C terugval; gewoon Panasonic-comfort en sterilisatie blijven beschermd.
- Forecast.Solar-registerdetectie en guarded lokale coordinatoradapter, geen nieuwe HTTP-oproepen. Eén primaire PV-configuratie, expliciete fallbackbronnen.
- Robuuste 15-minutenkalibratie per zonnestand/seizoen, 13,8 kWp/10 kW-clippingbewaking, startup/cloud/outlierfilters, gradual bounded multi-day learning en persistente modelversie.
- Ruwe/gecorrigeerde horizon, kWh-integratie, 14 sensoren, admin PV-diagnose met grafiek/dagtabel en bevestigde PV-only reset; analyse-export uitgebreid.
- Opgeruimde Planning-samenvatting, Onderzoek & instellingen en nieuwe concrete leervragen; geen modals sluiten bij telemetrie.
- AEG APP/13:00/next-day en event-einde, prioriteiten, 50/46-DHW zonder52-herstel en bestaande leerdata blijven behouden. Geen nieuwe fasegewijze afwasoptimalisatie zonder Shelly.
- Zie docs/BETA33_INSTELLEN.md voor migratie, sessiebron en beperkingen; tests staan in het bijgevoegde testverslag.

## 1.0.0-beta.32 — afwasmachinevoorrang onder warmtepompcomfort

- Standaard voorkeursprofiel: gewone warmwater-/vloerregeling en noodzakelijke avondvoorraad eerst; daarna AEG-afwas vóór Wallbox, ontvochtiger en extra 60 °C.
- Afzonderlijke beschermde zonnestart met bestaand EV-zonnevermogen, zonder Wallbox-opdrachten of uitbreiding van elektrische ruimte. Nieuwe actieve status en netto balans worden gecontroleerd; geen afwas-rollback. Tijdelijke netafname mogelijk.
- Alleen benodigde lagere, eigen, gemeten lasten na stabiliteit vrijgeven; compressor-minimumlooptijd en verse bevestiging/P1 blijven vereist.
- Klaar voor morgen reserveert vandaag niets. Deadline verandert geen comfort- of elektrische grens.
- Zonder Shelly conservatieve nominale reservering; volledige faseprofielplanning blijft expliciet voor de latere Shelly-update.
- Vraagtekens, voorrangskaart, analysevelden, herstelmelding en actuele uitleg in dezelfde release.
- Bestaande AEG-profielen krijgen de twee voorkeurskeuzes standaard aan; bestaande Auto/Uitgesloten, mapping en fysieke APP-vrijgave blijven ongewijzigd. Keuzes kunnen uit.

## 1.0.0-beta.31 — APP-start, volgende dag standaard en betrouwbare eindeherkenning

- Nieuw AEG-profiel: fysieke Delay Start/APP-vrijgave, exact Enabled; geen native timer of extra klaarzetknop.
- Vóór 13:00 vandaag; op/na 13:00 standaard volgende kalenderdag. Instelbaar alternatief dezelfde dag.
- Uiterlijk 13:00 op de geplande dag met expliciete nettoestemming; nooit elektrische limieten of apparaatvoorwaarden omzeilen.
- Vast schema over herstart; één belading maximaal één START; geen retry van onzekere opdrachten.
- Kort End Of Cycle direct vastleggen en onthouden, ook na Off/Disconnected/herstart. AirDry blijft nadrogen.
- Aparte Cycle phase-meting en AEG-technische alarmvlagcontrole, geen oordeel op enkel Alerts-teller.
- APP-plan/eindstatus zichtbaar in kaart, uitleg bij elke nieuwe optie en volledige analyse-export.
- Cumulatief: behoudt beta.30 leren/vragen, beta.29 analyse-export en alle bestaande warmwater-/Wallbox-/historiefuncties.
- Bestaande fysieke rechten en handmatige AEG-profielen worden niet stilzwijgend aangepast.

## 1.0.0-beta.30 — Leren, toetsen en gerichte vragen

- Nieuw: Leren & vragen-popup met echte meetbasis voor alle bestaande modellen, gerichte keuzes, antwoordgeschiedenis, optionele HA-meldingen en admin-only API.
- Restverbruik leren tijdens Wallbox/eigen lasten waar actuele, aparte meters een betrouwbare balans geven; geen schattingen, hiaten of dubbele meters als leerwaarheid. Afwijzingsredenen en beschermde boilercontext apart geregistreerd.
- Recente basislastvariant in de achtergrond vergelijken op latere dagen; uitsluitend na jouw toestemming en aantoonbare verbetering binnen ±25% toepassen. Bij slechter bewijs terug naar gewoon profiel. Geen versoepeling van fysieke regels.
- Eerlijke labels: basislastvertrouwen is geen totaal huisvertrouwen. Aparte daglicht-PV-fout, bias, kalenderdagen en nieuwe meetdekking; geen reconstructie van oude dekking.
- Inclusief modellen, vragen en antwoorden in bestaande analyse-export; begrensd lokaal, geen automatische upload.
- Geen nieuwe AEG APP-start-/deadline-logica in deze release; bestaande beta.29 adapter behouden. Alle boiler-/Wallbox- en eerder vrijgegeven functies cumulatief behouden.

## 1.0.0-beta.29 — AEG-start en volledige analyse-export

- Toegevoegd: afzonderlijk AEG/Electrolux-start-only profiel met echte START-knop, gereedmelding, verbinding, remote-start, deur en geselecteerd programma.
- Per geladen afwasbeurt een bevestigde eenmalige klaarzettoestemming; pas native START bij actuele zonne-/plannervoorwaarden. Nieuwe koppelingen blijven Uitgesloten.
- Geen plugrelais, STOPRESET, PAUSE of RESUME. Een lopende cyclus blijft beschermd bij netafname, Pauze, uitsluiting en Wallbox-voorrang. Geen blinde herhaalstart na een onzekere opdracht/herstart.
- Voorbereid op exclusieve Shelly W/kW-meting; complete cyclus-/faseprofielen per programma, onbemeten fasen blijven onbekend. Oude geschatte fasen worden niet als echte meting geïmporteerd.
- Toegevoegd: admin Analyse-export-popup (JSON, 1h/24h/7d) met alle module-instellingen, bronwaarden/attributen/versheid, modellen, beslissingen, eigen foutlogs, verbruikershistorie, energiekosten en beschikbare tijdreeksen.
- Lokale begrensde registratie, configureerbaar; namen standaard gepseudonimiseerd, gevoelige velden gefilterd, geen automatische upload. Exportopbouw buiten de event loop. Private exports worden door public-preflight geweigerd.
- Nieuwe configuratieopties hebben release-gebonden vraagtekenuitleg. Bestaande beta.28-warmwatersturing en eerdere cumulatieve functies blijven behouden.
- Geen live HA- of GitHub-wijzigingen door het pakket; zie docs/AFWASMACHINE_EN_ANALYSE.md voor activering en testgrenzen.

## 1.0.0-beta.28 — 2026-09-28

- Onafhankelijk normaal boilerdoel (nieuw 50 °C) en bewaakte comfortgrens (nieuw 46 °C). Geen afgeleide tijdelijke verhoging om de Panasonic-differentie te omzeilen.
- Ochtendcontrole herstelt uitsluitend het normale doel; oude ochtend-/noodboost-latches worden niet afgespeeld. Geen Force DHW of mode-/compressoropdrachten.
- Expliciete waarschuwing: 50 °C met -5 °C differentie laat nominale herstart rond 45 °C toe. Geen minimumtemperatuur- of hygiënegarantie.
- Begrensde avondvoorraad uit echt beschikbare zon: één berekende reserve per dag, geen opkruipend setpoint om starten af te dwingen, behoud voltooiing na herstart.
- Extra zonne-opwarming wacht standaard bij bezige/onbekende ruimteklimaatactie en 30 minuten tussen extra verhogingen. Normale doelherstelling en beschermende verlaging blijven beschikbaar.
- Bestaande normale doelen, bronnen, rechten en leerdata blijven behouden via expliciete migratie; 50/46-profiel bewust kiezen bij bestaande installaties.
- Dashboard, actuele uitleg, optie-vraagtekens, native beschrijvingen en instelhandleiding tegelijk bijgewerkt. Nieuwe software- en browserregressies.

## 1.0.0-beta.27 — 2026-09-28

- Release-bound Nederlandse optie-uitleg voor alle wizardvelden en directe klimaat/planner/boileropties, onafhankelijke toegankelijke hulpdialogen en native HA-beschrijvingen.
- Geïntegreerde configuratiewizard gebruikt HA's bestaande admin-only optiesflow; bewaarde velden en hulp overleven live dashboardupdates.
- Alleen-lezen Wallbox-laadprofiel met same-device herkenning, expliciete fasebron of handmatige 1-/3-fasenkeuze, huidige25-A-terugval, bronactualiteit en ICP-uitsluiting.
- Optionele nachtrust tot stabiele zon, gemeten ochtenddoel45 °C om09:00 en beperkte avondvoorraad uit laatste bruikbare zon. Begrensd tankleren en expliciete aannames; geen temperatuurgarantie.
- Gewoon warmtepompcomfort vóór autonoom EV-laden; extra60 °C uitsluitend echt residuale injectie. Geen opdrachten naar Wallbox.
- Koeluitloop aanbevolen30 minuten en optionele voorspellende koelblokkering met bestaande thermische/weerdata. Nacht-/ochtend- en fabrikantbeveiligingen blijven gescheiden.
- Standaard zonne-stabiliteit300/300 seconden; bestaande opgeslagen wachttijden blijven behouden.
- Stabiel DHW-eigenaarschap blokkeert ruimteklimaat niet permanent; pending/fout-/hygiënebescherming blijft.
- Vaste testklok voor twee bestaande DHW-tests voorkomt afhankelijkheid van een echte maandagse hygiëneperiode. Nieuwe regres­sietests voor koude start, hele-gradenmetingen, DST, bescherming, EV-prioriteit, profielbronnen en UI.


## 1.0.0-beta.26 — Mobiele navigatie, manuele bediening, automatische herstartreconciliatie en 20% batterijverlies

- Mobiel SolarPilot-dashboard krijgt een eigen menuknop die het normale Home Assistant-zijmenu opent; desktopnavigatie blijft ongewijzigd.
- Verbruikers tonen fysiek AAN, SolarPilot-eigenaarschap, externe activiteit, werkelijk gemeten verbruik en manuele toestand visueel duidelijker.
- Nieuwe expliciete **Manueel starten**- en **Manueel stoppen/vrijgeven**-acties met bevestiging. Manuele start mag binnen de softwaregrenzen netstroom gebruiken; minimumrust, minimumlooptijd, vrijgave, fouten en overige beveiligingen blijven gelden.
- Na een Home Assistant/SolarPilot-herstart worden bekende echte AAN/UIT-toestanden automatisch gereconcilieerd. Een eerder door SolarPilot beheerd toestel hoeft niet eerst uit; de opgeslagen modus kan daarna automatisch hervatten zonder oude opdrachten te herhalen. Alleen onbeschikbare/onzekere status blijft handmatige controle vragen.
- Voor deze installatie is het voorlopige eenfasige Full Solar-minimum voor Wallbox-voorrang standaard **1380 W**; de waarde blijft instelbaar.
- Batterij-what-if gebruikt standaard **80% round-trip efficiëntie = 20% totaal batterij-/omvormerverlies**. Live simulatie verwerkt dit fysiek over laad- en ontlaadpad; historische bootstrapresultaten worden conservatief naar dezelfde efficiëntie omgerekend wanneer hun bronaanname afwijkt.
- Cumulatief bovenop beta.25; beta.22–beta.25 hoeven niet afzonderlijk gepubliceerd of geïnstalleerd te worden.

## 1.0.0-beta.25 — Dagoverzicht en sessiehistoriek per verbruiker

- Nieuwe Dagoverzicht-knop per verbruiker: totale ingeschakelde/actieve tijd per dag, 7/30-dagenkeuze, tijdlijn en sessies met start- en stopredenen.
- Alleen bevestigde statusovergangen worden starts/stops; externe bediening en onbekende beginsituaties worden duidelijk onderscheiden. Herstarts, meetgaten en gemiste bevestigingen leveren geen verzonnen draaitijd of stop op.
- Lokale, begrensde opslag met dagopsplitsing rond middernacht en zomer-/wintertijd. Behoud bij gewone updates; eigen historieopslag wordt bij definitieve verwijdering meegenomen.
- Authentieke alleen-lezen Home Assistant-WebSocket-query met controle van leesrechten, alleen voor het gekozen toestel en de gekozen dag. Ondersteunt de schema-engine van zowel oudere als nieuwere HA-WebSocket-API's.
- De aparte popup behoudt DOM, datum, scroll en open details tijdens vijfsecondenupdates. Volledige sessies staan niet in de gewone statusattributen en worden alleen opgevraagd zolang nodig.
- Nieuwe model-, runtime-, permissie- en browsercontroles; complete actuele uitleg in Home Assistant en documentatie bijgewerkt. Geen versoepeling van veiligheids- of schakelregels.
- Cumulatief: bevat ook beta.22–beta.24; tussenliggende publicaties/installaties zijn niet nodig.

## 1.0.0-beta.24 — dagkosten en Wallbox-voorrang per verbruiker

- Cumulatief: bevat de batterij-starttimingfix van beta.22 en stabiele uitklappers/browserrefresh van beta.23.
- Behoud van de bestaande netto planningskost met zichtbare import/export/PV-uitsplitsing; aparte dagkost uit gemeten P1/PV, meetdekking, prijswijzigingen en herstartbehoud.
- Voorkeur per verbruiker: globale keuze volgen / dit toestel eerst / Wallbox eerst met gebruik van klein overschot.
- Wallbox blijft alleen-lezen. Minimum zonnelaadvermogen expliciet bevestigen; laadvraag, hysterese, veilige compressorvrijgave, begrensde startwachttijd en terugval zonder herhaaljagen.
- Leeg dagdoel blokkeert geen realtime flexlast meer via forecastuitstel.
- Nieuwe regressietests; actuele uitleg in Home Assistant en documentatie bijgewerkt.

## 1.0.0-beta.23 — Rustige live-interface en cumulatieve update

- Bevat alle fixes uit beta.22; beta.22 hoeft niet afzonderlijk geïnstalleerd of gepubliceerd te worden wanneer rechtstreeks vanaf beta.21 naar beta.23 wordt bijgewerkt.
- Bewaart opengeklapte dashboardsecties tijdens live SolarPilot-updates, zodat details niet meer om de vijf seconden dichtklappen.
- Verwijdert de fade-animatie bij gewone telemetrie-updates; tabwissels en bediening blijven direct reageren zonder zichtbare volledige kaartrefresh.
- De Uitleg-tab slaat een herbouw over wanneer alleen niet-zichtbare realtime meetwaarden veranderen.
- De 5-seconden regelcyclus en veiligheidslogica blijven ongewijzigd; deze release optimaliseert vooral de browserweergave en verandert geen toestelbeslissingen.

## 1.0.0-beta.22 — Deterministische batterij-opstarttiming

- Herstelt een platformafhankelijke timingfout waarbij de allereerste toekomstige batterijopdracht op een pas opgestarte Linux/GitHub-runner ten onrechte door het minimuminterval kon worden geblokkeerd.
- Een verse batterij-runtime gebruikt nu expliciet 'nog geen eerdere opdracht' in plaats van monotone tijd 0 als impliciete vorige opdracht.
- Het minimuminterval blijft ongewijzigd gelden na een echte batterijopdracht en na een herstart/reconciliatie.
- Voegt een regressietest toe die een host met slechts 5 seconden monotone uptime simuleert.
- Geen wijziging aan de huidige ontvochtiger-, Wallbox-, boiler- of klimaatregeling.

## 1.0.0-beta.21 — Runtime-fix na eerste flexlast

- Herstelt een `NameError` in het toesteloverzicht (`i` → toestel-ID) waardoor de hoofdstatussensor en daardoor de SolarPilot-config entry konden mislukken zodra een flexlast was toegevoegd.
- Voegt een regressietest toe zodat een toesteloverzicht met cyclusprofiel niet opnieuw op deze fout kan stuklopen.
- Corrigeert Home Assistant-statistiekmetadata voor energie-entiteiten: dagzonne-energie gebruikt `total_increasing`; de batterij-what-if energie gebruikt `total`.
- Verplaatst lezen/verwijderen van de privébundel en historische bootstrap uit de Home Assistant event loop naar executor-werk, zodat de `read_text` blocking-call waarschuwing verdwijnt.
- Werking en veiligheidslogica blijven verder ongewijzigd; bestaande configuratie, privébundel, leerdata en toegevoegde verbruikers blijven behouden.

## 1.0.0-beta.20 — Public HACS/GitHub release

- Publieke HACS-build opgeschoond: geen woning- of installatie-specifieke entity-ID's meer in first-install defaults.
- Eerste installatie laat de gebruiker net/PV en overige bronentiteiten expliciet kiezen; alleen universele `sun.sun` mag veilig worden voorgesteld.
- `hacs.json` rendert de README expliciet in HACS.
- GitHub-validatie uitgebreid met HACS Action, Home Assistant hassfest, syntax-, documentatie- en privacy/preflightchecks.
- Releasehulpmiddelen aangepast aan de ingebouwde frontend onder `custom_components/solar_pilot/frontend`.
- Zowel de rootdocumentatie als de in Home Assistant meegeleverde actuele uitleg worden voortaan uit dezelfde bron gegenereerd en gecontroleerd.
- Python/test-cachebestanden worden niet meer in de publicatie-ZIP opgenomen.
- Windows-publicatiescript toegevoegd voor GitHub CLI, met preflight vóór de push en zonder automatische release vóór CI groen is.

## 1.0.0-beta.18 — HACS-ready

- HACS wordt de aanbevolen installatie- en updatemethode.
- Repositorystructuur voldoet aan HACS-integratievereisten: één integratie onder `custom_components/solar_pilot`.
- `hacs.json`, HACS-validatie-workflow en tag-release-workflow toegevoegd.
- Brand-assets toegevoegd voor Home Assistant/HACS.
- Frontend blijft ingebouwd in dezelfde integratie; geen aparte Lovelace-resource nodig.
- Configuratie en leerdata blijven in Home Assistant opgeslagen en worden niet door HACS-updates vervangen.
- Veilige verwijderprocedure behouden: eerst `Verwijderen voorbereiden`, daarna config-entry verwijderen en vervolgens HACS-uninstall.
- Custom-integrationvertalingen komen uit `translations/`; verouderde `strings.json` is uit het HACS-pakket verwijderd.
- Publicatiehulpmiddel toegevoegd om GitHub owner/repository éénmalig in manifest en README in te vullen.
