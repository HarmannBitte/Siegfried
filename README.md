# Siegfried & Nibelungen — Die große Sammlung

**Alles, was rund um Siegfried und die Nibelungensage je geschaffen wurde — 401 dokumentierte Werke, Quellen, Orte und Zeugnisse in 15 Kapiteln.**

Zweisprachiger Katalog (deutsche Beschreibung + englische Summary je Eintrag), illustriert mit 16 gesammelten Bilddokumenten.

## Dateien / Files

| Datei | Beschreibung |
|---|---|
| `Nibelungen-Sammlung.docx` | Illustrierter zweisprachiger Katalog (DE-Beschreibung + EN-Summary je Eintrag), mit 16 Bildtafeln |
| `Nibelungen-Masterliste.xlsx` | Sortier-/filterbare Datenbank aller 401 Einträge (Blätter: Gesamtliste, Statistik, Bildindex) |
| `bilder/` | 16 gesammelte Bilddokumente aus gemeinfreien Quellen (Wikimedia Commons) |
| `data/` + `build.py` | Reproduzierbare Quelldaten und Skript, das beide Dokumente neu erzeugen (`python3 build.py`) |

## Kapitel / Chapters

| Kapitel | Einträge |
|---|---|
| Quellen: Texte & Handschriften | 68 |
| Heldenbuch, Lied & Volksbuch | 9 |
| Editionen & Übersetzungen | 68 |
| Literatur & Dramatik | 20 |
| Musik & Oper | 50 |
| Aufnahmen & Interpretationen | 51 |
| Hörbücher & Vertonungen | 7 |
| Bühne & Festspiele | 12 |
| Film & Fernsehen | 16 |
| Bildende Kunst & Illustration | 27 |
| Comics, Manga & Graphic Novels | 8 |
| Spiele | 7 |
| Wissenschaft & Forschung | 34 |
| Orte, Museen & Denkmäler | 18 |
| Erbe, Politik & Populärkultur | 6 |

## Update-Log
- **v1** — 288 Einträge, 14 Kapitel
- **v1.1** — 297 Einträge: Kapitel „Comics, Manga & Graphic Novels" ergänzt (8 Einträge), LIT-Eintrag „Wagner's Ring in 1848" ergänzt
- **v1.2 (exhaustive)** — 401 Einträge: alle „repräsentativen" Bereiche vollständig ausgefüllt — vollständiger Handschriftenkatalog aller 37 Textzeugen mit Siglen und Signaturen (Kap. 1), vollständige Diskographie der 33 Gesamtzyklen + 10 Video-Ringe + ausgewählte Einzelaufnahmen (Kap. 6), Übersetzungsregister DE/IT/RU/ES/FR + Weltregister (Kap. 3), Forschungsapparate (Kap. 13), Museum-Bestände (Kap. 10)

## Neu erzeugen / Rebuild

```
pip install python-docx openpyxl
python3 build.py
```
