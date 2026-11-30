#!/usr/bin/env python3
"""
Lager de utgavebestemte delene av landpakkesiden ut fra katalog.json (30. nov 2026, «Webside og lisenser»).

Bruk:  python3 tools/landpakker_til_side.py <mappe>      (mappa med katalog.json, index.html og README.md)

Kjøres av jobben «Sett sammen nettsiden» i .github/workflows/nettside.yml på kopien i _site,
så siden alltid stemmer med katalogen som ligger ute – også når oppdater-alt.command har lagt
ut en ny katalog. Bare tekst mellom <!-- KATALOG:navn --> og <!-- /KATALOG:navn --> byttes;
alt annet på siden skrives for hånd som før.
"""
import json, re, sys
from datetime import datetime
from html import escape
from pathlib import Path

LAND = [("NO", "Norge"), ("SE", "Sverige"), ("FI", "Finland"), ("DK", "Danmark"), ("IS", "Island")]
TYPER = [("rutedata", "tar"), ("kart", "pmtiles"), ("adresser", "sqlite")]
MND = ["januar", "februar", "mars", "april", "mai", "juni", "juli", "august",
       "september", "oktober", "november", "desember"]


def mb(b): return f"{round(b / 2**20):,}".replace(",", " ")
def tall(b): return f"{b:,}".replace(",", " ")


def dato(iso):
    d = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return f"{d.day}. {MND[d.month - 1]} {d.year}"


def github_tag(speil):
    """Lenke til GitHub-utgaven hvis et av speilene er GitHub Releases, ellers None."""
    for s in speil:
        m = re.match(r"https://github\.com/([^/]+/[^/]+)/releases/download/([^/]+)/?$", s)
        if m:
            return f"https://github.com/{m.group(1)}/releases/tag/{m.group(2)}", m.group(2)
    return None, None


def bytt(tekst, navn, nytt):
    monster = re.compile(r"(<!-- KATALOG:%s -->)(.*?)(<!-- /KATALOG:%s -->)" % (navn, navn), re.S)
    if not monster.search(tekst):
        sys.exit(f"FEIL: fant ikke markøren KATALOG:{navn}")
    return monster.sub(lambda m: m.group(1) + nytt + m.group(3), tekst, count=1)


def main(mappe):
    mappe = Path(mappe)
    k = json.loads((mappe / "katalog.json").read_text(encoding="utf-8"))
    utgave, osm = k["utgave"], k["osm_data_per"]
    lp = k["landpakker"]
    land = [(kode, navn) for kode, navn in LAND if kode in lp] + \
           [(kode, lp[kode].get("navn", kode)) for kode in lp if kode not in dict(LAND)]
    tag_url, tag = github_tag(k.get("speil", []))

    # index.html
    p = mappe / "index.html"
    s = p.read_text(encoding="utf-8")
    s = bytt(s, "utgave", f"Utgave {escape(utgave)}, OpenStreetMap-data per {dato(osm)}.")
    if tag_url:
        hvor = f'Filene ligger som utgaven <a href="{tag_url}">{escape(tag)} på GitHub</a>.'
    else:
        hvor = f'Filene ligger på <a href="{escape(k["speil"][0])}">{escape(k["speil"][0])}</a>.'
    s = bytt(s, "hvor", hvor)
    rader = []
    for kode, navn in land:
        celler = "".join(
            f"<td>{escape(lp[kode][t]['fil'].split('/')[-1])}, {mb(lp[kode][t]['bytes'])} MB</td>"
            if t in lp[kode] else "<td>–</td>" for t, _ in TYPER)
        rader.append(f"            <tr><td>{escape(navn)}</td>{celler}</tr>")
    s = bytt(s, "tabell", "\n" + "\n".join(rader) + "\n            ")
    p.write_text(s, encoding="utf-8")

    # README.md
    p = mappe / "README.md"
    s = p.read_text(encoding="utf-8")
    hode = f"\nUtgave **{utgave}**. OpenStreetMap-data per {osm}.\n"
    hode += (f"Filene ligger som GitHub-utgaven `{tag}`:\n{tag_url}\n" if tag_url
             else f"Filene ligger på {k['speil'][0]}\n")
    s = bytt(s, "utgave", hode)
    rader = []
    for kode, _ in land:
        celler = " | ".join(
            f"{lp[kode][t]['fil'].split('/')[-1]} | {tall(lp[kode][t]['bytes'])}" if t in lp[kode] else "– | –"
            for t, _ in TYPER)
        rader.append(f"| {kode} | {celler} |")
    topp = "| Land | Rutedata | Bytes | Kart | Bytes | Adressesøk | Bytes |\n|---|---|---|---|---|---|---|\n"
    s = bytt(s, "tabell", "\n" + topp + "\n".join(rader) + "\n")
    p.write_text(s, encoding="utf-8")
    print(f"Landpakkesiden: utgave {utgave}, {len(land)} land, OSM {osm}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "rutelogger/data")
