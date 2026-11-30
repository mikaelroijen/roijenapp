# RuteLogger – landpakker (rutedata og kart uten nett)

<!-- KATALOG:utgave -->
Utgave **2026-11-30**. OpenStreetMap-data per 2026-11-29T21:21:19Z.
Filene ligger som GitHub-utgaven `data-2026-11-30`:
https://github.com/mikaelroijen/roijenapp/releases/tag/data-2026-11-30
<!-- /KATALOG:utgave -->

## Lisens
Inneholder informasjon fra OpenStreetMap (© OpenStreetMap-bidragsytere), som er gjort tilgjengelig
her under Open Database License (ODbL) 1.0: https://opendatacommons.org/licenses/odbl/1-0/
(full tekst i `LICENSE.txt`). Opphavsrett og lisens for OpenStreetMap: https://www.openstreetmap.org/copyright

Kartfilene er utsnitt av Protomaps' kartfliser (OpenStreetMap og Natural Earth).
Øvrige lisenser for kartet uten nett: https://roijenapp.no/rutelogger/kreditering/#kart-uten-nett

## Filer per land
<!-- KATALOG:tabell -->
| Land | Rutedata | Bytes | Kart | Bytes | Adressesøk | Bytes |
|---|---|---|---|---|---|---|
| NO | rutedata-NO.tar | 519 198 720 | kart-NO.pmtiles | 1 671 229 160 | adresser-NO.sqlite | 83 161 088 |
| SE | rutedata-SE.tar | 727 121 920 | kart-SE.pmtiles | 1 542 072 211 | adresser-SE.sqlite | 36 630 528 |
| FI | rutedata-FI.tar | 575 764 480 | kart-FI.pmtiles | 1 020 409 449 | adresser-FI.sqlite | 65 544 192 |
| DK | rutedata-DK.tar | 392 622 080 | kart-DK.pmtiles | 294 752 407 | adresser-DK.sqlite | 63 926 272 |
| IS | rutedata-IS.tar | 30 801 920 | kart-IS.pmtiles | 152 540 270 | adresser-IS.sqlite | 4 902 912 |
<!-- /KATALOG:tabell -->

SHA-256 for hver fil står i katalogen appen leser (`katalog.json`).

Adressefilene inneholder også offentlige adresser: Kartverket «Matrikkelen – Adresse» (Norge, CC BY 4.0),
Suomen ympäristökeskus «Ryhti» rakennusten osoitteet (Finland, CC BY 4.0, «Lähde: Syke Ryhti») og
Húsnæðis- og mannvirkjastofnun «Staðfangaskrá» (Island). Se https://roijenapp.no/rutelogger/kreditering/#adressesok

## Metode
- **Rutedata:** Geofabrik-filene `<land>-latest.osm.pbf` for de fem landene → Valhalla 3.9.1
  (motorsykkel) → `rutedata.tar` for Norden. Norge er lagt inn som land i
  Valhallas admin-data (høyrekjøring og avkjøringsnummer). Per land: `valhalla_build_extract` med
  Geofabriks landgrense (GeoJSON).
- **Kart:** `pmtiles extract` fra Protomaps' daglige bygg (build.protomaps.com), maks zoom 14,
  først for Norden og så per land med de samme landgrensene. Flisene er ikke endret.
- **Adressesøk:** `adresser.py` – offisielle adresser først (NO, FI, IS), så adresser som bare finnes i
  OpenStreetMap, og stedsnavn fra OpenStreetMap. SQLite med FTS5-søkeindeks; kilden står i tabellen `info`.
- Datasettet er laget automatisk og kan være feil eller gamle.
