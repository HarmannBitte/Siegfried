# -*- coding: utf-8 -*-
# Teil 7: Audit-Gapfill — nach Volltextprüfung aller Datenlisten gefundene Lücken.

QU_X = [
("Grípisspó (Gripisspó)", "13. Jh. (Codex Regius)", "anonym (Island)", "Lied der Lieder Edda (Codex Regius)", "Altisländisch",
 "Erstes Sigurd-Lied des Zyklus: der Zwerg Grípir prophezeiht Siegfried sein ganzes Schicksal – Rahmen des gesamten Sagenlaufs.",
 "The first Sigurd lay of the cycle: the dwarf Grípir prophesies Siegfried's entire fate – the frame of the whole legend."),
("Sigurðarkviða en skamma (‚Das kurze Sigurdlied‘)", "13. Jh. (Codex Regius)", "anonym (Island)", "Lied der Lieder Edda", "Altisländisch",
 "Zentrales Edda-Lied von Sigurds Tod und Brynhilds Rache – Parallelstelle zu Nibelungenlied Aventiure 15 ff.",
 "A central Edda lay of Sigurd's death and Brynhild's revenge – a parallel to Nibelungenlied aventiure 15 ff."),
("Völsunga saga", "13. Jh. (Huldarkverk-Tradition, Codex Regius u. a.)", "anonym (Island)", "Prosa-Erzählung", "Altisländisch",
 "Die isländische Prosa-Nacherzählung des Völsungen-Sigurd-Stoffes – Hauptquelle der nordischen Überlieferung neben der Edda.",
 "The Icelandic prose retelling of the Volsung-Sigurd material – the main source of the Norse tradition besides the Edda."),
("Nornagests þáttr", "13./14. Jh.", "anonym (Island)", "Þáttr (Fornaldarsögur)", "Altisländisch",
 "Erzählung vom alten Nornagest, der Sigurds Tod miterlebte – Übergang der Sage in die Wikingerzeit-Erzählwelt.",
 "The tale of old Nornagest, who witnessed Sigurd's death – the legend's bridge into the Viking-age story world."),
("Gesta Danorum (Saxo Grammaticus)", "um 1200", "Saxo Grammaticus", "Lateinische Chronik (Dänemark)", "Latein",
 "Dänische Historiographie mit heldensaglichem Material (u. a. Biarki/Hrólf-Kraki-Kreis) – lateinische Parallelüberlieferung zur germanischen Heldendichtung.",
 "Danish historiography with heroic material (including the Biarki/Hrólf Kraki cycle) – a Latin parallel tradition to Germanic heroic poetry."),
("Waltharius (Walther von Aquitanien)", "um 900", "Ekkehard I. (St. Gallen) o. a.", "Lateinisches Heldenepos", "Latein",
 "Frühester literarischer Hagen-Auftritt (Hageno) gemeinsam mit Attila und den Burgundern – Wurzeltext der Nibelungen-Welt im Frühmittelalter.",
 "The earliest literary appearance of Hagen (Hageno) alongside Attila and the Burgundians – a root text of the Nibelungen world in the early Middle Ages."),
("Alpharts Tod", "13. Jh.", "anonym", "Dietrich-Epos", "Mittelhochdeutsch",
 "Letztes großes Dietrichlied; fällt in die Handlung des Nibelungenlieds (Etzelhof) – engste Verschränkung der beiden Sagenkreise.",
 "The last great Dietrich lay; set within the Nibelungenlied's plot (Etzel's court) – the closest interlocking of the two legend cycles."),
("Ortnit", "13. Jh.", "anonym", "Dietrich-/Heldenbuch-Epos", "Mittelhochdeutsch",
 "Heldenbuch-Epos um Ortnit von Lamparten und den Zwerg Alberich – Verwandter des Nibelungen-Alberich-Motivs.",
 "A Heldenbuch epic about Ortnit of Lombardy and the dwarf Alberich – kin to the Nibelungen Alberich motif."),
("Wolfdietrich (A/B)", "13. Jh.", "anonym", "Heldenbuch-Epos", "Mittelhochdeutsch",
 "Zwei Fassungen des Wolfdietrich-Epos; im Heldenbuch mit Ortnit verbunden – Teil des gesamten deutschen Heldensagenkreises.",
 "Two versions of the Wolfdietrich epic; linked with Ortnit in the Heldenbuch – part of the whole German heroic-legend cycle."),
("König Laurin (‚Der kleine Rosengarten‘)", "13. Jh.", "anonym", "Dietrich-Epos", "Mittelhochdeutsch",
 "Rosengarten-Epos um Dietrich, den Zwergenkönig Laurin und den Rosengarten – direkte Verbindung zum Rosengartenlied der Nibelungen-Überlieferung.",
 "A rose-garden epic about Dietrich, the dwarf king Laurin and the rose garden – a direct link to the Rosengartenlied of the Nibelungen tradition."),
("Virginal (‚Die Rabenschlacht der Königin Virginal‘)", "13. Jh.", "anonym", "Dietrich-Epos", "Mittelhochdeutsch",
 "Ältestes Dietrich-Epos mit Drachenkampf und Zwergenreich – teilt Motive mit Siegfrieds Drachenkampf.",
 "The oldest Dietrich epic with dragon fight and dwarf kingdom – sharing motifs with Siegfried's dragon fight."),
("Volksballade ‚Siegfrieds Brautfahrt‘", "mittelalterlich überliefert, gesammelt 19. Jh.", "anonym (Volksdichtung)", "Volksballade", "Deutsch/Dänisch",
 "Deutsche Volksballade (‚Siegfrieds Brautfahrt‘, verwandt dänisch ‚Kong Sivard‘) – romantische Volksüberlieferung des Stoffes; Vorlage u. a. für Zöllners Kantate.",
 "A German folk ballad ('Siegfried's Bridal Quest', related to Danish 'Kong Sivard') – Romantic-era folk transmission of the material; source for Zöllner's cantata among others."),
]

