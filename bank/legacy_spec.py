"""Old-specification papers that still test the current 9SP0 content.

The legacy Edexcel GCE Spanish (examined to 2017) had two written units: 6SP02 Understanding and Written Response
(listening, reading and writing) and 6SP04 Research, Understanding and Written Response (translation into Spanish,
a creative or discursive essay and a research-based essay).  Pearson no longer hosts the question papers; they come
from the exampaperspractice.co.uk mirror.  The listening questions cannot be used (the recordings are not
available) and are left out, as are questions on themes 9SP0 does not have.
"""
BOARD = "Edexcel"
SPEC = "9SP0"
OLD_SPEC = "Edexcel GCE Spanish (to 2017)"
LAYOUT = "edexcel"
SOURCES = [
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP02_01_rms_20110817.pdf", "6SP02", "MS", "JUN11"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP02_01_que_20110516.pdf", "6SP02", "QP", "JUN11"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP02_01_rms_20120816.pdf", "6SP02", "MS", "JUN12"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/P40291A_GCE_Spanish_6SP02_01_June_2012_WEB.pdf", "6SP02", "QP", "JUN12"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP02_01_msc_20130815.pdf", "6SP02", "MS", "JUN13"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP02_01_que_20130523_nowatermarks.pdf", "6SP02", "QP", "JUN13"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/Mark-scheme-Unit-2-6SP02-June-2014.pdf", "6SP02", "MS", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/Question-paper-Unit-2-6SP02-June-2014.pdf", "6SP02", "QP", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP02_01_msc_20150812.pdf", "6SP02", "MS", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP02_01_que_20150519.pdf", "6SP02", "QP", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP02_01_rms_20160824.pdf", "6SP02", "MS", "JUN16"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP02_01_que_20160524.pdf", "6SP02", "QP", "JUN16"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP04_01_rms_20110817.pdf", "6SP04", "MS", "JUN11"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP04_01_que_20110623.pdf", "6SP04", "QP", "JUN11"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP04_01_rms_20120816.pdf", "6SP04", "MS", "JUN12"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP04_01_que_20120612.pdf", "6SP04", "QP", "JUN12"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP04_01_msc_20130815.pdf", "6SP04", "MS", "JUN13"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP04_01_que_20130604.pdf", "6SP04", "QP", "JUN13"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/Mark-scheme-Unit-4-6SP04-June-2014.pdf", "6SP04", "MS", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/Question-paper-Unit-4-6SP04-June-2014.pdf", "6SP04", "QP", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP04_01_msc_20150812.pdf", "6SP04", "MS", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP04_01_que_20150610.pdf", "6SP04", "QP", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP04_01_rms_20160824.pdf", "6SP04", "MS", "JUN16"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6SP04_01_que_20160620.pdf", "6SP04", "QP", "JUN16"),
]
UNITS = {
    "6SP02": "Unit 2 · Understanding and Written Response",
    "6SP04": "Unit 4 · Research, Understanding and Written Response",
}
OFFSPEC = [
    r"naturaleza|medio ambiente|medioambient|reciclaj|contaminaci|cambio climático",   # environment: not a 9SP0 theme
    r"\bsalud\b|obesidad|gripe|tabaco|fumar|dieta",                                   # health and lifestyle: not a 9SP0 theme
]
QWORD = True    # 6SP04 labels its questions "Question 1"
# Each reading text ("Texto 5 ...") is printed before its question: it starts that question
HEADINGS = r"^(SECTION [A-C]\b|Texto \d+\b)"
# 6SP02: questions 1-4 are listening (the recordings are not available) and 8 is a stimulus-based article, which 9SP0
# does not set; 6SP04: questions 2-3 are free creative/discursive and research essays, which 9SP0 replaced with essays
# on set works.  What is left: the reading questions (on a 9SP0 theme) and the translations into Spanish.
DROP_Q = {"6SP02": [1, 2, 3, 4, 8], "6SP04": [2, 3]}
_THEMES = ["familia", "trabajo", "turismo", "musica", "medios", "festivales", "inmigracion-impacto", "integracion", "reaccion",
           "guerra-civil", "dictadura", "transicion"]
UNIT_TOPICS = {"6SP02": _THEMES, "6SP04": ["trans-es"]}
KW_ONLY = {"6SP02", "6SP04"}
REPLACE_KW = {"trans-es": [(r"translate the following passage into spanish|traduce", 20)]}
PART_MIN = 12       # a reading text belongs to a theme only when several of its words point there
