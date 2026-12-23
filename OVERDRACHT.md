<!-- solarpilot-handoff-schema: 1 -->
<!-- solarpilot-handoff-version: 1.0.0-beta.121 -->

# OVERDRACHT — SolarPilot

Laatst bijgewerkt: **23 december 2026**. Actuele bron: **v1.0.0-beta.121**. Bouwbasis: gepubliceerde beta.120 `0fac273c7135b6a8854383b282d94017ce5e3045`. Installatie en rollback: `docs/BETA121_INSTELLEN.md`. Softwarebewijs en publicatievoorwaarden: `docs/TESTRESULTATEN_BETA121.md`.

## 1. Projectdoel in gewone taal

SolarPilot verdeelt het echte huidige zonneoverschot lokaal zonder toekomstige toestelpieken te reserveren. SG/warmtepomp heeft vaste toegang tot actueel coherent bevestigd autonoom Wallbox-zonnelaadvermogen. Gewone toestelvolgorde en eigen overnamerechten blijven apart. Panasonic regelt comfort, warm water, koeling en sterilisatie zelfstandig. Een toegestaan automatisch algemeen SG-contact blijft aan zolang nog bruikbare zon en actuele overige voorwaarden aanwezig zijn. Lager moduleren vraagt geen herhaling van het startvermogen; korte wolken vallen onder de bestaande tekortbuffers.

## 2. Actuele basis

Beta.121 verwerkt Aquarea v2.1.0 en de werkelijk vereiste SDK v1.7.0. De SDK kan een geaccepteerd commandodoel maximaal zestig seconden over een achterlopende LIVE-cloudpoll leggen en bewaart mislukte/onzekere opdrachten apart. SolarPilot verifieert de werkelijk geladen uitvoerbare capability en gebruikt pending of unconfirmed commandostatus niet als fysieke waarneming. Een nieuwe bevestigde LIVE-generatie kan het bestaande read-only bewijs opnieuw opbouwen. SolarPilot verstuurt geen native Aquarea-commando en installeert, vervangt of monkeypatcht de provider niet. Een tijdens een lopende aanvraag opnieuw opgebouwd instellingenformulier houdt zijn knoppen uitgeschakeld tot de aanvraag echt klaar is; veldconcept, focus en selectie blijven bij de foutweergave behouden.

Beta.120 blijft de basis voor exact één geladen officiële Aquarea-provider onder `aquarea` of `aquarea_smart_cloud`. Alle registry-, config-entry-, apparaat-, coordinator-, unique-id-, SDK-, LIVE-, waarde- en rapporttijdbewijzen moeten hetzelfde domein en apparaat bevestigen. Twee geladen domeinen, een gemengde identiteit of een onbekende variant blijft onbekend.

Beta.119 beperkt de herhaling van grote EMS-attributen op afzonderlijke sensoren. Elke deelsensor houdt de details van zijn eigen onderwerp; het complete overzicht blijft op EMS status, op de algemene Status-sensor en in de analyse-export beschikbaar. Dit vermindert statusverkeer naar verbonden schermen zonder sensorwaarden, bronactualiteit of apparaatregeling te veranderen.

Beta.118 voorkomt flikkerende SG-bediening door de kaarttijd met Home Assistant af te stemmen. De korte, uitsluitend uitleesbare tijdsaanvraag verandert geen bronrapport, lokale toestemming, handmatige eindtijd of backendregeling. Een onbruikbare tijdsreferentie blijft expliciet onbekend.

De kaart gebruikt een hoogstens 180 seconden oude server-tijdreferentie, monotoon verloop en een conservatieve retourtijdgrens van vijf seconden. Vernieuwing wordt begrensd tot hoogstens eenmaal per dertig seconden per kaart. Oorspronkelijke bronrapporten en deadlines blijven staan. Contextwissel en een laat antwoord kunnen geen oude klok overnemen. De read-only `solar_pilot/display_clock`-WS-route vereist een ingelogde gebruiker en een geladen eigen SolarPilot-entry; zij heeft geen save- of controleroute.

Beta.117 herkent de door Aquarea v2.0 gemigreerde pompstatus als `binary_sensor` op dezelfde native unique-id, config-entry en apparaatbinding. De historische `sensor`-vorm blijft ondersteund. Gelijktijdige oude en nieuwe rollen blijven ambigu en dus onbekend. De getypeerde pompwaarde, LIVE-poll, richting, zones, tankcontext en oorspronkelijke rapporttijden blijven vereist. Er is geen nieuwe bronbinding, providerinstallatie of Panasonic-opdracht.

Beta.116 voorkomt herhaald kort SG-inschakelen na verlies van noodzakelijke energiemetingen. Een bestaande bronstoprust kan niet door een tijdelijke handmatige AAN-keuze worden vervangen. Na de ingestelde rust volgen bevestigde actuele UIT en meerdere nieuwe oorspronkelijke rapporten over de ingestelde startstabiliteit. Herstart bewaart de bronherstelwacht maar hergebruikt geen opgebouwde stabiliteit. Een nieuwe keuze of Automatisch wist deze wacht niet. Automatisch herstel verlengt de oorspronkelijke handmatige eindtijd niet; bewust een nieuwe tijdsduur kiezen blijft een nieuwe vraag binnen het oorspronkelijke harde sessiemaximum. Een eerste bewuste handmatige AAN-keuze zonder voorafgaande bronstop blijft mogelijk onder de bestaande actuele voorwaarden.

