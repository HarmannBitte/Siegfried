# -*- coding: utf-8 -*-
# Teil 11: Arthur Rackham — vollständiges Tafelverzeichnis beider Wagner-Bände
# (Titel & Seitenangaben nach Wikisource/Project Gutenberg, Erstdrucke Heinemann 1910/1911).

# (Tafeltitel, Seite) — The Rhinegold & The Valkyrie (1910), 34 Farbtafeln
RV = [
('"Raging, Wotan rides to the rock! Like a storm-wind he comes!"', "Frontispiece"),
("The frolic of the Rhine-Maidens", "4"),
("The Rhine-Maidens teasing Alberich", "10"),
('"Mock away! Mock! The Niblung makes for your toy!"', "14"),
('"Seize the despoiler! Rescue the gold! Help us! Woe! Woe!"', "16"),
("Freia, the fair one", "22"),
('"The Rhine\'s pure-gleaming children told me of their sorrow"', "28"),
("Fasolt suddenly seizes Freia and drags her to one side with Fafner", "32"),
("The Gods grow wan and aged at the loss of Freia", "34"),
('Mime, howling: "Ohé! Ohé! Oh! Oh!"', "38"),
("Mime writhes under the lashes he receives", "40"),
("Alberich drives in a band of Niblungs laden with gold and silver treasure", "44"),
('"Ohé! Ohé! Horrible dragon, O swallow me not! Spare the life of poor Loge!"', "50"),
('"Hey! Come hither, and stop me this cranny!"', "64"),
('"Erda bids thee beware"', "66"),
("Fafner kills Fasolt", "68"),
('"To my hammer\'s swing hitherward sweep vapours and fogs! Donner, your lord, summons his hosts!"', "70"),
('"The Rhine\'s fair children, bewailing their lost gold, weep"', "72"),
('"This healing and honeyed draught of mead deign to accept from me." — "Set it first to thy lips"', "80"),
("Hunding discovers the likeness between Siegmund and Sieglinde", "82"),
("Sieglinde prepares Hunding's draught for the night", "88"),
('"Siegmund the Walsung thou dost see! As bride-gift he brings thee this sword"', "100"),
("Brünnhilde", "102"),
("Fricka approaches in anger", "104"),
("Brünnhilde slowly and silently leads her horse down the path to the cave", "110"),
('"Father! Father! Tell me what ails thee? With dismay thou art filling thy child!"', "112"),
("Brünnhilde stands for a long time dazed and alarmed", "118"),
("Brünnhilde with her horse, at the mouth of the cave", "122"),
('"I flee for the first time and am pursued: Warfather follows close"', "138"),
('"There as a dread dragon he sojourns, and in a cave keeps watch over Alberich\'s ring"', "142"),
("The ride of the Valkyries", "148"),
('"Appear, flickering fire, encircle the rock with thy flame! Loge! Loge! Appear!"', "156"),
("As he moves slowly away, Wotan turns and looks sorrowfully back at Brünnhilde", "158"),
("The sleep of Brünnhilde", "160"),
]

# (Tafeltitel, Seite) — Siegfried & the Twilight of the Gods (1911), 30 Farbtafeln
S = [
('"Nothung! Nothung! Conquering sword!"', "Frontispiece"),
("Mime at the anvil", "4"),
("Mime and the infant Siegfried", "8"),
('"And there I learned what love was like"', "10"),
("Siegfried sees himself in the stream", "12"),
("Mime finds the mother of Siegfried in the forest", "14"),
('"In dragon\'s form Fafner now watches the hoard"', "22"),
("Mime and the Wanderer", "24"),
("The forging of Nothung", "34"),
("Siegfried kills Fafner", "56"),
('"The hot blood burns like fire!"', "58"),
("The dwarfs quarrelling over the body of Fafner", "62"),
('"Magical rapture pierces my heart; fixed is my gaze, burning with terror; I reel, my heart faints and fails!"', "86"),
('"Sun, I hail thee! Hail, O light! Hail, O glorious day!"', "88"),
("Brünnhilde throws herself into Siegfried's arms", "98"),
("The three Norns", "104"),
("The Norns vanish", "108"),
("Siegfried leaves Brünnhilde in search of adventure", "110"),
("Siegfried hands the drinking-horn back to Gutrune, and gazes at her with sudden passion", "120"),
("Brünnhilde kisses the ring that Siegfried has left with her", "124"),
("The ravens of Wotan", "128"),
('"The ring upon thy hand — ah, be implored! For Wotan fling it away!"', "130"),
("The wooing of Grimhilde, the mother of Hagen", "136"),
('"Swear to me, Hagen, my son!"', "138"),
('"O wife betrayed, I will avenge thy trust deceived"', "154"),
('"Though gaily ye may laugh, in grief ye shall be left; for, mocking maids, this ring ye ask shall never be yours"', "162"),
('"Siegfried! Siegfried! Our warning is true: flee, oh, flee from the curse!"', "164"),
("Siegfried's death", "172"),
("Brünnhilde on Grane leaps on to the funeral pyre of Siegfried", "180"),
("The Rhine-Maidens obtain possession of the ring and bear it off in triumph", "182"),
]

def _mk(band, jahr, seq):
    out = []
    for i, (titel, seite) in enumerate(seq, 1):
        t = titel.replace('"', "'").replace("''", "'")
        out.append((
            f"Rackham-Tafel {band} {i:02d}: {t[:70]}",
            jahr, "Arthur Rackham", "Farbtafel (Buch)", "Englisch",
            f"Farbtafel {i}/{len(seq)} zu ‚{band}‘ (London: Heinemann {jahr}), gegenübers. S. {seite}: {t}.",
            f"Colour plate {i}/{len(seq)} for '{band}' (London: Heinemann {jahr}), facing p. {seite}: {t}.",
        ))
    return out

KUENSTLER_XXX = _mk("The Rhinegold & The Valkyrie", "1910", RV) + _mk("Siegfried & the Twilight of the Gods", "1911", S)

DETAIL11 = {
"Arthur Rackham (Text: Margaret Armour)": "Zwei Bände: ‚The Rhinegold & The Valkyrie‘ (London: William Heinemann; New York: Doubleday, Page & Co., Erstdruck November 1910) und ‚Siegfried & the Twilight of the Gods‘ (1911); Übersetzung Margaret Armour; Trade-Ausgabe: 34 bzw. 30 auf braunem Karton eingeklebte Farbtafeln mit geflüsterten Gewebeschutzblättern + sw Zeichnungen; signierte Luxusausgabe à 1.150 nummerierten Exemplaren (Einband-Design Rackham, Pergament, Goldprägung); Gesamttitel ‚The Ring of the Niblung: A Trilogy with a Prelude‘; Auktionen: Riall S. 103/105.",
"Rackham-Tafel": "Erstdruck-Bezug: Heinemann 1910/1911; Tafeltitel und Seitenangaben nach Wikisource/Project Gutenberg (Scans der Ausgaben); Farbtafeln auf Kunstpapier mit Gewebeschutzblättern; gemeinfrei (Rackham † 1939); Commons-Kategorien: ‚The Rhinegold & The Valkyrie (Armour, 1911)‘ u. a.",
}
