# Siegfried & Nibelungen — Die große Sammlung

**Alles, was rund um Siegfried und die Nibelungensage je geschaffen wurde — 613 dokumentierte Werke, Quellen, Orte und Zeugnisse in 15 Kapiteln.**

Zweisprachiger Katalog (deutsche Beschreibung + englische Summary je Eintrag), illustriert mit 16 gesammelten Bilddokumenten.

## Dateien / Files

| Datei | Beschreibung |
|---|---|
| `Nibelungen-Sammlung.docx` | Illustrierter zweisprachiger Katalog (DE-Beschreibung + EN-Summary je Eintrag), mit 16 Bildtafeln |
| `Nibelungen-Masterliste.xlsx` | Sortier-/filterbare Datenbank aller 613 Einträge (Blätter: Gesamtliste, Statistik, Bildindex) |
| `bilder/` | 16 gesammelte Bilddokumente aus gemeinfreien Quellen (Wikimedia Commons) |
| `data/` + `build.py` | Reproduzierbare Quelldaten und Skript, das beide Dokumente neu erzeugen (`python3 build.py`) |

## Kapitel / Chapters

| Kapitel | Einträge |
|---|---|
| Quellen: Texte & Handschriften | 75 |
| Heldenbuch, Lied & Volksbuch | 10 |
| Editionen & Übersetzungen | 74 |
| Literatur & Dramatik | 21 |
| Musik & Oper | 53 |
| Aufnahmen & Interpretationen | 215 |
| Hörbücher & Vertonungen | 7 |
| Bühne & Festspiele | 12 |
| Film & Fernsehen | 17 |
| Bildende Kunst & Illustration | 55 |
| Comics, Manga & Graphic Novels | 8 |
| Spiele | 7 |
| Wissenschaft & Forschung | 34 |
| Orte, Museen & Denkmäler | 18 |
| Erbe, Politik & Populärkultur | 7 |

## Update-Log
- **v1** — 288 Einträge, 14 Kapitel
- **v1.1** — 297 Einträge: Kapitel „Comics, Manga & Graphic Novels" ergänzt (8 Einträge), LIT-Eintrag „Wagner's Ring in 1848" ergänzt
- **v1.2 (exhaustive)** — 401 Einträge: Handschriftenkatalog aller 37 Textzeugen (Kap. 1), 33 Gesamtzyklen + Video-Ringe (Kap. 6), Übersetzungsregister (Kap. 3), Forschungsapparate (Kap. 13), Museum-Bestände (Kap. 10)
- **v1.3 (every last one)** — 593 Einträge: **vollständige Einzel-Diskographien** aller vier Ring-Opern (164 Aufnahmezeilen mit Dirigent, Haus, vollständiger Besetzung und Label, 1937–2022, nach den Wikipedia-Diskographien/Operadis; Kap. 6) + **Künstlerregister** (28 Einträge: Makart, Cornelius, Rethel, Gangloff, Sattler, Egusquiza, Rubenstein, Wagner/Passau, Dachauer, Anker Eli Petersen, Pyle, Lauffer, Zorn, Peters, Rolle, Nettlich, Gaul, Körner, Hendrich, Feuerbach/Gudrun, Marmorpalais-Fresken u. a.; Kap. 10)

## Neu erzeugen / Rebuild

```
pip install python-docx openpyxl
python3 build.py
```
- **v1.4 (audit)** — 610 Einträge: Volltext-Audit aller Listen füllte 17 nachgewiesene Lücken — Edda-Lieder (Grípisspó, Sigurðarkviða en skamma), Völsunga saga (Quelle), Nornagests þáttr, Gesta Danorum, Waltharius, Alpharts Tod, Ortnit, Wolfdietrich, Laurin, Virginal, Volksballade ‚Siegfrieds Brautfahrt‘, ‚Buch der Helden‘ 1491, Giraudoux ‚Siegfried‘ 1928, Zöllner (Kantaten: König Sigurds Brautfahrt, Der junge Siegfried, Die Hunnenschlacht)
- **v1.5 (depth pass I)** — 613 Einträge: Detail-Ebene (docx „Details:"-Zeile + xlsx-Spalte „Details") mit Verlagen, Signaturen, UA-Daten und Provenienz für 144 Kern-Einträge (Kap. 1–5); Nachträge Zeune 1815, Döring 1840, Grosse 1997, Bierwisch/Johnson 1961, Behmel 2001, Legerlotz, Terra-X-Dokumentation, Philatelie-Register (Michel 488–493); 5 Dubletten des Gapfills entfernt (Audit-Fehlalarm)