Een herkenbare lopende Marstek-providerpoll mag alleen eerder volledig bevestigd bewijs voor dezelfde binding en waarde binnen zijn oorspronkelijke maximale leeftijd van 120 seconden behouden. Een eerste uitlezing zonder eerder voltooid bewijs voldoet niet. Expliciete fout, ongeldige kwaliteit, gewijzigd bronobject en verlopen veldbewijs blijven afwijzingen. Geen extra polling, bronbinding of batterijbediening. Begrensde batterijbrondiagnostiek bewaart oorspronkelijke tijden/afwijsreden; SG-gebeurtenissen benoemen gekozen programma en native taak afzonderlijk. De exacte velden en regressies volgen de actuele implementatie.

De online review onderscheidt gemergde code, stabiele releases en werkelijk lokaal geladen software. Aquarea `main`/v2.1.0 staat op `6c207f6ae2d8295961e5487fb9a91b0724faa5d5`; SDK `main`/v1.7.0 op `bc8ad9d7fbf6aeef9356deb7a5382be77ed942ad`. Er zijn geen open PR's. Een gesloten issue zonder bronfix en een publieke release bewijzen geen lokale installatie. Zie UPSTREAM_BETA121.md en het machineleesbare checkpoint.

De onderstaande beta.115- en beta.114-werking blijft behouden.

Beta.115 herstelt de route naar de bestaande Marstek-monitor: nul bestaande monitoren opent eerste configuratie, één laadt dezelfde profielidentiteit en opgeslagen velden, meerdere geven een afzonderlijke Marstek-keuze. Alleen Extra Marstek-monitor toevoegen start bewust een nieuw profiel. De algemene batterijbronmelding biedt configuratie via Batterijbron controleren in plaats van een niet toepasselijke foutreset.

De native datalist is vervangen door een begrensde filterbare entiteitslijst met eigen achtergrond, scroll en toetsenbordbediening. De dialoog volgt de beschikbare mobiele hoogte bij het toetsenbord; lange entity_id's blijven binnen het formulier. Zoektekst is geen geselecteerde entity_id. Veldfouten behouden lokale waarden om te verbeteren. Verder is een tussenstap; alleen de laatste expliciete bevestiging met Wijzigingen opslaan en geslaagde eindrespons bewijst opslag. Annuleren behoudt de bestaande configuratie. Een onzekere netwerkrespons vraagt opnieuw lezen van werkelijke opties en is geen bewijs van opslag. De kaart gebruikt voor batterij-/Wallboxconfiguratie het werkelijke storage_hub-backendmenu. Account- of integratiewissel maakt de geopende conceptsessie ongeldig; lokale invoer en late antwoorden uit de oude context mogen niet worden hergebruikt.

Beta.114 voorkomt dat een actief Marstek-monitorprofiel zonder expliciete AC-meetbevestiging wordt opgeslagen. Een bekende verkeerde native meetsoort of strijdige bekende tekenrichting krijgt een veldfout. Bestaande onbevestigde koppelingen blijven zichtbaar onvoltooid; de softwareupdate bevestigt of vervangt geen bron automatisch.

De batterijrij, algemene bronmelding, SG en analyse-export benoemen de concrete oorzaak. BatteryFleetManager.source_status() geeft valid/code/reason/battery_id/native_key/expected_native_key; source_problem() is de stringwrapper. De rij gebruikt source_code en reason. Ontbrekende bevestiging, verkeerde native bronbetekenis, onbruikbare provider en ontbrekend actueel veldbewijs blijven afzonderlijk herkenbaar. Veilige metadata bevat alleen bekende native veldlabels, geen IP-adres, MAC-adres, unieke apparaatidentiteit of ruwe antwoordcache.

De bestaande native broncontrole blijft de werkelijk gekoppelde entiteit/coordinator, geslaagde ES-methodestatus, kwaliteit, passend ontvangen AC-/SoC-veld en oorspronkelijke ontvangsttijd vereisen. HA-herpublicatie en gedeeltelijke antwoorden zonder het veld verjongen niets. Begrensd bewaard bewijs houdt de oorspronkelijke termijn, standaard maximaal 120 seconden; gewijzigde binding/coordinator wist eerder bewijs. Geen extra RPC of polling.

Basislastleren weigert een ingeschakelde batterijvloot niet meer alleen wegens haar aanwezigheid. Alle actieve profielen moeten afzonderlijk volledige expliciet bevestigde getekende AC-metingen leveren. De balans is net + PV + getekend batterijvermogen − gemeten Wallbox − gemeten beheerde lasten. Laden is negatief; ontladen positief. Oorspronkelijke brontijden blijven nodig, voor deze leerwaarneming hoogstens 120 seconden oud en onderling passend. Templates, schattingen, restored, dubbele rollen en onbekende centrale-meteroverlap geven geen leerbewijs. Generieke profielen zonder AC-bevestiging blijven onbekend en behouden overige bestaande voorwaarden. Marstek mag onbekende SoC hebben bij afzonderlijk bewezen power. Geen retroactieve historiecorrectie of realtime vrij vermogen uit een model.

De uitsluitend uitleesbare Marstek-grens, vijftienminuten-SG-buffers, minimumduur, oorspronkelijke deadlines, korte lease, vaste SG-zonnevoorrang en overige opdrachtgrenzen blijven behouden. Geen PV-aftrek of huishoudinstelling wordt automatisch uit een analyse toegepast. Het beta.116-checkpoint gebruikte Aquarea v1.10.0 en SDK v1.5.0; beta.117 verving dat met Aquarea v2.0.1 en SDK v1.6.0, waarna beta.120 de v3-prereleasedomeinwijziging en de latere defaultbranch-revert afzonderlijk beoordeelde.

