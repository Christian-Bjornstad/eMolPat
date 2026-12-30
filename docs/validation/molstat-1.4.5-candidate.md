# MolStat 0.1.1 / eMolPat 1.4.5 – test før produksjon

Dette er en releasekandidat. Den eksisterende godkjente releasen beholdes til
alle avhengige tester og lokal godkjenning er gjennomført. Ikke opprett
produksjonstag eller publiser GitHub Release fra testgrenen.

## 1. Automatisk kontroll

- Følg **Build eMolPat test candidate** på `feature/molstat-integration`.
- Kandidaten må passere Ruff, portaltestene, alle ni komponenttestsett,
  verifisering av pakken og installasjon/røyktest fra wheelhouse i en ny venv.
  Den utpakkede ZIP-ens ordinære Python-installatør kjøres også på Windows-runner
  med isolert PYTHONUSERBASE og LOCALAPPDATA før opplasting. Dette erstatter
  ikke en test gjennom Ivanti/Python FELLES.
- Den ferdige eMolPat-pakken installeres og kontrolleres med hele låsefilen.
  Den separate MolStat-jobben har egne versjonsbegrensninger for kildekodetesten.
- Last ned ZIP og SHA256 fra artefakten for akkurat den godkjente commit-en.
  Sammenlign `Get-FileHash -Algorithm SHA256 <zip>` med sidecar-filen før
  utpakking. Noter commit og hash i release-sjekklisten.

## 2. Hjemme / utviklings-PC (Windows x64, Python 3.14)

Ikke bruk produksjonsdata. Pakk ut den indre Windows-ZIP-en i en egen
testmappe. Åpne PowerShell der den utpakkede mappen `eMolPat-1.4.5` ligger.
Følgende installerer kandidatens hjul i en ny, separat venv; det kjører
**ikke** den ordinære eMolPat-installatøren.

```powershell
$release = (Resolve-Path ".\eMolPat-1.4.5\suite").Path
$testRoot = Join-Path $env:LOCALAPPDATA ("eMolPat-Candidate-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $testRoot | Out-Null
py -3.14 -m venv "$testRoot\venv"
if ($LASTEXITCODE -ne 0) { throw "Kunne ikke opprette separat testmiljø" }
$python = Join-Path $testRoot "venv\Scripts\python.exe"
& $python -m pip install --no-index --find-links "$release\wheelhouse" --require-hashes -r "$release\requirements.lock"
if ($LASTEXITCODE -ne 0) { throw "Avhengighetsinstallasjon feilet" }
$packages = Get-ChildItem -LiteralPath "$release\packages" -Filter "*.whl"
& $python -m pip install --no-index --no-deps @($packages.FullName)
if ($LASTEXITCODE -ne 0) { throw "Pakkeinstallasjon feilet" }
& $python -m pip check
if ($LASTEXITCODE -ne 0) { throw "Avhengighetskontroll feilet" }
& $python -m molstat --help
& $python -c "import importlib.metadata as m; assert m.version('molstat') == '0.1.1'; assert m.version('emolpat') == '0.4.5'"
if ($LASTEXITCODE -ne 0) { throw "Feil kandidatversjon" }
```

For en visuell oppstartstest av MolStat, kjør i samme PowerShell-vindu.
Miljøvariabelen endres bare i dette vinduet og dets barneprosesser.
Den separate LOCALAPPDATA er viktig: MolStat rydder gamle
egengenererte automatiseringsstartere ved GUI-oppstart.

```powershell
$oldLocal = $env:LOCALAPPDATA
try {
    $env:LOCALAPPDATA = Join-Path $testRoot "Local"
    New-Item -ItemType Directory -Path "$env:LOCALAPPDATA\MolStat" -Force | Out-Null
    & $python -m molstat gui --settings "$env:LOCALAPPDATA\MolStat\settings.json"
} finally {
    $env:LOCALAPPDATA = $oldLocal
}
```

Kontroller at GUI åpner, viser manglende oppsett på en forståelig måte,
og kan lukkes uten feil. Ikke importer produksjonsinnstillinger, velg
produksjonsmapper eller start LVMS-kjøringer på hjemme-PC-en.

