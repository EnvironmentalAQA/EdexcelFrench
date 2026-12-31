"""Old-specification papers that still test the current 9FR0 content.

The legacy Edexcel GCE French (examined to 2017) had two written units: 6FR02 Understanding and Written Response
(listening, reading and writing) and 6FR04 Research, Understanding and Written Response (translation into French,
a creative or discursive essay and a research-based essay).  Pearson no longer hosts the question papers; they come
from the exampaperspractice.co.uk mirror.  The listening questions cannot be used (the recordings are not
available) and are left out, as are questions on themes 9FR0 does not have.
"""
BOARD = "Edexcel"
SPEC = "9FR0"
OLD_SPEC = "Edexcel GCE French (to 2017)"
LAYOUT = "edexcel"
SOURCES = [
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6FR02_01_que_20120525.pdf", "6FR02", "QP", "JUN12"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6FR02_01_rms_20120816.pdf", "6FR02", "MS", "JUN12"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6FR02_01_que_20130521_nowatermarks.pdf", "6FR02", "QP", "JUN13"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6FR02_01_msc_20130815.pdf", "6FR02", "MS", "JUN13"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/Question-paper-Unit-2-6FR02-June-2014.pdf", "6FR02", "QP", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/Mark-scheme-Unit-2-6FR02-June-2014.pdf", "6FR02", "MS", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6FR02_01_que_20150521.pdf", "6FR02", "QP", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6FR02_01_msc_20150812.pdf", "6FR02", "MS", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6FR04_01_que_20120619.pdf", "6FR04", "QP", "JUN12"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6FR04_01_rms_20120816.pdf", "6FR04", "MS", "JUN12"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6FR04_01_que_20130614.pdf", "6FR04", "QP", "JUN13"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6FR04_01_msc_20130815.pdf", "6FR04", "MS", "JUN13"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/Question-paper-Unit-4-6FR04-June-2014.pdf", "6FR04", "QP", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/Mark-scheme-Unit-4-6FR04-June-2014.pdf", "6FR04", "MS", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6FR04_01_que_20150615.pdf", "6FR04", "QP", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6FR04_01_msc_20150812.pdf", "6FR04", "MS", "JUN15"),
]
UNITS = {
    "6FR02": "Unit 2 · Understanding and Written Response",
    "6FR04": "Unit 4 · Research, Understanding and Written Response",
}
OFFSPEC = [
    r"naturaleza|medio ambiente|medioambient|reciclaj|contaminaci|cambio climático",   # environment: not a 9FR0 theme
    r"\bsalud\b|obesidad|gripe|tabaco|fumar|dieta",                                   # health and lifestyle: not a 9FR0 theme
]
QWORD = True    # 6FR04 labels its questions "Question 1"
# Each reading text ("Texte 5 ...") is printed before its question: it starts that question
MS_STRONG_UNITS = ("6FR04",)   # its mark schemes number the translation chunks 1., 2., ... before the "Question 2" label
HEADINGS = r"^(SECTION [A-C]\b|Texte \d+\b|Passage \d+\b)"
# 6FR02: questions 1-4 are listening (the recordings are not available) and 8 is a stimulus-based article, which 9FR0
# does not set; 6FR04: questions 2-3 are free creative/discursive and research essays, which 9FR0 replaced with essays
# on set works.  What is left: the reading questions (on a 9FR0 theme) and the translations into French.
DROP_Q = {"6FR02": [1, 2, 3, 4, 8], "6FR04": [2, 3]}
_THEMES = ["famille", "education", "travail", "musique", "medias", "festivals", "immigration-positive", "integration", "extreme-droite",
           "france-occupee", "vichy", "resistance"]
UNIT_TOPICS = {"6FR02": _THEMES, "6FR04": ["trans-fr"]}
KW_ONLY = {"6FR02", "6FR04"}
REPLACE_KW = {"trans-fr": [(r"translate the following passage into french|traduisez", 20)]}
PART_MIN = 12       # a reading text belongs to a theme only when several of its words point there