## 3. Absolute ontwerpregels

- De weergaveklok is geen bronbewijs. Geen oorspronkelijke rapporttijd, backendtijd, bronleeftijd, SG-lease of handmatige eindtijd aanpassen om een schermklok te compenseren. Alleen een begrensd read-only antwoord van dezelfde actuele gebruikers-/verbindings-/entrycontext mag de kaarttijd afstemmen.
- Een SG-stop wegens onbetrouwbare noodzakelijke energiebronnen krijgt een blijvende bronherstelwacht. Tijdelijk handmatig Aan vervangt deze wacht niet. Nieuwe stabiliteit begint pas na de bestaande rust, actuele bevestigde UIT en passend nieuw oorspronkelijk bronbewijs; bronverlies wist de kandidaat. Herstart herhaalt geen stabiliteit of oude opdracht en de oorspronkelijke handmatige eindtijd blijft staan.
- De gewone Marstek-route bewerkt de bestaande monitor; nieuw aanmaken blijft een expliciete afzonderlijke route. Geen automatisch duplicaat, AC-vinkje, sensorbinding of stilzwijgende bevestiging. Een zoekterm is geen entiteitsidentiteit.
- Verder is geen opslag. De laatste bevestiging blijft verplicht. Meld opgeslagen alleen na een geslaagde eindrespons; bewaarde veiligheidsvoorstellen en effectief toegepaste opties blijven afzonderlijk. Annuleren en fouten verlenen geen apparaatopdracht.
- Een actief Marstek-profiel vraagt bewuste AC-bevestiging vóór opslaan. Een bestaande onbevestigde bron wordt niet automatisch bevestigd, vervangen of als nul gelezen. Concrete bronredenen geven geen nieuwe meting of controlerecht.
- Basislast-fleetcorrectie vereist alle actieve afzonderlijke bevestigde AC-metingen met oorspronkelijke tijd, kwaliteit en eenduidige dekking. Geen gedeeltelijke som, onbekende overlap, afgeleide bron of model als actuele vrije ruimte.
- Marstek-profiel marstek_venus_e3 is uitsluitend monitoring via bestaande HA-bronnen. Geen batterij-, modus- of reservebediening, geen extra polling en geen SoC-reserveprioriteit. Getekende AC-power met bevestigde dekking is nodig; SoC mag onbekend blijven. Geen automatische bronbinding of nulaanname bij bronverlies.
- Panasonic-entiteiten en Wallbox blijven read-only. Alleen de bewust toegewezen bestaande fysieke SG-uitgang heeft haar aparte gecontroleerde schrijfroute. Geen native temperatuur-, programma-, heater-, AUTO/OFF-, laad- of tweede-Shelly-opdracht toevoegen.
- Een door Aquarea opgedragen waarde is geen fysieke waarneming. Bij de geverifieerde commandostatuscapability moeten pending en unconfirmed leeg zijn en de gedeelde status exact bij de huidige getypeerde generatie horen. Onbekende of gewijzigde overlaysemantiek faalt gesloten; geen private staat wijzigen, geen dependency monkeypatchen en niet alleen op versienummer toelaten of blokkeren.
- Een Aquarea-uitleesroute gebruikt precies één geladen officieel domein. Registryplatform, config-entry, apparaatidentifier, coordinator-module en gerapporteerde providermetadata moeten hetzelfde domein bewijzen. Gemengde of parallel geladen domeinen blijven onbekend; een prerelease wordt niet automatisch gekozen of geïnstalleerd.
- De Aquarea-pompstatusrol mag de historische sensor of de officiële v2-binaire sensor zijn, maar alleen met exact dezelfde native unique-id, config-entry en apparaatbinding. Twee kandidaten, gewijzigde identiteit, oude of conflicterende waarde blijven onbekend. De rol verleent geen bediening.
- Actuele P1 bevat alle huidige lasten. Geen toekomstig piekvermogen of ongebruikte nominale toestelvraag als extra reserve aftrekken. De ingestelde vaste huisbuffer is een afzonderlijke expliciete marge. Ontbrekend toestelvermogen is onbekend, geen gemeten nul.
- Nieuwe opdrachten blijven geserialiseerd. Pending, opslagbewijs, echte terugmelding, stabilisatietijd en nieuwe oorspronkelijke netmeting blijven nodig. Een opgeslagen intentie is geen fysiek bewezen verbruik of vrij vermogen. Onzekere eigen SG-opdrachten behouden hun afzonderlijke herstelcontract.
- Alleen complete verse exclusieve HP-meting mag de resterende mogelijke SG-toename verlagen. Deelmetingen, restored, oude of overlappende bronnen geven geen credit. Een wijziging van raming mag nooit meetdekking verzinnen.
- De centrale volgorde van gewone toestellen, bewuste deelname, vraag, interlocks, minimumtijden en bestaande toestemming blijven gelden. Een wachtende aanvraag reserveert niets; een werkelijk startklare passende hogere kandidaat krijgt de volgende opdracht. Een lopende afwasbeurt wordt nooit gestopt om SG of een ander toestel te starten.
- SG heeft vaste zonnevoorrang op de bevestigde autonome Wallbox-sessie, ongeacht centrale of tijdelijke Wallboxkeuze. Gewone toestelvolgorde en rechten blijven ongewijzigd; hun passende kandidaat mag geen EV-credit lenen die uitsluitend SG mag benutten. Actuele coherente laaddata blijven vereist. Voorwaardelijke EV-bijdrage is geen vrije P1-injectie; handmatige, onbekende, oude, ontbrekende of tegenstrijdige bronnen geven geen credit.
- Houd echte restinjectie en het bruikbare gezamenlijke SG-zonnebudget als aparte waarnemingen. Nieuwe herstart na een automatische sessielimiet of onbekende reactie vraagt actuele UIT, minstens twee nieuwe rapporten en eenmaal startstabiliteit. Vervanging van nog lopende verzoekrust vraagt ook volledige passende oorspronkelijke opdrachtidentiteit; na gewone rust beoordeelt de huidige geldige configuratie de nieuwe aanvraag zonder permanent oudhashslot. Een bronhiaat, gewijzigde koppeling of nieuwe oorspronkelijke meettijd geeft geen fictieve terugwerkende bevestiging. Alleen deze bewezen verzoekrust is vervangbaar. Automatisch algemeen zonbedrijf mag doorlopen zonder zijn oorspronkelijke start te resetten; handmatige en andere begrensde eindtijden worden niet verlengd.
- De tijdelijke SG-/Wallboxuitzondering betreft uitsluitend de softwarematige totale importgrens. Ruwe P1, actuele afzonderlijke fasegrenzen, resterend kwartierbudget, batterijontlading, bronactualiteit, koeling, contact, eigendom en toepasselijke begrensde eindtijd blijven onafhankelijk. Relevante bronnen worden ook na awaits opnieuw gelezen.
- De episode krijgt één oorspronkelijke absolute eindtijd en eerste plafond. Uitlezen, nieuwe laadrapporten, leasevernieuwing en herstart verlengen die niet. Nieuw herstel vraagt lage ruwe P1 gedurende de bevestigingstijd en minstens twee nieuwe rapporten; rond de softwaregrens schommelen geeft geen nieuwe tijd. Bronverlies trekt de uitzondering in.
- Een bewezen firmware-update/Shelly-herstart naar werkelijk UIT veroorzaakt geen blijvende handmatige-UIT-pauze. Vereis passend oorspronkelijk eigen bewijs, dezelfde hardware/binding, actuele geldige configuratie en tijd-/uptimebewijs. Bij automatisch algemeen zonbedrijf eindigt de oude fysieke contactepisode; een nieuwe aanvraag volgt pas na verse gewone startstabiliteit en finale actuele controles met een nieuwe korte lokale lease. Een oude uurdeadline of verlopen automatische firmwarewacht wordt bij verse UIT op dezelfde actuele koppeling geen permanent slot. Dit is een echte fysieke OFF/ON-onderbreking, geen administratieve reset tijdens doorlopend AAN; alleen bij doorlopend AAN blijven de oorspronkelijke start/elapsed behouden. Handmatige en andere begrensde routes houden hun oorspronkelijke eindtijden en aparte herstelvoorwaarden. Geen blind ON-replay en zonder bewijs geen wegredeneren van fysieke handmatige UIT.
- Extern SG-AAN geeft geen eigendom of nieuw timerrecht. De oorspronkelijke vijftien minuten blijven na herstart staan. Voortzetting vraagt actuele voorwaarden en bevestiging van de korte lokale timer, zonder noodzakelijke UIT-puls. Fysieke handmatige UIT blijft beschermd; onzekere opdrachten worden niet blind herhaald.
- Een firmwareversiewijziging alleen mag geen blokkade of handmatige herbevestiging veroorzaken. Controleer dezelfde fysieke uitgang en actuele configuratie/timer automatisch; herstel de oude firmware-only-latch uitsluitend met passend bewaard hardwarebewijs en verse geldige uitlezing. Een echt ander toestel, andere fysieke koppeling of onbruikbare timer is geen firmware-only-geval. Ontbrekend bewijs en diagnostiek geven geen actuatorbevoegdheid.
- Afwasmeteractiviteit is presentatie/historie, geen START-bevestiging, ticketverbruik, programma-einde of volledig cyclusleerbewijs. Energie wordt niet over reset, gat, herstart, bronwissel of middernacht geïnterpoleerd.
- Ontbrekende, restored, boolean, niet-eindige, toekomstige of beschadigde gegevens worden geen actuele nul. Uitlezen en formatteren vernieuwen geen oorspronkelijke meettijd. Oude historie behoudt haar oorspronkelijke bronrechten en betekenis.
- Onleesbare bestaande opslag wordt niet stil overschreven. Geen privé-export, huisidentiteit, bronbinding of geheim in publieke Git-/releasebestanden.
- Iedere release werkt de canonieke actuele uitleg, optiehulp, changelog en dit dossier bij. Controleer actuele officiële upstream-HEADs en stabiele tagcommits. Publicatie vraagt alle vijf commitgebonden gates en de exacte assetvergelijking.

