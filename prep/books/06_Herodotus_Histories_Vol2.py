"""The History of Herodotus, Vol. II (Books V-IX), tr. G. C. Macaulay (Project Gutenberg #2456).

Same PG edition as Vol. I, so the cleaning logic is shared: see 06_Herodotus_Histories_Vol1.py.
This file only states what Vol. II is expected to contain.
"""
import importlib.util, os

_spec = importlib.util.spec_from_file_location(
    "herodotus_vol1_rules", os.path.join(os.path.dirname(os.path.abspath(__file__)), "06_Herodotus_Histories_Vol1.py"))
_vol1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_vol1)

VOL2 = {
    "volume": "Two",
    "noterefs": 722,                  # linknoteref 106, link6noteref 129, link7noteref 244, link8noteref 116, link9noteref 127
    "noteref_punct": 12,              # 11 x "journey. <a>47</a>." and 1 x "hundred, <a>3001</a>, and"
    "running_title": "pgepubid00005",
    "toc_drop": ["THE HISTORY OF HERODOTUS", "Translated into English by G. C. Macaulay",
                 "IN TWO VOLUMES VOL. II.", "Contents", "PREPARER'S NOTE"],
    "books": ["V", "VI", "VII", "VIII", "IX"],
    "preface": False,
    "sections_lead": 764,             # 743 "N. ", 18 "N, ", 1 "88,—", 1 "76....", 1 "113 So"
    "joins": 22,                      # 18 "N, ..." + 4 "N. and ..." (V.15, VI.59, VI.130, VIII.82)
                                      # continuing the previous sentence (not "123, and similarly")
    "lacunae": 1,                     # "76.... and they had" -> "... and they had"
    "subsections": 34,                # Stein's sub-section letters: (a)x8 (b)x8 (c)x7 (d)x4 (e)x2 (f)x2 (g)x2 (h)x1
    "dup_sections": 1,                # Book VII: "38." printed twice (the second is really 39)
    "inline": [
        (r"Hermes\.\s+8\.\s+The manner", "Hermes. The manner"),
        (r"also\.\s+35\.\s+Just so", "also. Just so"),
        (r"to do\.\s+55\.\s+So when", "to do. So when"),
        (r"Laïos:\s+61, and the third", "Laïos: and the third"),
    ],
    "fixes": [
        (r"\bOEdipus\b", "Oedipus"),
        (r"Sacans;: and", "Sacans; and"),
        # Square brackets that only mark passages Macaulay suspected as interpolations:
        # keep the words, drop the brackets.
        (r"unmoved\. \[And in an oracle", "unmoved. And in an oracle"),
        (r'aforetime\."\]', 'aforetime."'),
        (r"to that man he gave her\.\]", "to that man he gave her."),
        (r"Assyrians: \[among these were the Chaldeans\]:", "Assyrians: among these were the Chaldeans:"),
        (r"eunuchs\. \[Now the Pedasians", "eunuchs. Now the Pedasians"),
        (r"Pedasians was Hermotimos\.\]", "Pedasians was Hermotimos."),
    ],
    "double_period": 167,             # paragraph-final ".." in the source
    "colon_period": 0,
    "allowed_digits": [],
}


def fix(book):
    _vol1.clean(book, VOL2)