## 3. Sykehuspartner-PC – avventer tilgang og godkjenning

Bruk godkjent separat testmiljø (egen testbruker/test-PC eller separat
Python-miljø hvis tillatt). Dersom Python FELLES ikke støtter venv i
godkjent oppsett, avklar testmiljø med Sykehuspartner; ikke bruk
produksjonsinstallasjonen som erstatning for et testmiljø.

**Ikke** kjør `Installer eMolPat.cmd` på produksjonsbrukeren bare fordi
ZIP-en er pakket ut i en annen mappe. Den ordinære installatøren bruker
`pip --user`, felles brukersite og ordinær installasjonsstatus.

- [ ] Bekreft Python FELLES 3.14 x64 og godkjent offline installasjon.
- [ ] Kontroller at produksjonsbrukers pakker, installasjonsstatus,
  settings.json, database, automatiseringsstartere og Edge-profil er urørt.
- [ ] Test MolStat med egen LOCALAPPDATA, separat settings.json,
  sensitiv testmappe, lokal testpubliseringsmappe, testdatabase og egen
  LVMS-konfigurasjon/profil. Ikke bruk en synkronisert produksjonsmappe.
- [ ] Fullfør historisk FLOW-innhenting i MolStat-Dev. Kontroller full
  dekning fra 2024-01-01 til gårsdagen, ingen uavklarte feil og gyldig CSV.
- [ ] Behold masteroriginalen. Kopier den bare innenfor godkjent sensitivt
  område til testens `data/processed/flow/sample_counts/master.csv`.
- [ ] Etter godkjenning, test kontrollert LVMS-autentisering og innhenting
  i separat profil. Bekreft datodekning, prøveantall, NO_ROWS og retry.
- [ ] Bekreft at `FLOW_SampleCounts.csv` bare publiseres når alle datoer
  er ferdige, at gamle rapporter fortsetter, og at en ny kjøring ikke
  henter allerede ferdige datoer.
- [ ] Bekreft synkronisering/Power BI mot godkjent **test**destinasjon,
  ikke den levende statistikkrapporten.
- [ ] Kjør ordinær release-sjekkliste og noter avvik. Ikke send
  sykehusdata, rå rapporter, konfigurasjon eller logger til GitHub/ChatGPT.

## 4. Produksjon (egen beslutning etter test)

Behold tidligere godkjent ZIP med checksum, eksisterende oppsett og
original master som rollback-grunnlag. Avklar tidspunkt og stans gammel
MolStat før oppdatering. Først etter eksplisitt godkjenning merges
releasegrunnlaget, det tas ny releasebeslutning og installasjon utføres.
Se også MolStats `docs/FLOW-PROVEANTALL.md` og den ordinære
`docs/validation/release-checklist.md`.

## Separat MolStat-testartefakt

Jobben `molstat-only` tester nøyaktig samme MolStat-commit uavhengig av
andre apper. Den publiserer bare et tydelig merket **TEST-ONLY**-artefakt
med MolStat-hjulet, fem avhengighetshjul, hash-låsefil og kildeidentitet.
Den er ikke en eMolPat-release, og endrer ikke releaseporten for hele suiten.
Bruk et nytt Python 3.14-testmiljø og installer fra `wheelhouse` med
`--no-index --require-hashes -r requirements.lock`. Følg isoleringen og
oppstartskontrollen i punkt 2. Ikke bruk den i ordinær produksjonsdrift.

## Avgrenset Archer-testunntak (2026-12-22)

Etter godkjenning fra Christian, formidlet av Thomas, utelates kun
`tests/test_compact_workboard.py::test_compact_controls_and_table_fit_short_workstation[size0]`
for Archer-commit `792c16de9e5eead9e438a7bc2d9710767d9083e4`.
Windows CI feiler med `assert 921 < 920` ved vindusstørrelse 920 × 600.
De to større vindusstørrelsene og alle øvrige tester beholdes.
Unntaket gjelder begge releasebygg via komponentens testkommando;
Archer-kildekoden endres ikke. Revurder unntaket ved neste Archer-oppdatering.