## 4. Actuele werking

P1/PV, eventuele batterij-/fasebronnen en toestelmetingen blijven leidend. Echte vrije injectie, compleet gemeten HP-bijdrage en voorwaardelijk autonoom EV-zonnevermogen blijven afzonderlijk. Starten vraagt minstens de actuele ingestelde startdrempel, startstabiliteit en alle finale voorwaarden; actueel bruikbare herstart na de daarvoor bewezen beëindigde aanvraag vraagt ook actuele UIT en minstens twee nieuwe oorspronkelijke rapporten.

Bij een lopend automatisch algemeen contact hoeft bruikbaar zonnebudget niet opnieuw de startdrempel te halen. Meer dan nul na de bestaande correcties is nog zon; een modulerende warmtepomp met lager vermogen kan dus blijven draaien. Meer dan standaard 600 W ruwe P1-netafname begint de importbuffer. Bij de grens of lager wordt die klok gewist. Een geldig gezamenlijk bruikbaar zonnebudget van nul begint de aparte zonnebuffer; nieuwe actuele bruikbare zon wist die klok. Beide gebruiken standaard 900 seconden. Gewone tekortvrijgave volgt ook de oorspronkelijke minimumduur van standaard 1200 seconden; de lokale lease houdt terugmeldruimte vóór die gezamenlijke grens. De klokken lopen parallel en worden niet door leasevernieuwing vernieuwd. Een tekort dat in minuut 18 begint heeft in minuut 33 zijn vijftien minuten doorlopen; de lokale lease kan door haar bevestigingsmarge iets eerder aflopen. De actuele reden benoemt zonnebuffer en resterend minimum.

