# Isolert eMolPat TEST-miljø

Testet manuelt med eMolPat 1.4.5 og Python FELLES 3.14.6: separat underprosess, installasjon, import av portal og MolStat, portaloppstart og kontroll av ordinær installasjon. Starterne nedenfor er nye og må valideres på mål-PC.

## Oppsett

Pakk ut en verifisert release i en egen mappe med navn som slutter på `-TEST`. Kopier de tre filene fra `packaging/test/` til release-mappen ved siden av `suite/`. Ikke erstatt ordinære startere. Kjør Installer eMolPat TEST.cmd, lim inn kommandoen i Python FELLES og bekreft med TEST. Bruk Start eMolPat TEST.cmd på samme måte.

Underprosessen bruker `%LOCALAPPDATA%/eMolPat-TEST/python-userbase` som PYTHONUSERBASE og `%LOCALAPPDATA%/eMolPat-TEST/app-state` som LOCALAPPDATA. Starteren oppretter en tom undermappe `.path-probe` i app-state og bruker `probe.resolve().parent` som faktisk rotmappe. På mål-PC ble det bekreftet at `state.resolve()` alene ikke finner den omdirigerte plasseringen, mens undermappen gjør det. Dette håndterer omdirigering til LocalCache i Windows Store Python (Python FELLES), som ellers kan føre til at MolStat avviser Edge-profilen. PYTHONUSERBASE beholdes uendret for å bruke eksisterende testinstallasjon. Miljøvariablene endres ikke globalt. Alle testreleaser deler dette testmiljøet; installer ønsket versjon før oppstart.

## Kontroll

Kontroller returkode, portalversjon og at importstiene for emolpat og molstat ligger under test-userbase. Kontroller ordinær portal og pakkeversjoner separat. Ikke start analyseprogrammer mot produksjonsdata: separate Python-pakker og LOCALAPPDATA garanterer ikke isolering av nettverksstier, andre innstillinger eller eksterne tjenester. Bruk godkjente testdata og egne publiseringsområder. Ikke aktiver automatikk før den er avklart.

## Opprydding

Lukk testprosesser. Kontroller og ta vare på nødvendige testdata før den lokale eMolPat-TEST-mappen eventuelt fjernes. Ikke fjern ordinære brukerpakker, innstillinger eller delte data. Ingen administratorrettigheter eller global miljøendring er nødvendig for denne metoden. Rollback på fysisk mål-PC er ikke validert.
