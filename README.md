# Siegfried & Nibelungen — Die große Sammlung

**Alles, was rund um Siegfried und die Nibelungensage je geschaffen wurde — 691 dokumentierte Werke, Quellen, Orte und Zeugnisse in 15 Kapiteln.**

Zweisprachiger Katalog (deutsche Beschreibung + englische Summary je Eintrag), illustriert mit 16 gesammelten Bilddokumenten.

## Dateien / Files

| Datei | Beschreibung |
|---|---|
| `Nibelungen-Sammlung.docx` | Illustrierter zweisprachiger Katalog (DE-Beschreibung + EN-Summary je Eintrag), mit 19 Bildtafeln |
| `Nibelungen-Masterliste.xlsx` | Sortier-/filterbare Datenbank aller 691 Einträge (Blätter: Gesamtliste, Statistik, Bildindex) |
| `bilder/` | 19 gesammelte Bilddokumente aus gemeinfreien Quellen (Wikimedia Commons) |
| `data/` + `build.py` | Reproduzierbare Quelldaten und Skript, das beide Dokumente neu erzeugen (`python3 build.py`) |

## Kapitel / Chapters

| Kapitel | Einträge |
|---|---|
| Quellen: Texte & Handschriften | 75 |
| Heldenbuch, Lied & Volksbuch | 10 |
| Editionen & Übersetzungen | 75 |
| Literatur & Dramatik | 21 |
| Musik & Oper | 53 |
| Aufnahmen & Interpretationen | 215 |
| Hörbücher & Vertonungen | 7 |
| Bühne & Festspiele | 12 |
| Film & Fernsehen | 17 |
| Bildende Kunst & Illustration | 132 |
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
- **v1.6 (illustrators complete)** — 626 Einträge: Illustratoren-Linie vervollständigt (Kap. 10 = 67): Julius Hübner (21 Holzschnitte Wigand 1840/41), Eduard Bendemann (10), Hermann Stilke (4), Elektrine Stuntz (erste illustrierte Ausgabe 1812), Friedrich Unger, L. W. Gubitz (1842), Frank Kirchbach (Drachenburg-Fresken 1882–84), Wigand-Holzschneider (Bürkner, Unzelmann u. a.), Erika Rupert, Albrecht Glenz, Adolf Kloska, Nogin/Muhr (Linz); Nettlich-Skulpturenmeile 2002–05 zugeordnet; von der Hagens Erstübersetzung 1807 (ED)
- **v1.7 (Czeschka detail)** — 627 Einträge: Czeschka-Werkverzeichnis vollständig dokumentiert (Kap. 10): Erstausgabe Gerlach & Wiedling 1908/09 (Jugendbücherei Bd. 22, 16 Farbillustrationen, Eckmann-Schrift), 8 Doppeltafeln mit MoMA-Objektnummern 22.1981.1–8, Druck Reisser, Zuckerkandl-Rezeption 1909, Berman-Originale; Urheberrechtslage dokumentiert
- **v1.8 (Rackham complete)** — 691 Einträge: vollständiges Tafelverzeichnis beider Rackham-Bände (Kap. 10 = 132): ‚The Rhinegold & The Valkyrie‘ (1910, 34 Farbtafeln) und ‚Siegfried & the Twilight of the Gods‘ (1911, 30 Farbtafeln) einzeln katalogisiert mit Titel & Seitenangabe; Editionsdaten (Heinemann/Doubleday, signierte Luxusausgabe à 1.150 Exx., Riall); 3 gemeinfreie Rackham-Tafeln gesammelt (bilder/)
- **v1.9 (access links)** — 691 Einträge: neue Spalte „Links" (xlsx) + „Links:"-Zeile (docx) für alle urheberrechtlich geschützten Kunst-Einträge (15): Czeschka (archive.org-Vollscan der Ausgabe 1920, MoMA, Berman), Legrand (Heritage-Press-Dokumentation), Rubenstein (Commons, Harvard), Nettlich (Commons-Kategorie, vanderkrogt), Rupert/Glenz/Kloska/Nogin (Nibelungenrezeption-Denkmalübersicht), Petersen (stamps.fo, Commons), Körner (Commons-Datei)
- **v2.0 (depth pass complete)** — 691 Einträge: Detail-Ebene auf alle Kapitel ausgeweitet (410 Einträge mit „Details:"-Zeile/Spalte: Verlage, Signaturen, UA-Daten, Orte, Provenienz); 15 Einträge mit Zugangslinks (urheberrechtlich geschützte Werke); Aufnahme-Zeilen tragen Label/Katalognummern/Besetzung im Text