De gezamenlijke oudste rapporttijd is een actualiteitsgrens, geen monotone volgorde van alle afzonderlijke meters. Terugkerende geldige bijdragers mogen geen onmiddellijke stop vóór minimum of buffer veroorzaken. Bewijs uit oude of onbruikbare noodzakelijke bronnen geeft geen nieuwe toestemming. De korte lokale lease blijft standaard 300 seconden, met actuele hercontrole bij standaard 60 seconden vernieuwing.

De Wallboxreactie heeft haar eigen absolute eindtijd, standaard 240 seconden, en versoepelt alleen de softwarematige totale importgrens. Werkelijke fase-, kwartier-, batterij-, bron-, koel-, contact- en toepasselijke handmatige/native voorwaarden blijven onafhankelijk.

## 5. Configuratie, integraties en belangrijke entiteiten

Installatie-specifieke entiteiten blijven uitsluitend in privéconfiguratie, SolarPilot-opslag en userfiles. Gebruik bij een batterijbronmelding Batterijbron controleren en open onder Batterijen de Marstek-monitor. Bij één monitor zijn de opgeslagen velden direct geladen, bij meerdere kies je eerst welke je bewerkt. Gebruik Extra Marstek-monitor toevoegen alleen voor een extra fysieke batterij. Rond na Verder ook het wijzigingsoverzicht en de laatste expliciete opslag af. Kies de werkelijk getekende AC-batterijvermogenssensor en juiste richting en bevestig na controle de meetdekking. Maak geen dubbel profiel voor dezelfde bron.

Bij de ondersteunde native Marstek-koppeling is Vermogen netaansluiting (ongrid_power) de batterij-AC-bron met discharge_positive. CT em_total_power en DC battery_power zijn andere meetrollen. Een model- of apparaatnaam alleen bewijst geen native veld. Een onbekende offline bron wordt niet uit haar naam goedgekeurd. SoC blijft afzonderlijk optioneel.

De frontend, manifest, backend en actuele uitleg horen bij dezelfde versie. De AC-bevestiging is geen opdrachttoestemming en maakt onbruikbaar veldbewijs niet actueel. Nominale 5,12 kWh blijft fabrikantinformatie; fabrikantgrenzen en de autonome Marstek-regeling blijven bestaan.

## 6. Belangrijke ontwerpbeslissingen + waarom

De oude rechtstreekse Marstek-route opende bij een nieuwe optiesflow een nieuw leeg profiel, terwijl bewerken elders stond. Dat leek alsof opties verdwenen en kon een duplicaat voorbereiden. De beheerroute kiest nu de bestaande identiteit; een extra profiel vraagt een expliciete add-route. De eerste knop heette Opslaan / verder hoewel de finale bevestiging nog niet was doorlopen. De labels en status onderscheiden nu voorbereiden van bewezen opslag zonder de laatste bevestiging te verwijderen.

Androids native datalist kan buiten de gestileerde dialoog over de velden tekenen. Een eigen begrensde lijst en visualViewport-aanpassing maken de schermruimte beheersbaar. De browserproef simuleert mobiele scherm-/toetsenbordhoogtes in echte Chromium; fysieke Android/WebViewbediening is daarmee niet bewezen.

Een onvoltooide actieve batterijbron kan de gedeelde energiebalans onbruikbaar maken. Een algemene net-/batterijfout vertelt niet welke handeling helpt. Daarom wordt de concrete bronoorzaak genoemd en wordt een nieuwe onvoltooide actieve koppeling bij opslaan afgewezen. Bestaande onvoltooide koppelingen houden hun bewuste herstelactie; de software mag hun ontbrekende bevestiging niet verzinnen.

Een betrouwbare batterijmeting mag het basislastleren niet alleen wegens aanwezigheid van een vloot blokkeren. Volledig afzonderlijk gevalideerde AC-metingen maken een onderbouwde balans mogelijk, inclusief laden als negatieve bijdrage. Deelmetingen, afgeleide waarden of onbekende overlap blijven onvoldoende. De correctie is leerbewijs, geen actueel regelbudget of nieuwe toestemming.

De bronintegratie kan eerdere waarden blijven publiceren. Daarom blijven native veldbewijs en oorspronkelijke tijden onafhankelijk van de nieuwe diagnostiek vereist. Marstek krijgt geen writer of SoC-reserveprioriteit. De SG-regels uit beta.112 en de read-only-grens uit beta.113 worden niet versoepeld.

