"""Relativity: The Special and General Theory — Albert Einstein, authorised translation by
Robert W. Lawson (Methuen, 1920; Project Gutenberg #30155, from the Einstein Reference Archive).

What this does (see POLICY.md):
  * Opening: drops h-0 (PG header, title page, the Einstein Reference Archive imprint lines,
    the Contents table and the note about the missing fifth appendix) and h-38 (PG licence). One
    opening paragraph "Relativity: The Special and General Theory. By Albert Einstein.
    Translated by Robert W. Lawson." goes at the top of Einstein's Preface.
  * Footnotes: the markers ([1] ... [27], [Note]) and the "Note" lines before each footnote go.
    Einstein's own footnotes are kept and read where they stand, after the paragraph they
    annotate (as in The Problems of Philosophy). Dropped: Lawson's note [3] on "Trafalgar Square"
    ("(R. W. L.)"), Lawson's note [27] on Adams 1924 ("R.W.L.—translator"), and the archive's
    note "[Note] The equation E = mc² has been thoroughly proved time and again since this time."
    with its pointer "; see Note, p. 48" in the text. The page reference "(Cf. p. 132)" in note
    [23] goes.
  * Mathematics. The narrator reads text only, and 60 of the formulas and figures are images.
      - Formulas (images and typed formulas alike) are written as spoken English taken from the
        formula itself: "x′ = (x − vt)/√(1 − v²/c²)" -> "x prime equals x minus v t, all divided
        by the square root of one minus v squared over c squared". Grouping is said with "the
        quantity ...". A displayed formula is joined to the sentence it belongs to, together
        with the continuation paragraph after it, so that no sentence is broken.
      - Equation numbers are kept, as "equation (1)", only in Appendix I and II and for (A) and
        (B) in Section XIII, where the prose refers to them; the dot leaders go.
      - Symbols in the prose are said: K′ -> "K prime", K″ -> "K double prime", K₀ -> "K zero",
        x₁ -> "x one", g₁₁ -> "g one one", mc² -> "m c squared", ds -> "d s", AB -> "A B",
        A → M -> "A to M", Greek letters by name (pi, rho, phi, omega, lambda, mu, sigma, nu,
        kappa, alpha, beta, delta).
      - Figures 1-5 (diagrams; the caption is part of the image) and the table of star
        displacements in Appendix III are deleted, with the one sentence that only introduces
        the table. The prose that refers to the figures stays.
  * Editorial matter in the text: the translator's glosses "(lit. “path-curve”", "(lit.
    “specially marked out”)", "(lit. “heaviness”)", the archive's bracketed insertions
    "[in vacuum]", "[British]", "[first world]", "[see the end of Appendix II]", the
    bibliographic parenthesis after Freundlich's paper, and the list of symbols that ends
    Appendix IV ("K = co-ordinate system" ...).
  * Clear typing errors fixed (listed in TYPOS), including formula errors: equation (4) lacks
    its constant mu, "x′, y′, x′, t′" for "x′, y′, z′, t′", "v₀"/"(v)" for the frequency nu,
    and "the angle a" for alpha.
  * Headings in title case: "Part I: The Special Theory of Relativity" + "Chapter I: Physical
    Meaning of Geometrical Propositions" (merged in the TOC as "Part I: ... — Chapter I: ..."),
    "Chapter II: The System of Co-ordinates", ..., "Appendices — Appendix I: Simple Derivation
    of the Lorentz Transformation". The sub-headings (a), (b), (c) of Appendix III stay in the
    text but leave the TOC.
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text, local, has_class, unwrap

OPENING = "Relativity: The Special and General Theory. By Albert Einstein. Translated by Robert W. Lawson."
SQ = "the square root of one minus v squared over c squared"

# Chapter titles (roman numeral, title) in order, pages h-2 .. h-33.
CHAPTERS = [
    ("I", "Physical Meaning of Geometrical Propositions"),
    ("II", "The System of Co-ordinates"),
    ("III", "Space and Time in Classical Mechanics"),
    ("IV", "The Galileian System of Co-ordinates"),
    ("V", "The Principle of Relativity (in the Restricted Sense)"),
    ("VI", "The Theorem of the Addition of Velocities Employed in Classical Mechanics"),
    ("VII", "The Apparent Incompatibility of the Law of Propagation of Light with the Principle of Relativity"),
    ("VIII", "On the Idea of Time in Physics"),
    ("IX", "The Relativity of Simultaneity"),
    ("X", "On the Relativity of the Conception of Distance"),
    ("XI", "The Lorentz Transformation"),
    ("XII", "The Behaviour of Measuring-Rods and Clocks in Motion"),
    ("XIII", "Theorem of the Addition of Velocities. The Experiment of Fizeau"),
    ("XIV", "The Heuristic Value of the Theory of Relativity"),
    ("XV", "General Results of the Theory"),
    ("XVI", "Experience and the Special Theory of Relativity"),
    ("XVII", "Minkowski’s Four-Dimensional Space"),
    ("XVIII", "Special and General Principle of Relativity"),
    ("XIX", "The Gravitational Field"),
    ("XX", "The Equality of Inertial and Gravitational Mass as an Argument for the General Postulate of Relativity"),
    ("XXI", "In What Respects Are the Foundations of Classical Mechanics and of the Special Theory of Relativity Unsatisfactory?"),
    ("XXII", "A Few Inferences from the General Principle of Relativity"),
    ("XXIII", "Behaviour of Clocks and Measuring-Rods on a Rotating Body of Reference"),
    ("XXIV", "Euclidean and Non-Euclidean Continuum"),
    ("XXV", "Gaussian Co-ordinates"),
    ("XXVI", "The Space-Time Continuum of the Special Theory of Relativity Considered as a Euclidean Continuum"),
    ("XXVII", "The Space-Time Continuum of the General Theory of Relativity Is Not a Euclidean Continuum"),
    ("XXVIII", "Exact Formulation of the General Principle of Relativity"),
    ("XXIX", "The Solution of the Problem of Gravitation on the Basis of the General Principle of Relativity"),
    ("XXX", "Cosmological Difficulties of Newton’s Theory"),
    ("XXXI", "The Possibility of a “Finite” and Yet “Unbounded” Universe"),
    ("XXXII", "The Structure of Space According to the General Theory of Relativity"),
]
PARTS = {2: "Part I: The Special Theory of Relativity", 19: "Part II: The General Theory of Relativity",
         31: "Part III: Considerations on the Universe as a Whole"}
APPENDICES = [   # page, numeral, title, supplementary note (kept in the heading text only)
    (34, "I", "Simple Derivation of the Lorentz Transformation", "Supplementary to Section XI"),
    (35, "II", "Minkowski’s Four-Dimensional Space (“World”)", "Supplementary to Section XVII"),
    (36, "III", "The Experimental Confirmation of the General Theory of Relativity", None),
    (37, "IV", "The Structure of Space According to the General Theory of Relativity", "Supplementary to Section XXXII"),
]

# Images: page -> [(image number, spoken text or None to delete the figure)], in document order.
FIGS = {
    10: [(1, None)],                                    # Fig. 1, train and embankment
    12: [(2, None),                                     # Fig. 2, the two co-ordinate systems
         (3, f"x prime equals x minus v t, all divided by {SQ};"),
         (4, f"t prime equals t minus v over c squared times x, all divided by {SQ}."),
         (5, f"x prime equals the quantity c minus v, times t, all divided by {SQ}; "
             f"t prime equals the quantity one minus v over c, times t, all divided by {SQ},")],
    13: [(6, f"x at the beginning of the rod equals 0 times {SQ}; x at the end of the rod equals 1 times {SQ},"),
         (7, f"{SQ}."),
         (8, SQ),
         (9, f"{SQ} equals 0,"),
         (10, f"{SQ};"),
         (11, f"t equals one divided by {SQ}."),
         (12, f"one divided by {SQ}")],
    14: [(13, "W equals v plus w, all divided by one plus v w over c squared, equation (B),"),
         (14, None),                                    # Fig. 3, the tube T
         (15, "W equals w plus v times the quantity one minus one over n squared,"),
         (16, "n equals c over w"),
         (17, "v w over c squared"),
         (18, "W equals the quantity w plus v, times the quantity one minus v w over c squared,"),
         (19, "w plus v times the quantity one minus one over n squared,")],
    16: [(20, "m times v squared over 2,"),
         (21, f"m c squared divided by {SQ}."),
         (22, "m c squared, plus m times v squared over 2, plus three eighths m times v to the fourth over c squared, and so on."),
         (23, "v squared over c squared"),
         (24, f"E zero divided by {SQ}."),
         (25, f"the quantity m plus E zero over c squared, times c squared, all divided by {SQ}."),
         (26, "m plus E zero over c squared"),
         (27, "E zero over c squared;"),
         (28, f"m c squared plus E zero, all divided by {SQ},"),
         (27, "E zero over c squared")],
    17: [(29, f"{SQ}.")],
    18: [(30, f"t prime equals t minus v over c squared times x, all divided by {SQ}."),
         (31, ", the square root of minus one times c t,")],
    20: [(32, "acceleration equals gravitational mass divided by inertial mass, times intensity of the gravitational field.")],
    26: [(33, None)],                                   # Fig. 4, Gaussian co-ordinates
    27: [(34, "the square root of minus one times c t,"),
         (35, "the square root of minus one times c t")],
    32: [(36, "pi equals the sine of r over R, divided by r over R,")],
    33: [(37, "R squared equals 2 over kappa rho.")],
    34: [(38, "a equals lambda plus mu, all over 2,"),
         (39, "b equals lambda minus mu, all over 2,"),
         (40, "x prime equals a x minus b c t, c t prime equals a c t minus b x, equations (5)."),
         (41, "x equals b c over a, times t."),
         (42, "v equals b c over a, equation (6)."),
         (43, "delta x equals one over a, equation (7)."),
         (44, "x prime equals a times the quantity one minus v squared over c squared, times x."),
         (45, "delta x prime equals a times the quantity one minus v squared over c squared, equation (7a)."),
         (46, "a squared equals one divided by one minus v squared over c squared, equation (7b)."),
         (47, f"x prime equals x minus v t, all divided by {SQ}; t prime equals t minus v over c squared "
              f"times x, all divided by {SQ}, equations (8)."),
         (48, "y prime equals y, z prime equals z, equations (9)."),
         (49, "r equals the square root of x squared plus y squared plus z squared, equals c t,")],
    35: [(31, "square root of minus one times c t"),
         (50, "x one equals x, x two equals y, x three equals z, x four equals the square root of minus one times c t,")],
    36: [(51, "plus 24 pi cubed a squared, divided by T squared c squared times the quantity one minus e squared."),
         (52, None),                                    # Fig. 5, deflection of a star's light
         (53, "alpha equals 1.7 seconds of arc divided by delta."),
         (54, None),                                    # table of observed and calculated displacements
         (55, "nu equals nu zero times the square root of one minus v squared over c squared,"),
         (56, "nu equals nu zero times the quantity one minus one half v squared over c squared."),
         (57, "nu equals nu zero times the quantity one minus one over c squared times omega squared r squared over 2."),
         (58, "phi equals minus omega squared r squared over 2."),
         (59, "nu equals nu zero times the quantity one plus phi over c squared."),
         (60, "nu zero minus nu, all over nu zero, equals K over c squared times M over r.")],
}

# Typed formulas that are a paragraph of their own: page -> [(text, spoken)]. Text is compared
# with all whitespace removed, after <sub>/<sup> became "_"/"^".
FORMS = {
    8: [("w = c – v.", "w equals c minus v.")],
    12: [("y′ = y", "y prime equals y;"), ("z′ = z", "z prime equals z;"),
         ("x′ = x – vt", "x prime equals x minus v t;"), ("y′ = y", "y prime equals y;"),
         ("z′ = z", "z prime equals z;"), ("t′ = t", "t prime equals t."),
         ("x = ct,", "x equals c t,"), ("x′ = ct′", "x prime equals c t prime")],
    13: [("t = 0", "t equals 0")],
    14: [("x′ = wt′", "x prime equals w t prime."), ("x = (v + w)t", "x equals the quantity v plus w, times t."),
         ("W = v + w . . . . . . . (A).", "W equals v plus w, equation (A)."),
         ("x′ = wt′", "x prime equals w t prime")],
    20: [("(Force) = (inertial mass) x (acceleration),", "Force equals inertial mass times acceleration,"),
         ("(Force) = (gravitational mass) x (intensity of the gravitational field),",
          "Force equals gravitational mass times intensity of the gravitational field,")],
    26: [("P: u, v", "P: u, v;"), ("P′: u + du, v + dv,", "P prime: u plus d u, v plus d v,"),
         ("ds^2 = g_11du^2 + 2g_12du dv + g_22dv^2,",
          "d s squared equals g one one d u squared, plus 2 g one two d u d v, plus g two two d v squared,"),
         ("ds^2 = du^2 + dv^2", "d s squared equals d u squared plus d v squared."),
         ("ds^2 = g_11dx_1^2 + 2g_12dx_1dx_2 . . . . + g_44dx_4^2,",
          "d s squared equals g one one d x one squared, plus 2 g one two d x one d x two, and so on, plus g four four d x four squared,"),
         ("ds^2 = dx_1^2 + dx_2^2 + dx_3^2 + dx_4^2.",
          "d s squared equals d x one squared plus d x two squared plus d x three squared plus d x four squared.")],
    27: [("dx^2 + dy^2 + dz^2 – c^2dt^2 = dx′^2 + dy′^2 + dz′^2 – c^2dt′^2.",
          "d x squared plus d y squared plus d z squared minus c squared d t squared equals d x prime squared "
          "plus d y prime squared plus d z prime squared minus c squared d t prime squared."),
         ("ds^2 = dx^2 + dy^2 + dz^2 – c^2 dt^2,",
          "d s squared equals d x squared plus d y squared plus d z squared minus c squared d t squared,"),
         ("ds^2 = dx_1^2 + dx_2^2 + dx_3^2 + dx_4^2.",
          "d s squared equals d x one squared plus d x two squared plus d x three squared plus d x four squared")],
    34: [("x = ct", "x equals c t"),
         ("x – ct = 0 . . . . . (1).", "x minus c t equals 0, equation (1)."),
         ("x′ – ct′ = 0 . . . . . (2)", "x prime minus c t prime equals 0, equation (2)."),
         ("(x′ – ct′) = λ(x – ct) . . . (3).", "x prime minus c t prime equals lambda times the quantity x minus c t, equation (3),"),
         ("(x′ + ct′) = (x + ct) . . . (4).", "x prime plus c t prime equals mu times the quantity x plus c t, equation (4)."),
         ("x′ = ax", "x prime equals a x."),
         ("x′^2 – c^2t′^2 = x^2 – c^2t^2 . . . . . . (8a).",
          "x prime squared minus c squared t prime squared equals x squared minus c squared t squared, equation (8a)."),
         ("x^2 + y^2 + z^2 – c^2t^2 = 0 . . . . . (10).",
          "x squared plus y squared plus z squared minus c squared t squared equals 0, equation (10)."),
         ("r′ = ct′", "r prime equals c t prime"),
         ("x′^2 + y′^2 + z′^2 – c^2t′^2 = 0 . . . . . . (10a).",
          "x prime squared plus y prime squared plus z prime squared minus c squared t prime squared equals 0, equation (10a)."),
         ("x′^2 + y′^2 + z′^2 – c^2t′^2 = σ (x^2 + y^2 + z^2 – c^2t^2) (11).",
          "x prime squared plus y prime squared plus z prime squared minus c squared t prime squared equals sigma times "
          "the quantity x squared plus y squared plus z squared minus c squared t squared, equation (11)."),
         ("x′^2 + y′^2 + z′^2 – c^2t′^2 = x^2 + y^2 + z^2 – c^2t^2 (11a).",
          "x prime squared plus y prime squared plus z prime squared minus c squared t prime squared equals "
          "x squared plus y squared plus z squared minus c squared t squared, equation (11a),")],
    35: [("x_1′^2 + x_2′^2 + x_3′^2 + x_4′^2 = x_1^2 + x_2^2 + x_3^2 + x_4^2(12).",
          "x one prime squared plus x two prime squared plus x three prime squared plus x four prime squared equals "
          "x one squared plus x two squared plus x three squared plus x four squared, equation (12)."),
         ("x_1′^2 + x_2′^2 + x_3′^2 = x_1^2 + x_2^2 + x_3^2",
          "x one prime squared plus x two prime squared plus x three prime squared equals "
          "x one squared plus x two squared plus x three squared.")],
    36: [("v = ωr,", "v equals omega r,")],
}

# Formulas and symbols inside sentences, and editorial matter: page -> [(regex, replacement, count)].
# A space in a pattern also matches a line break.
INLINE = {
    2: [(r"distances AB and BC", "distances A B and B C", 1)],
    3: [(r"the distance AB\.", "the distance A B.", 1)],
    4: [(r"trajectory \(lit\. “path-curve”,", "trajectory,", 1)],
    7: [(r"distance W = v \+ w relative", "distance W equals v plus w relative", 1)],
    8: [(r"velocity c = 300,000 km\./sec\. At all", "velocity c equals 300,000 kilometres per second. At all", 1),
        (r"in vacuo \[in vacuum\] must", "in vacuo must", 1)],
    9: [(r"\bAB\b", "A B", 2)],
    12: [(r"substitute for x the value ct in", "substitute for x the value c t in", 1)],
    16: [(r"The first term mc\^2 does", "The first term m c squared does", 1),
         (r"the term mc\^2, which", "the term m c squared, which", 1),
         (r"\(1920; see, p\. 48\)", "(1920)", 1)],
    17: [(r"β-rays", "beta-rays", 1)],
    18: [(r"Δt′", "delta t prime", 1), (r"Δt\b", "delta t", 1)],
    19: [(r" \(lit\. “specially marked out”\)", "", 1)],
    20: [(r" \(lit\. “heaviness”\)", "", 1)],
    24: [(r"π = 3\.14 \. \. \.,", "pi equals 3.14…,", 1)],
    26: [(r"where du and dv signify", "where d u and d v signify", 1),
         (r"the very small number ds\.", "the very small number d s.", 1),
         (r"If a distance ds is", "If a distance d s is", 1),
         (r"co-ordinates x_1 \. \. x_4\. with", "co-ordinates x one to x four with", 1),
         (r"treatment for ds\^2 which", "treatment for d s squared which", 1)],
    27: [(r"differences dx, dy, dz and the time-difference dt\.", "differences d x, d y, d z and the time-difference d t.", 1),
         (r"events are dx′, dy′, dz′, dt′\.", "events are d x prime, d y prime, d z prime, d t prime.", 1),
         (r"the magnitude ds the", "the magnitude d s the", 1)],
    30: [(r"in 1924\. \(Cf\. p\. 132\)", "in 1924.", 1)],
    31: [(r"density ρ_0 is constant", "density rho zero is constant", 1), (r"mass ρ_0V\.", "mass rho zero V.", 1), (r"proportional to ρ_0V\. For", "proportional to rho zero V. For", 1),
         (r"proportional to ρ_0V/F or to ρ_0R\.", "proportional to rho zero V over F or to rho zero R.", 1)],
    32: [(r"“radius” \(2π\^2R\^3\)", "“radius” (2 pi squared R cubed)", 1),
         (r"then F = 4πr\^2; if", "then F equals 4 pi r squared; if", 1),
         (r"less than 4πr\^2\.", "less than 4 pi r squared.", 1)],
    33: [(r"gives 2/k = 1\.08 x 10\^27; ρ is", "gives 2 over kappa equals 1.08 times 10 to the 27th power; rho is", 1),
         (r"matter and k is a constant", "matter and kappa is a constant", 1)],
    34: [(r"the disappearance of \(x – ct\) involves the disappearance of \(x′ – ct′\)\.",
          "the disappearance of x minus c t involves the disappearance of x prime minus c t prime.", 1),
         (r"K′\(t′ = 0\)", "K prime (t prime equals 0)", 1),
         (r"x′, y′, x′, t′", "x′, y′, z′, t′", 2),      # typing error: z
         (r"x, y, x, t", "x, y, z, t", 2)],
    35: [(r"\(11a\) \[see the end of Appendix II\] is", "(11a) is", 1),
         (r"system \(x′_1, x′_2, x′_3\) with", "system (x one prime, x two prime, x three prime) with", 1),
         (r"then x′_1, x′_2, x′_3, are", "then x one prime, x two prime, x three prime, are", 1)],
    36: [(r"angle 2π in", "angle 2 pi in", 1),
         (r"above mentioned \+43 seconds", "above mentioned plus 43 seconds", 1),
         (r"distance of Δ sun-radii", "distance of delta sun-radii", 1),
         (r"deflection \(α\) should", "deflection (alpha) should", 1),
         (r"corresponding to the angle a\.", "corresponding to the angle alpha.", 1),   # α printed as a
         (r" The rectangular components of the observed and of the calculated deviations of the stars "
          r"\(in seconds of arc\) are set forth in the following table of results:", "", 1),
         (r"the \[British\] Royal Society", "the Royal Society", 1),
         (r"by the \[first world\] war", "by the war", 1),
         (r"If v_0, represents", "If nu zero represents", 1),                         # ν printed as v
         (r"the clock \(v\) when", "the clock (nu) when", 1),
         (r"Now φ = – K \(M/r\), where", "Now phi equals minus K times M over r, where", 1),
         (r"Relativitäts-Theorie” \(Die Naturwissenschaften, 1919, No\. 35, p\. 520: Julius Springer, Berlin\)\.",
          "Relativitäts-Theorie”.", 1)],
    37: [(r"about 10\^9 years", "about 10 to the power of 9 years", 1)],
}

TYPOS = {
    6: [(r"“really”\)with", "“really”) with", 1)],
    8: [(r"incompatibilitiy", "incompatibility", 1), (r"\bot a ray", "of a ray", 1)],
    10: [(r"with respect to be embankment", "with respect to the embankment", 1)],
    12: [(r"Of cause this", "Of course this", 1)],
    14: [(r"\btrom electrodynamics", "from electrodynamics", 1)],
    16: [(r"point-mass; depends", "point-mass depends", 1)],
    19: [(r"\bIines\b", "lines", 1)],
    23: [(r"gravitationial", "gravitational", 1)],
    27: [(r"contintium—accordance", "continuum—in accordance", 1)],
    28: [(r"it would to described", "it would be described", 1)],
    31: [(r"\bPart from the difficulty", "Apart from the difficulty", 1)],
    32: [(r"Riemann\. its points", "Riemann. Its points", 1)],
    34: [(r"is satisficd", "is satisfied", 1)],
    35: [(r"space co ordinates", "space co-ordinates", 1)],
    36: [(r"in such away,", "in such a way,", 1), (r"\bperhelion\b", "perihelion", 1),
         (r"observed front the earth", "observed from the earth", 1)],
}

GREEK = {"π": "pi", "ρ": "rho", "φ": "phi", "ω": "omega", "λ": "lambda", "μ": "mu", "σ": "sigma",
         "α": "alpha", "Δ": "delta", "ν": "nu", "κ": "kappa", "β": "beta"}
DIGIT = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four"}
LEFTOVER = r"[′″_^=+×√→–ΔαβγδεκλμνπρσφωψΣ]"


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def make(tag, s, cls=None):
    el = etree.Element(f"{{{XHTML}}}{tag}")
    if cls:
        el.set("class", cls)
    el.text = s
    el.tail = "\n"
    return el


def squash(s):
    return re.sub(r"\s+", "", s)


def rep(page, pattern, repl, n):
    k = sub(page.body(), pattern.replace(" ", r"\s+"), repl)
    assert k == n, f"{page.name}: {pattern!r} matched {k} times, expected {n}"


def heading(page, cid):
    h = one(page, f"//h:h3[h:a[@id='{cid}']]")
    return h


def fix(book):
    PG = {i: book.page(f"_30155-h-{i}.htm") for i in range(39)}
    KEEP = [PG[i] for i in range(1, 38)]

    # ---- pages dropped whole ----------------------------------------------------------------
    t0 = text(PG[0].body())
    for w in ["START OF THE PROJECT GUTENBERG", "Authorised Translation by Robert W. Lawson",
              "Transcription/Markup: Brian Basgen", "Contents", "The fifth Appendix was added by Einstein"]:
        assert w in t0, w
    assert PG[38].xpath("//*[@id='pg-footer']")
    book.drop_page("_30155-h-0.htm")
    book.drop_page("_30155-h-38.htm")

    # ---- footnotes ----------------------------------------------------------------------------
    marks = 0
    for p in KEEP:
        for para in p.xpath("//h:p"):
            if text(para) == "Note" or (not text(para) and not para.xpath(".//h:img", namespaces={"h": XHTML})):
                remove(para)
    notes = {}
    for p in KEEP:
        for fn in p.xpath("//h:p[@class='footnote']"):
            a = fn.xpath("./h:a[contains(@class,'pginternal')]", namespaces={"h": XHTML})
            if not a:
                continue        # continuation of note [10] or [25], split around a formula
            label = text(a[0]).strip("[] ")
            notes[label] = fn
            remove(a[0])
            for br in fn.xpath("./h:br", namespaces={"h": XHTML}):
                if br.getprevious() is None and not (fn.text or "").strip():
                    remove(br)
        for a in p.xpath("//h:a[contains(@class,'pginternal')]"):
            assert re.fullmatch(r"\[(\d+|Note)\]", text(a)), (p.name, text(a))
            remove(a)
            marks += 1
    assert marks == 28 and set(notes) == {str(i) for i in range(1, 28)} | {"Note"}, (marks, sorted(notes))
    assert text(notes["3"]).endswith("(R. W. L.)")
    assert text(notes["27"]).endswith("R.W.L.—translator")
    assert text(notes["Note"]).startswith("The equation E = mc")
    for k in ("3", "27", "Note"):
        remove(notes[k])

    # ---- the list of symbols at the end of Appendix IV ------------------------------------------
    last = [para for para in PG[37].xpath("//h:p") if text(para).startswith("K = co-ordinate system")]
    assert len(last) == 1
    tail = [last[0]] + [e for e in last[0].itersiblings() if local(e) == "p"]
    assert [text(e) for e in tail][-1] == "G = gravitational field" and len(tail) == 9, [text(e) for e in tail]
    for e in tail:
        remove(e)

    # ---- flatten inline markup in the text (headings are rewritten below) ---------------------
    for p in KEEP:
        for el in list(p.body().iterdescendants()):
            if not isinstance(el.tag, str) or el.xpath("ancestor::h:h3|ancestor::h:h4", namespaces={"h": XHTML}):
                continue
            n = local(el)
            if n in ("sub", "sup"):
                set_text(el, ("_" if n == "sub" else "^") + re.sub(r"\s+", " ", "".join(el.itertext())).lstrip())
                unwrap(el)
            elif n in ("i", "b", "span", "a", "em"):
                unwrap(el)
            elif n == "br" and el.getparent() is not None and local(el.getparent()) == "p":
                el.tail = " " + (el.tail or "")
                remove(el)

    # ---- figures: spoken formula or deleted ---------------------------------------------------
    for i, items in FIGS.items():
        figs = PG[i].xpath("//h:div[@class='fig']")
        got = [int(re.search(r"image(\d+)", d.xpath(".//h:img/@src", namespaces={"h": XHTML})[0]).group(1)) for d in figs]
        assert got == [n for n, _ in items], (i, got)
        for d, (n, spoken) in zip(figs, items):
            if spoken is None:
                remove(d)
            else:
                d.addprevious(make("p", spoken, cls="formula"))
                remove(d)
    for p in KEEP:
        assert not p.xpath("//h:img"), p.name

    # ---- typed formulas that stand as paragraphs ----------------------------------------------
    for i, items in FORMS.items():
        todo = list(items)
        for para in PG[i].xpath("//h:p"):
            if todo and squash(text(para)) == squash(todo[0][0]):
                assert len(para) == 0, text(para)
                para.text = todo[0][1]
                para.set("class", "formula")
                todo.pop(0)
        assert not todo, (i, todo[0][0])

    # ---- formulas and symbols in sentences, editorial insertions, typing errors --------------
    for table in (INLINE, TYPOS):
        for i, items in table.items():
            for pat, new, n in items:
                rep(PG[i], pat, new, n)

    # generic symbols: K″, subscripts, primes, Greek letters, "=" in short inline formulas
    for p in KEEP:
        b = p.body()
        sub(b, r"K″", "K double prime")
        sub(b, r"g_(\d)(\d)", lambda m: f"g {DIGIT[m.group(1)]} {DIGIT[m.group(2)]}")
        sub(b, r"([A-Za-z])_(\d)", lambda m: f"{m.group(1)} {DIGIT[m.group(2)]}")
        sub(b, r"([A-Za-z])′", r"\1 prime")
        sub(b, r"\b(\w)\s+→\s+(\w)\b", r"\1 to \2")
        for g, name in GREEK.items():
            sub(b, rf"{g}(?=\w)", name + " ")
            sub(b, g, name)
        sub(b, r"(?<=\w)\s+=\s+(?=[\w(])", " equals ")
        sub(b, "Æ", "Ae")
        sub(b, "æ", "ae")
    for p in KEEP:
        for para in p.xpath("//h:p"):
            t = text(para)
            assert not re.search(LEFTOVER, t), (p.name, re.findall(r".{0,40}" + LEFTOVER + r".{0,40}", t))
            assert not re.search(r"\b(ct|vt|wt|mc|ds|dx|dy|dz|dt|du|dv|AB|BC)\b|\. \. \.|\[\d+\]", t), (p.name, t[:200])

    # ---- note 21 belongs after the formula its sentence introduces ----------------------------
    fn21 = notes["21"]
    nxt = fn21.getnext()
    assert has_class(nxt, "formula") and text(nxt).startswith("d x squared plus d y squared")
    fn21.getparent().remove(fn21)
    fn21.tail = "\n"
    nxt.addnext(fn21)

    # ---- join formulas into their sentence ----------------------------------------------------
    for p in KEEP:
        for f in p.xpath("//h:p[@class='formula']"):
            nxt = f.getnext()
            if nxt is not None and local(nxt) == "p" and re.match(r"[a-z]", text(nxt)) and not has_class(nxt, "formula"):
                nxt.set("class", "noindent")
        joins = p.xpath("//h:p[@class='formula' or @class='noindent']")
        for el in joins:
            prev = el.getprevious()
            assert prev is not None and local(prev) == "p" and len(prev) == 0 and len(el) == 0, (p.name, text(el)[:60])
            prev.text = (prev.text or "").rstrip() + " " + (el.text or "").strip() + "\n"
            remove(el)
        for para in p.xpath("//h:p"):
            if para.text:
                para.text = re.sub(r"[ \t\r\n]+", " ", para.text)
                para.text = re.sub(r" ([,.;:])", r"\1", para.text)
                para.text = re.sub(r"\(1\) \.", "(1).", para.text)

    # ---- opening and headings -----------------------------------------------------------------
    pref = heading(PG[1], "pref01")
    assert text(pref) == "PREFACE"
    set_text(pref, "Preface")
    pref.addprevious(make("p", OPENING))
    sig = [e for e in PG[1].xpath("//h:p") if text(e) == "A. EINSTEIN"]
    assert len(sig) == 1
    set_text(sig[0], "A. Einstein")

    toc = {"PREFACE": "Preface"}
    for k, (num, title) in enumerate(CHAPTERS):
        i = k + 2
        h = heading(PG[i], f"chap{k + 1:02d}")
        assert re.sub(r"\s+", " ", text(h)).startswith(f"{num}. "), text(h)
        old = f"{num}. " + re.sub(r"\s+", " ", text(h))[len(num) + 2:]
        set_text(h, f"Chapter {num}: {title}")
        if i in PARTS:
            ph = heading(PG[i], f"part{list(PARTS).index(i) + 1:02d}")
            old_part = re.sub(r"\s+", " ", text(ph))
            set_text(ph, PARTS[i])
            toc[old_part] = f"{PARTS[i]} — Chapter {num}: {title}"
            toc[old] = None
        else:
            toc[old] = f"Chapter {num}: {title}"
    aps = heading(PG[34], "chap33")
    assert text(aps) == "APPENDICES"
    set_text(aps, "Appendices")
    toc["APPENDICES"] = "Appendices — Appendix I: " + APPENDICES[0][2]
    for i, num, title, supp in APPENDICES:
        h = heading(PG[i], f"chap{i}")
        old = re.sub(r"\s+", " ", text(h))
        assert old.startswith(f"APPENDIX {num} "), old
        set_text(h, f"Appendix {num}: {title}" + (f" ({supp})" if supp else ""))
        toc[old] = None if num == "I" else f"Appendix {num}: {title}"
    for h4 in PG[36].xpath("//h:h4"):
        assert re.match(r"\([abc]\) ", text(h4)), text(h4)
        toc[text(h4)] = None

    done = set()

    def fn(t):
        t = re.sub(r"\s+", " ", t or "")
        assert t in toc, f"unexpected TOC entry {t!r}"
        done.add(t)
        return toc[t]
    book.retitle(fn)
    assert done == set(toc), set(toc) - done
