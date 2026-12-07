# -*- coding: utf-8 -*-
"""Erzeugt Nibelungen-Sammlung.docx (illustrierter Katalog) und Nibelungen-Masterliste.xlsx (sortierbare Gesamtliste)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "data"))
from datetime import date
import data1, data2, data3
try:
    import data5
except ImportError:
    data5 = None
try:
    import data6
except ImportError:
    data6 = None
try:
    import data7
except ImportError:
    data7 = None
try:
    import data8
except ImportError:
    data8 = None

def detail_for(titel):
    if not data8:
        return ""
    best = max((k for k in data8.DETAIL if k in titel), key=len, default=None)
    return data8.DETAIL.get(best, "") if best else ""

try:
    import data12
except ImportError:
    data12 = None

def links_for(titel):
    if not data12:
        return ""
    best = max((k for k in data12.LINKS if k in titel), key=len, default=None)
    return " · ".join(data12.LINKS.get(best, [])) if best else ""

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter

BASE = os.path.dirname(os.path.abspath(__file__))
BILD = os.path.join(BASE, "bilder")

KAPITEL = [
    ("Kapitel 1 · Die Quellen: Mittelalterliche Texte & Handschriften", data1.QU),
    ("Kapitel 2 · Zwischen Mittelalter und Moderne: Heldenbuch, Lied & Volksbuch", data1.FR),
    ("Kapitel 3 · Wiederentdeckung, Editionen & Übersetzungen", data1.ED),
    ("Kapitel 4 · Literatur & Dramatik", data2.LIT),
    ("Kapitel 5 · Musik & Oper", data2.MUSIK),
    ("Kapitel 6 · Aufnahmen & Interpretationen", data2.AUFNAHME),
    ("Kapitel 7 · Hörkultur: Hörbücher & Vertonungen", data2.HOER),
    ("Kapitel 8 · Bühne & Festspiele", data3.BUEHNE),
    ("Kapitel 9 · Film & Fernsehen", data3.FILM),
    ("Kapitel 10 · Bildende Kunst & Illustration", data3.KUNST),
    ("Kapitel 11 · Comics, Manga & Graphic Novels", data3.COMICS),
    ("Kapitel 12 · Spiele", data3.SPIELE),
    ("Kapitel 13 · Wissenschaft & Forschung", data3.WISS),
    ("Kapitel 14 · Orte, Museen & Denkmäler", data3.ORTE),
    ("Kapitel 15 · Erbe, Politik & Populärkultur", data3.POP),
]

# Exhaustive Expansion: Katalogzeilen in die passenden Kapitel einhängen
if data5:
    data1.QU.extend(data5.MANUSKRIPTE)      # Handschriften-Katalog
    data1.ED.extend(data5.TRANS)            # Übersetzungs- & Editionsregister
    data2.LIT.extend(data5.LIT_X)           # Fouqué u. a.
    data2.AUFNAHME.extend(data5.DISKO)      # vollständige Diskographie
    data3.KUNST.extend(data5.KUNST_X)       # Museum-Bestände
    data3.WISS.extend(data5.FORSCH)         # erweiterte Forschung

# Exhaustive Expansion II: vollständige Einzel-Diskographien + Künstlerregister
if data6:
    data2.AUFNAHME.extend(data6.DISK_ALL)   # alle Einzelaufnahmen (4 Opern)
    data3.KUNST.extend(data6.KUENSTLER)     # alle weiteren Künstler

# Expansion III: Audit-Gapfill
if data7:
    data1.QU.extend(data7.QU_X)
    data1.FR.extend(data7.FR_X)
    data2.LIT.extend(data7.LIT_X2)
    data2.MUSIK.extend(data7.MUSIK_X2)

# Expansion IV: Tiefenanreicherung + Nachträge
if data8:
    data1.ED.extend(data8.ED_X2)
    data3.FILM.extend(data8.FILM_X2)
    data3.POP.extend(data8.POP_X2)

# Expansion V: Illustratoren-Vollständigung
try:
    import data9
except ImportError:
    data9 = None
if data9:
    data3.KUNST.extend(data9.KUENSTLER_X)
    data1.ED.extend(data9.ED_X3)
    data8.DETAIL.update(data9.DETAIL9)

# Expansion VI: Czeschka-Werkdetailierung
try:
    import data10
except ImportError:
    data10 = None
if data10:
    data3.KUNST.extend(data10.KUENSTLER_XX)
    data8.DETAIL.update(data10.DETAIL10)

# Expansion VII: Rackham-Tafelverzeichnis
try:
    import data11
except ImportError:
    data11 = None
if data11:
    data3.KUNST.extend(data11.KUENSTLER_XXX)
    data8.DETAIL.update(data11.DETAIL11)

# Expansion VIII: Detail-Ebene für die restlichen Kapitel
try:
    import data13
except ImportError:
    data13 = None
if data13:
    data8.DETAIL.update(data13.DETAIL13)

BILDUNTITEL = {
    "01_nibelungenlied_codex_c.jpg": "Nibelungenlied, Handschrift C (Cod. Donaueschingen 63), Fol. 1r – Badische Landesbibliothek Karlsruhe (UNESCO-Weltdokumentenerbe)",
    "02_codex_a_muenchen.jpg": "Nibelungenlied, Leithandschrift A (BSB Cgm 34), Bl. 1r – Bayerische Staatsbibliothek München (UNESCO-Weltdokumentenerbe)",
    "04_schnorr_nibelungen.jpg": "Julius Schnorr von Carolsfeld: Studie zur Kriemhild – Ikonographie des 19. Jahrhunderts",
    "05_kaulbach_hunenschlacht.jpg": "Wilhelm von Kaulbach: Die Hunnenschlacht (1850) – Vorbild von Liszts Symphonischer Dichtung",
    "06_rackham_siegfried.jpg": "Arthur Rackham: Siegfried and Mime (1911) – aus ‚Siegfried & the Twilight of the Gods‘",
    "08_nibelungenbruecke_worms.jpg": "Worms: Brückenturm der Nibelungenbrücke (Nibelungentor) am Rhein",
    "09_drachenfels.jpg": "Der Drachenfels im Siebengebirge – sagenhafter Ort von Siegfrieds Drachenkampf",
    "10_hagendenkmal_worms.jpg": "Worms: Hagendenkmal (1905) – Hagen versenkt den Nibelungenhort im Rhein",
    "11_lang_nibelungen.jpg": "Fritz Lang: Die Nibelungen (1924) – Siegfrieds Tod (Standbild)",
    "12_ferdinand_leeke.jpg": "Ferdinand Leeke: Historiengemälde – der Maler des berühmten Wagner-Zyklus",
    "14_volsunga_saga.jpg": "Titelseite der Volsunga-Saga-Übersetzung von Morris & Magnússon (1870)",
    "15_nibelungenhalle_koenigswinter.jpg": "Nibelungenhalle Königswinter (1913) am Fuß des Drachenfels",
    "16_bayreuth_festspielhaus_1876.jpg": "Das Bayreuther Festspielhaus im Eröffnungsjahr 1876",
    "17_hebbel_nibelungen.jpg": "Hebbel, Die Nibelungen – historische Bühnenillustration (Siegfried und Kriemhilde)",
    "18_codex_regius.jpg": "Codex Regius der Älteren Edda – Heimstätte der Sigurdlieder",
    "20_worms_nibelungenmuseum.jpg": "Das Nibelungenmuseum Worms an der Stauferstadtmauer",
    "rackham_siegfried_p120.jpg": "Arthur Rackham: 'Siegfried hands the drinking-horn back to Gutrune' (Siegfried & the Twilight of the Gods, 1911)",
    "rackham_rhinegold_p044.jpg": "Arthur Rackham: Tafel zu The Rhinegold & The Valkyrie (1910)",
    "rackham_hagen_ortlieb.jpg": "Arthur Rackham: 'Hagen slays Ortlieb' (Götterdämmerung-Szene)",
}

# ---------------------------------------------------------------- XLSX
def build_xlsx(pfad):
    wb = Workbook()
    ws = wb.active
    ws.title = "Gesamtliste"
    headers = ["Nr.", "Kapitel", "Titel", "Jahr / Zeit", "Urheber", "Medium / Gattung",
               "Sprache", "Beschreibung (DE)", "Summary (EN)", "Details", "Links"]
    ws.append(headers)
    hf = Font(bold=True, color="FFFFFF")
    hfill = PatternFill("solid", fgColor="4A3B2A")
    for c in range(1, len(headers) + 1):
        cell = ws.cell(row=1, column=c)
        cell.font = hf
        cell.fill = hfill
        cell.alignment = Alignment(vertical="center", wrap_text=True)
    nr = 0
    kat_zaehler = {}
    for kap, eintraege in KAPITEL:
        kat_zaehler[kap] = len(eintraege)
        for t, jahr, urh, med, spr, de, en in eintraege:
            nr += 1
            ws.append([nr, kap.split("·")[0].strip(), t, jahr, urh, med, spr, de, en, detail_for(t), links_for(t)])
    widths = [6, 12, 52, 22, 42, 38, 18, 90, 90, 70, 55]
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    st = wb.create_sheet("Statistik")
    st.append(["Kapitel", "Einträge"])
    for cell in (st["A1"], st["B1"]):
        cell.font = hf; cell.fill = hfill
    for kap, n in kat_zaehler.items():
        st.append([kap, n])
    st.append(["GESAMT", nr])
    st.column_dimensions["A"].width = 70
    st.column_dimensions["B"].width = 10

    bi = wb.create_sheet("Bildindex")
    bi.append(["Datei (Ordner /nibelungen/bilder)", "Bildunterschrift"])
    for cell in (bi["A1"], bi["B1"]):
        cell.font = hf; cell.fill = hfill
    for fn, cap in sorted(BILDUNTITEL.items()):
        if os.path.exists(os.path.join(BILD, fn)):
            bi.append([fn, cap])
    bi.column_dimensions["A"].width = 45
    bi.column_dimensions["B"].width = 110
    wb.save(pfad)
    return nr, kat_zaehler

# ---------------------------------------------------------------- DOCX
def add_entry(doc, t, jahr, urh, med, spr, de, en):
    p = doc.add_paragraph()
    r = p.add_run(t)
    r.bold = True
    r.font.size = Pt(11)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.space_before = Pt(8)
    meta = doc.add_paragraph()
    mr = meta.add_run(f"{jahr} · {urh} · {med} · {spr}")
    mr.italic = True
    mr.font.size = Pt(9)
    mr.font.color.rgb = RGBColor(0x70, 0x5A, 0x3C)
    meta.paragraph_format.space_after = Pt(2)
    det = detail_for(t)
    if det:
        dt = doc.add_paragraph()
        dr = dt.add_run("Details: " + det)
        dr.font.size = Pt(8.5)
        dr.font.color.rgb = RGBColor(0x33, 0x55, 0x33)
        dt.paragraph_format.space_after = Pt(2)
    lnk = links_for(t)
    if lnk:
        lt = doc.add_paragraph()
        lr = lt.add_run("Links: " + lnk)
        lr.font.size = Pt(8)
        lr.font.color.rgb = RGBColor(0x22, 0x44, 0x88)
        lt.paragraph_format.space_after = Pt(2)
    pd = doc.add_paragraph(de)
    pd.paragraph_format.space_after = Pt(2)
    for r_ in pd.runs: r_.font.size = Pt(10)
    pe = doc.add_paragraph()
    er = pe.add_run(en)
    er.italic = True
    er.font.size = Pt(9.5)
    er.font.color.rgb = RGBColor(0x44, 0x44, 0x44)
    pe.paragraph_format.space_after = Pt(6)

def build_docx(pfad, gesamt, zaehler):
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(10.5)
    for s in doc.sections:
        s.left_margin = Cm(2.2); s.right_margin = Cm(2.2)
        s.top_margin = Cm(2.0); s.bottom_margin = Cm(2.0)

    t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run("SIEGFRIED & DIE NIBELUNGENSAGE")
    r.bold = True; r.font.size = Pt(26)
    u = doc.add_paragraph(); u.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = u.add_run("Die große Sammlung · The Grand Collection")
    r.font.size = Pt(15); r.font.color.rgb = RGBColor(0x70, 0x5A, 0x3C)
    s = doc.add_paragraph(); s.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = s.add_run(f"Alles, was rund um Siegfried und die Nibelungensage je geschaffen wurde\n"
                  f"Everything ever created around Siegfried and the Nibelungen legend\n\n"
                  f"Vollständiger Katalog: {gesamt} Werke, Quellen, Orte und Zeugnisse in 15 Kapiteln\n"
                  f"{date.today().strftime('%d.%m.%Y')}")
    r.font.size = Pt(11); r.italic = True
    doc.add_page_break()

    doc.add_heading("Vorwort · Preface", level=1)
    doc.add_paragraph(
        "Diese Sammlung versammelt – so vollständig wie möglich – alles, was rund um Siegfried, Kriemhild, Hagen, "
        "Brünhild und den Untergang der Burgunden je geschaffen wurde: die mittelalterlichen Quellen von den Eddaliedern "
        "bis zum Nibelungenlied, die volkstümliche Überlieferung des Hürnen Seyfried, sämtliche bedeutenden Editionen und "
        "Übersetzungen, die Literatur von Hebbel bis Draesner, die Musik von Wagner über Reyer bis zum Metal, Bühne, Film "
        "vom Stummfilm bis 2025, die Kunst von Schnorr bis Barlach, Spiele, die Wissenschaftsgeschichte, die Erinnerungsorte "
        "zwischen Xanten und Königswinter – und die politische Schattenseite des Stoffs. Jeder Eintrag enthält eine deutsche "
        "Beschreibung und eine englische Zusammenfassung.")
    doc.add_paragraph(
        "This collection gathers – as completely as possible – everything ever created around Siegfried, Kriemhild, Hagen, "
        "Brünhild and the fall of the Burgundians: the medieval sources from the Eddic lays to the Nibelungenlied, the popular "
        "tradition of Hürnen Seyfried, all major editions and translations, literature from Hebbel to Draesner, music from "
        "Wagner and Reyer to metal, stage and film from silent cinema to 2025, art from Schnorr to Barlach, games, the history "
        "of scholarship, the sites of memory between Xanten and Königswinter – and the political dark side of the material. "
        "Each entry carries a German description and an English summary.").italic = True

    doc.add_heading("Umfang & Methode · Scope & Method", level=1)
    doc.add_paragraph(
        f"Insgesamt {gesamt} Einträge. Grundlage sind die Handschriften- und Editionsgeschichte (UNESCO-Dossier, Bayerische "
        "Staatsbibliothek, Badische Landesbibliothek), die Rezeptions-Synopse von Gunter Grimm (nibelungenrezeption.de), "
        "die Forschungsliteratur (Heusler, Müller, McConnell u. a.) sowie Recherchen zu Film-, Musik- und Kunstgeschichte. "
        "Die beigefügte Masterliste (.xlsx) enthält alle Einträge als sortier- und filterbare Datenbank; der Ordner /nibelungen/bilder "
        "enthält gesammelte Bilddokumente aus gemeinfreien Quellen.")
    doc.add_paragraph(
        f"{gesamt} entries in total. Basis: manuscript and edition history (UNESCO dossier, Bavarian State Library, Baden "
        "State Library), Gunter Grimm's reception synopsis (nibelungenrezeption.de), research literature (Heusler, Müller, "
        "McConnell and others) plus film, music and art history research. The accompanying master list (.xlsx) contains all "
        "entries as a sortable database; the folder /nibelungen/bilder holds collected visual documents from public-domain sources.").italic = True

    doc.add_heading("Kapitelübersicht · Overview", level=1)
    for kap, eintraege in KAPITEL:
        doc.add_paragraph(f"{kap} — {len(eintraege)} Einträge", style="List Bullet")

    for kap, eintraege in KAPITEL:
        doc.add_page_break()
        doc.add_heading(kap, level=1)
        doc.add_paragraph(f"{len(eintraege)} Einträge · {len(eintraege)} entries").italic = True
        for e in eintraege:
            add_entry(doc, *e)

    doc.add_page_break()
    doc.add_heading("Bildtafeln · Image Plates", level=1)
    doc.add_paragraph("Gesammelte Bilddokumente aus gemeinfreien Quellen (Wikimedia Commons u. a.). "
                      "Collected visual documents from public-domain sources.").italic = True
    for fn, cap in sorted(BILDUNTITEL.items()):
        pf = os.path.join(BILD, fn)
        if not os.path.exists(pf):
            continue
        doc.add_heading(cap, level=3)
        try:
            doc.add_picture(pf, width=Cm(15))
            doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        except Exception as e:
            doc.add_paragraph(f"[Bild konnte nicht eingebettet werden: {fn} — {e}]")

    doc.add_page_break()
    doc.add_heading("Anhang: Quellenlage · Appendix: Sources", level=1)
    for q in [
        "UNESCO Memory of the World – Nominierung der Nibelungenlied-Handschriften A/B/C (2009).",
        "Bayerische Staatsbibliothek: Cgm 34 & Cgm 31 (bavarikon, Digitalisate).",
        "Badische Landesbibliothek Karlsruhe: Cod. Donaueschingen 63 & ‚Sammlung Nibelungen‘ (digital).",
        "Stiftsbibliothek St. Gallen: Cod. Sang. 857 (e-codices).",
        "Gunter Grimm u. a.: Allgemeine Synopse der Nibelungen-Rezeption – nibelungenrezeption.de (Musiktabelle 2019 u. a.).",
        "Gentry, McConnell, Müller, Wunderlich (Hrsg.): The Nibelungen Tradition. An Encyclopedia (Routledge 2002/2011).",
        "Jan-Dirk Müller: Spielregeln für den Untergang (1998); Varianz – Die Nibelungenfragmente (2023).",
        "Andreas Heusler: Nibelungensage und Nibelungenlied (1921/1982).",
        "Nibelungenlied-Gesellschaft e. V. (Worms): Beiträge zur Bild- und Wirkungsgeschichte.",
        "Wikipedia, TV Tropes, H-Net Reviews, Discogs, IMDb, Filmdienst, MoMA, J. Paul Getty Museum, British Museum: Einzelnachweise zu Werken und Fassungen.",
    ]:
        doc.add_paragraph(q, style="List Bullet")
    doc.add_paragraph()
    doc.add_paragraph("Zusammenstellung: Arena.ai Agent Mode · Recherche-Datum: " + date.today().strftime("%d.%m.%Y") +
                      " · Alle Bildquellen gemeinfrei oder CC-lizenziert (Wikimedia Commons).").italic = True
    doc.save(pfad)
    return doc

if __name__ == "__main__":
    nr, z = build_xlsx(os.path.join(BASE, "Nibelungen-Masterliste.xlsx"))
    build_docx(os.path.join(BASE, "Nibelungen-Sammlung.docx"), nr, z)
    print(f"Fertig: {nr} Einträge")
    for k, v in z.items():
        print(f"  {k}: {v}")