## 7. Automatische processen

De lokale regelcyclus, bronhercontrole, analysecollectie, historie, planner en modelopslag blijven hun eigen begrensde processen volgen. Bronwachten blokkeren alleen de betrokken onbruikbare route. Onzekere opdrachten krijgen geen blind replay.

SolarPilot uploadt geen exports automatisch en voert geen achtergrond-AI of providerupdate uit. GitHub Validate publiceert op main uitsluitend na de vijf vereiste gates. Een bestaande tag of asset wordt nooit verplaatst of overschreven.

## 8. Geheimenbeleid

Tests en browserfixtures gebruiken uitsluitend fictieve bronnen. Diagnosebestanden blijven buiten Git. Geen tokens, huisadressen, installatie-URLs, privé-entiteitslijsten, recorderbestanden of ruwe huishouddatasets in repository of release-ZIPs. Opslag en leermodellen blijven lokaal; publieke loguitvoer bevat geen geheime foutbodies of headers.

## 9. Testprocedure + actuele teststatus

Beta.121 laadt de exact gepinde publieke `aioaquarea-ng==1.7.0`-wheel in een geïsoleerde regressie en controleert de uitvoerbare status-/commandostatuscapability. Fictieve providerobjecten toetsen lege, pending en unconfirmed staat zonder native opdracht. Chromium-regressies toetsen daarnaast dat een afgewezen instellingenformulier pas na de volledige aanvraag weer klikbaar wordt en zijn concept/focus/selectie behoudt. De actuele lokale volledige-suiteuitslag en alle bewijsgrenzen staan in docs/TESTRESULTATEN_BETA121.md.

Beta.119 toetst de gezamenlijke telemetrieomvang met fictieve grote forecasts en plannergegevens, behoud van het complete hub-overzicht, onveranderde native waarden en oorspronkelijke ongeldige brongegevens, isolatie van niet-gerelateerde updates en vernieuwing van passende fasedetails. De gerichte sensorregressies slagen met 31 tests. De volledige suite en alle vijf commitgebonden gates blijven verplicht; actuele resultaten staan in docs/TESTRESULTATEN_BETA120.md.

Beta.118 heeft regressies voor voor- en achterlopende schermklokken, herhaalde actuele publicaties, bronveroudering, toekomstige rapporten, lokale en handmatige eindtijden, trage/ongeldige antwoorden, slaap/kloksprong en contextwissels. De echte Chromium-gate controleert de zichtbare knoppen over 453 fictieve live-updates; de echte-HA-gate controleert de geregistreerde WS-schema/authenticatiegrens. Zie docs/TESTRESULTATEN_BETA120.md voor uitgevoerde resultaten en grenzen.

Beta.117 toetst de Aquarea v2-binaire pompstatus, kleine richting-enum, behoud van de oude sensorvorm en gesloten gedrag bij een dubbele/onvoltooide migratie. De bestaande contracttests blijven LIVE/CACHED, getypeerde waarden, bindingen, conflicten en oorspronkelijke tijden bewaken. Zie docs/TESTRESULTATEN_BETA117.md voor resultaten en bewijsgrenzen.

Nieuwe regressies toetsen nul/één/meerdere bestaande Marstek-monitoren, gerichte profielselectie, dezelfde profielidentiteit, expliciet extra toevoegen en geen duplicaat na bewerken. Opslagtests onderscheiden een tussenformulier van de finale confirmstap en controleren annuleren, veldfouten en teruglezen. Een afzonderlijke echte-HA-optiesflowproef toetst opslag en opnieuw openen met werkelijke ConfigEntries en immutable opties.

Echte Chromium-interacties met fictieve bronnen toetsen de eigen keuzelijst, exacte geselecteerde entity_id, lange waarden, filtering, toetsenbordbediening, validatiefouten, focus en gesimuleerde mobiele toetsenbordhoogte. Een globale battery_source-melding mag geen Controle afronden-knop krijgen; een echte toestelfout houdt haar resetroute. Geen fysieke Android/WebViewproef of huishoudinstallatieclaim.

Nieuwe regressies toetsen een letterlijke AC-bevestiging en bekende native meetsoort/tekenrichting in het formulier, met behoud van opties wanneer opslaan wordt geweigerd. Diagnosetests toetsen concrete reden en veilige veldmetadata in batterijoverzicht, globale melding, SG en export, zonder nieuwe meetgeldigheid of bediening.

Basislasttests toetsen volledige afzonderlijke fleetmetingen, getekend laden/ontladen, gemengde profielen, oorspronkelijke native ontvangsttijd en maximaal 120 seconden actualiteit, bronalignment, templates/estimated/restored, ontbrekende leden, dubbele rollen en centrale-meteroverlap. Marstek-SoC is onafhankelijk; generieke profielen houden hun bestaande voorwaarden en hebben voor deze fleetcorrectie expliciete AC-bevestiging nodig.

De actuele Aquarea-/SDK-defaultbranches, stabiele releases, tagcommits, relevante commits, PR's en issues zijn op 23 december 2026 online gecontroleerd. De v2.1.0-/v1.7.0-commandostatuswijziging is verwerkt. Zie docs/UPSTREAM_BETA121.md en het machineleesbare checkpoint.