FR_X = [
("‚Das Buch der Helden‘ (Augsburger Heldenbuchdruck)", "1491", "anonym (gedruckt bei Anton Sorg, Augsburg)", "Inkunabeldruck", "Frühneuhochdeutsch",
 "Erstdruck der Heldenbuch-Prosa (mit Ortnit, Wolfdietrich, Laurin u. a.) – Beginn der gedruckten Stoff-Geschichte vor dem Hürnen Seyfrit.",
 "The first print of the Heldenbuch prose (with Ortnit, Wolfdietrich, Laurin and others) – the start of the material's printed history before 'Hürnen Seyfrit'."),
]

LIT_X2 = [
("Jean Giraudoux: ‚Siegfried‘", "1928", "Jean Giraudoux", "Komödie (Théâtre des Champs-Élysées)", "Französisch",
 "Giraudoux' berühmte moderne Umdeutung: ein amnesischer Kriegsheimkehrer wird zum ‚Siegfried‘ der Nachkriegszeit (UA mit Pierre Fresnay, Regie Louis Jouvet).",
 "Giraudoux's famous modern reimagining: an amnesiac war veteran becomes the 'Siegfried' of the postwar era (premiere with Pierre Fresnay, directed by Louis Jouvet)."),
]

MUSIK_X2 = [
("Heinrich Zöllner: ‚König Sigurds Brautfahrt‘", "19./20. Jh.", "Heinrich Zöllner", "Kantate für Soli, Männerchor & Orchester", "Deutsch",
 "Vertonung der Volksballaden-Überlieferung (Siegfrieds Brautfahrt) durch den Leipziger Wagner-Umfeld-Komponisten.",
 "A setting of the folk-ballad tradition (Siegfried's Bridal Quest) by the Leipzig composer of Wagner's circle."),
("Heinrich Zöllner: ‚Der junge Siegfried‘ (nach Wagner-Motiven)", "1881", "Heinrich Zöllner", "Männerchor mit Orchester", "Deutsch",
 "Chorwerk über Motive aus Wagners ‚Siegfried‘ – Beispiel der direkten Wagner-Nachwirkung auf die Chorliteratur.",
 "A choral work on themes from Wagner's 'Siegfried' – a case of Wagner's direct influence on choral literature."),
("Heinrich Zöllner: ‚Die Hunnenschlacht‘ Op. 12", "19. Jh.", "Heinrich Zöllner", "Kantate für Soli, Männerchor & Orchester", "Deutsch",
 "Musikalische Verwandte von Kaulbachs ‚Hunenschlacht‘-Gemälde – Nibelungen-Motiv in der Männerchor-Kantate.",
 "A musical cousin of Kaulbach's 'Battle of the Huns' painting – the Nibelungen motif in the men's-chorus cantata."),
]
