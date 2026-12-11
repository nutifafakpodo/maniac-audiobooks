# What the narrator should read

These audiobooks are for listeners who want **the classic itself**, read cleanly. A text-to-speech voice reads every character it is given, so anything a human narrator would skip must be taken out of the text.

## Remove
- Footnote bodies, footnote and reference markers (`*`, `†`, `[12]`, superscript numbers glued to words), and "NOTES" sections.
- Margin notes and side notes (running summaries, dates, consul lists, cross-references).
- Page numbers, Stephanus/Bekker numbers, line numbers, running heads.
- **Editorial** section numbers added by modern editors: Herodotus' and Polybius' chapter numbers, Cyropaedia's `(2)` and `(C.1)`, Giles' verse numbers in *The Art of War*, the 1.–6. list in *The Prince* ch. XX. Keep numbering that belongs to the work itself (the numbered maxims of *The Art of Worldly Wisdom*, the numbered sections of *Meditations*).
- Translators' and editors' glosses and comments inserted into the author's text, in brackets or otherwise. If brackets only mark doubtful text (suspected interpolations), keep the words and drop the brackets.
- Bibliographies, lists of editions and translations, indexes, glossaries, gazetteers, king lists, tables, figure legends and appendices made of lists or tables.
- Greek-script words and other untransliterated foreign scripts. Delete a parenthetical gloss entirely, e.g. `justice (δικαιοσύνη)`. Where a Greek word is part of the sentence, replace it with a plain transliteration (`δικαιοσύνη` → `dikaiosyne`) or the English meaning given nearby, so that the sentence still reads.
- Publisher imprints, printers' colophons, "All rights reserved", e-text producers' notes.

## Long scholarly introductions
- **The Republic:** drop Jowett's Preface and *Introduction and Analysis* (about 99,000 words). The audiobook is Plato's ten books.
- **The Art of War:** drop Giles' Preface and Introduction (textual history and lists of commentators). The audiobook is Sun Tzu's thirteen chapters.
- **Polybius:** drop the translator's Preface. Keep the Introduction's readable prose about Polybius' life and the Achaean League, but strip its citations, Greek and lists. In Vol. 2, drop all the appendices.
- **Elsewhere:** keep the translator's introduction when it is readable prose about the author or the work (*The Prince*, *Meditations*, *Cyropaedia*, *Herodotus*), but take out bibliographies and lists.
- Drop short notes that only explain apparatus we are removing (e.g. *Cyropaedia*'s "Editor's Note" about the marginal notes).

## Openings
Replace the title page (and the scattered imprint lines around it) with **one** clean opening paragraph, e.g.
`The Prince. By Niccolò Machiavelli. Translated by W. K. Marriott.`
Keep dedications only if they are real prose by the author or translator and short. Never have the book title read twice in a row.

## Chapter titles
Chapter titles show in audiobook players and may be read aloud, so make them short, clean and consistent:
- Use title case, not ALL CAPS.
- No trailing full stops or commas, no footnote numbers, no "Æt. 1-25" or "§".
- Don't repeat the book title in front of a chapter title ("The History of Herodotus — Book I…" → "Book I: Clio").
- Use a consistent style within a book, e.g. `Book I`, `Book II`, or `Chapter III: Concerning Mixed Principalities`.
- Keep roman numerals.
- Retitle through `book.retitle(...)` so the nav and the NCX both change.

## Text fixes
- Fix clear OCR and typing errors (`ofF` → `off`, `*Tis` → `'Tis`, `]` for `l` inside a word). List each replacement explicitly. No fuzzy auto-correction.
- Rejoin paragraphs that a page break split mid-sentence.
- Write all-caps passages in sentence case.

## Never
- Never delete the author's own words to save time, or rewrite the translation.
- If you are not sure something is apparatus, leave it in and mention it in your report.
- Never change files outside your own `books/<id>.py` module(s).