Passende regressies, echte Chromium-interacties, canonieke uitleg/optiehulp, handoff, privacy/structuur, commandogrenzen, JS-syntax en volledige testsuite worden gecontroleerd. De uitgevoerde resultaten en het publicatiemechanisme staan in docs/TESTRESULTATEN_BETA121.md. De volledige-suiteuitslag en HA-startup worden bewezen door Actions-runs voor de exacte PR-HEAD en uiteindelijke main-commit; een oudere groene head is geen vervanging.

Alle vijf commitgebonden Validate-gates moeten groen zijn vóór samenvoegen. Main herhaalt de volledige suite en alle overige gates vóór automatische publicatie. Daarna worden de vier gedownloade release-assets tegen de exacte tag en bron-SHA gecontroleerd.

## 10. Bekende problemen / beperkingen

Een niet afgeronde optieswizard is nog niet opgeslagen. De laatste expliciete bevestiging blijft nodig. Een opgeslagen veiligheidsvoorstel kan nog wachten op de bestaande veilige toestand voordat het effectief wordt. Een fout of netwerkonderbreking bewijst geen opslag. Controleer na herstellen hetzelfde bestaande profiel opnieuw; voeg geen vervangend duplicaat toe.

De mobiele regressie gebruikt echte Chromium met gesimuleerde scherm-/toetsenbordhoogtes. Zij bewijst geen fysieke Android- of WebViewcompatibiliteit en geen al geladen nieuwe frontend in de gebruikersapp.

Een softwareupdate bevestigt geen eerder onbevestigde AC-bron en bewijst geen gemaakte lokale bronkoppeling of fysieke kalibratie. Na het herstellen van één bronoorzaak kan een volgende oorzaak zichtbaar worden. Een vinkje alleen bewijst geen juiste native meetsoort, bereikbare provider of actueel ontvangen veld. Niet-ondersteunde broncontracten blijven onbekend.

Een generiek profiel zonder expliciete AC-bevestiging levert geen nieuwe basislast-fleetcorrectie. Ontbrekende of gedeeltelijke bronnen worden niet als nul geleerd. Oudere historie krijgt geen nieuw meetbewijs. Er worden geen PV-factor, meetbinding, SoC-reserve of apparaatinstellingen uit een analyse automatisch gewijzigd.

Geen fysieke batterij-, SG-, warmtepomp- of laadproef uitgevoerd. Nominale 5,12 kWh is geen gegarandeerde bruikbare AC-energie of reserve. Een vijftienminutenwolkenbuffer geldt binnen bestaande geldige meetvoorwaarden en onafhankelijke harde grenzen; ontbrekende noodzakelijke brondata krijgen geen vijftien minuten fictieve toestemming. Exact 900 seconden fysieke AAN is geen belofte. De korte lokale lease blijft 300 seconden.

Private brongegevens, exportidentiteit, meetreeksen en werkelijke huishoudincidenten worden niet als openbare fixture opgenomen. Veilige native veldlabels zijn diagnostiek en geen ruwe provider- of netwerkdata.

## 11. Concrete openstaande ontwikkeling

Controleer na gewone installatie eventuele genoemde batterijbronoorzaken via het bestaande profiel. Bevestig de AC-meetdekking alleen na werkelijke broncontrole en bekijk bij natuurlijk laden/ontladen of bronkwaliteit en richting kloppen. Controleer dat een onbruikbare noodzakelijke bron onbekend blijft en geen bediening krijgt.

Nieuwe volledige geldige fleetmetingen mogen toekomstige basislastwaarnemingen onder de bestaande bronvoorwaarden ondersteunen. Controleer hun meetdekking zonder oude historie, bronkwaliteit of huishoudinstellingen achteraf te verzinnen. Geen geforceerde fysieke warmte-, laad- of ontlaadproef als publicatiestap.

## 12. Installatie/upgrade en rollback

Beta.121 vereist geen nieuwe koppeling of YAML. Zie BETA121_INSTELLEN.md. Rollback naar beta.120 mist herkenning van de v1.7.0-commandostatus; een extern Aquarea-commando kan dan tijdens cloudvertraging tijdelijk als LIVE-bron zichtbaar zijn. Rollback installeert of verwijdert Aquarea niet.

Werk na publicatie via HACS bij naar beta.121, herstart Home Assistant volledig en herlaad app/browser. Behoud entries, configuratie, modellen en privéopslag. Maak vooraf een volledige privéback-up. Voeg geen bron toe, wijzig geen Aquarea-entity-id en installeer upstream niet alleen voor deze correctie. De update wordt niet op afstand op de huishoudinstallatie toegepast.

Rollback naar beta.114 behoudt de opgeslagen monitoropties maar mist de nieuwe beheerroute, mobiele kiezer en duidelijke knoplabels. Gebruik daar Batterij aanpassen voor het bestaande profiel en rond de finale bevestiging af; de directe Marstek-route kan weer een nieuw leeg profiel voorstellen. Maak geen duplicaten en wis geen configuratie/opslag. Beta.113 mist bovendien de bronvalidatie, redenen en basislast-fleetcorrectie uit beta.114. Beta.112 of ouder vraagt de profiel-/buffercompatibiliteit uit BETA113_INSTELLEN.md. Zie docs/BETA115_INSTELLEN.md.

## 13. Belangrijkste bestanden

- battery_fleet.py / battery_runtime.py: read-only Marstek, afzonderlijke SoC/powerkwaliteit en concrete veilige bronstatus.
- learning_hub.py: volledige bevestigde AC-fleetcorrectie voor basislastleren met oorspronkelijke bronnen en overlapcontrole.
- config_flow.py: bestaande Marstek beheren/selecteren of expliciet extra toevoegen, finale opslagbevestiging, AC-bron-/tekenvalidatie zonder actuatorvelden.
- frontend/option-help.js: begrensde entiteitskiezer, mobiele viewport, lokale formulierinvoer en duidelijke tussen-/eindstap.
- runtime.py en engine.py: actuele lastverdeling, geserialiseerde opdrachten en finale bron-/elektrische controles.
- heatpump_budget.py: apart werkelijk restoverschot, compleet gemeten HP-bijdrage en voorwaardelijke EV-bijdrage; mogelijke SG-toename uit de totaalraming.
- priority_board.py / wallbox_priority.py: gewone centrale/tijdelijke keuzes en kandidaat-eigen rechten; vaste SG-zonnevoorrang en SG uitgesloten van tijdelijke Wallboxvoorkeur.
- dishwasher_priority.py: echte startvoorwaarden en ononderbreekbare cyclusbescherming zonder toekomstige piekreserve.
- sg_boost.py / sg_transport.py: afzonderlijke bruikbare-zonherstart, oorspronkelijke deadlines, eigendom, lokale SG-grens en firmwarediagnose.
- sg_wallbox_transfer.py: oorspronkelijk episodeplafond, absolute eindtijd, herstelbewijs en conservatieve herstart.
- analysis_export.py: oorspronkelijke brontelemetrie en begrensde SG-/Wallboxovergangen; geen aftelseconde-eventstroom of nieuw controlrecht.
- const.py / native_program.py / cloud_energy_period.py / display_operation.py / operation_source_evidence.py: gesloten Aquarea-domeinset, exacte identiteitsketen, commandostatusveto en read-only taak-/energiebetekenis.
- sensor.py: compacte Wallbox-recorderattributen met volledige actuele status.
- frontend/solar-pilot-card.js: concrete bronreden, Batterijbron controleren, actuele metingen en bestaande status-/overdrachtdiagnostiek.
- current_guide.py / option_help.py: canonieke actuele uitleg en veldhulp met gegenereerde mirrors.

## 14. Release-checklist

Volledige suite en gerichte regressies; actuele uitleg, optiehulp en handoff; privacy/structuur; SG-opdrachtgrens; online upstreamreview; beide JS-syntaxcontroles; diffreview. Daarna vijf groene exacte PR-CI-gates. Pas vervolgens samenvoegen op main. Main herhaalt de gates en publiceert tag, HACS-ZIP, lokale ZIP en beide beta.121-release-documenten. Vergelijk alle vier gedownloade assets tegen exacte tag/bron-SHA. Geen manual-release-omweg, force-push of verplaatste oude tag.

## 15. AI-handoff

Actuele wijziging beta.121: beschouw een v1.7.0-commandodoel nooit als fysieke meting zolang de geverifieerde gedeelde commandostatus pending of unconfirmed bevat. Controleer capability en concrete gedeelde generatie, niet alleen versie. Aquarea v2.1.0/SDK v1.7.0 zijn brongebonden verwerkt; installeer, vervang of monkeypatch geen provider. Houd bij foutformulieren de nieuw opgebouwde knoppen uitgeschakeld tot `_request` werkelijk afrondt; anders kan een snelle geldige herhaalpoging stil worden genegeerd. Beta.120-domeinbinding, pompstatusmigratie, energieperioden, SG-bronstopherstel en alle actuatorgrenzen blijven ongewijzigd.

Begin bij de concrete gebruikersvraag, actuele bron en dit dossier. Beta.115 herstelt de route naar het bestaande Marstek-profiel, de mobiele entiteitskeuzelijst en de onduidelijke tussen-/eindopslag. Behoud dezelfde profielidentiteit bij bewerken; voeg alleen expliciet een extra monitor toe. Verder is niet opgeslagen. De laatste expliciete bevestiging blijft nodig. Fouten bewaren lokale invoer; een zoekterm is geen sensorbinding. De beta.114-bronvalidatie en basislast-fleetcorrectie blijven behouden. Een actief Marstek-profiel vraagt bewuste AC-bevestiging bij opslaan; bestaande onbevestigde koppelingen worden niet automatisch bevestigd of vervangen. Benoem concrete bronoorzaken en neem alleen veilige bekende native veldlabels in diagnostiek op.

Gebruik voor nieuwe basislast-fleetcorrectie alleen alle actieve afzonderlijke volledige expliciet bevestigde getekende AC-metingen met oorspronkelijke tijden en eenduidige dekking. Behoud bronalignment, maximaal 120 seconden actualiteit en uitsluiting van templates/estimated/restored/dubbele rollen/unknown overlap. Marstek-SoC blijft optioneel; generieke voorwaarden blijven gelden. Geen deelmeting als nul, historiecorrectie of actuele vrije ruimte uit een model.

Marstek blijft uitsluitend monitoring via bestaande HA-entiteiten. Geen native/API/pollingtoevoeging, actuatorrecht, automatische bronbinding of SoC-reserveprioriteit. Panasonic en Wallbox blijven read-only. Behoud alle SG-regels, vijftienminutenbuffers, vaste zonnevoorrang, oorspronkelijke deadlines en korte lokale lease. Wis geen onzekere opdracht of herstelwacht op grond van een analyse.

Werk iedere wijziging bij in canonieke uitleg, optiehulp en overdracht. Publiceer geen privébronidentiteit of huishouddataset. Claims over suite, exacte CI, publicatie en fysieke installatie blijven afzonderlijk bewezen.
