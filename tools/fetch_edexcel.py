"""Download every public Pearson Edexcel A level French (9FR0) question paper, mark scheme and examiners' report into
official-papers/ (June 2018 to June 2025, October 2020 and November 2021; June 2026 is behind Pearson's secure login).

Papers: 01 Listening, reading and translation (80 marks, 2 h); 02 Written response to works and translation (120 marks, 2 h 40);
03 Speaking (72 marks, 21-23 min; stimulus cards are confidential except the June 2019 and June 2022 booklets).
The Paper 1 listening recordings are large MP3s: they are linked on Pearson's site (manifest "audio") rather than copied.
Clean names: EDX-9FR0-{01|02|03}-{QP|MS|ER|TR|CB|TB}-{SERIES}.pdf
Usage: python tools/fetch_edexcel.py
"""
import os, re, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "official-papers")
B1 = "https://qualifications.pearson.com/content/dam/pdf/A-Level/French/2016/Exam-materials/"
B2 = "https://qualifications.pearson.com/content/dam/pdf/A%20Level/French/2016/exam-materials/"
UA = {"User-Agent": "Mozilla/5.0"}
# (file, clean name)
FILES = [
    ("9fr0-01-que-20250607", "01-QP-JUN25"), ("9fr0-02-que-20250617", "02-QP-JUN25"), ("9fr0-01-rms-20250814", "01-MS-JUN25"),
    ("9fr0-02-rms-20250814", "02-MS-JUN25"), ("9fr0-03-rms-20250814", "03-MS-JUN25"), ("9fr0-01-pef-20250814", "01-ER-JUN25"),
    ("9fr0-02-pef-20250814", "02-ER-JUN25"), ("9fr0-03-pef-20250814", "03-ER-JUN25"),
    ("9fr0-01-que-20240611", "01-QP-JUN24"), ("9fr0-02-que-20240620", "02-QP-JUN24"), ("9fr0-01-rms-20240815", "01-MS-JUN24"),
    ("9fr0-02-rms-20240815", "02-MS-JUN24"), ("9fr0-03-rms-20240815", "03-MS-JUN24"), ("9fr0-01-pef-20240815", "01-ER-JUN24"),
    ("9fr0-02-pef-20240815", "02-ER-JUN24"), ("9fr0-03-pef-20240815", "03-ER-JUN24"),
    ("9fr0-01-que-20230613", "01-QP-JUN23"), ("9fr0-02-que-20230620", "02-QP-JUN23"), ("9fr0-01-rms-20230817", "01-MS-JUN23"),
    ("9fr0-02-rms-20230817", "02-MS-JUN23"), ("9fr0-03-rms-20230817", "03-MS-JUN23"), ("9fr0-01-pef-20230817", "01-ER-JUN23"),
    ("9fr0-02-pef-20230817", "02-ER-JUN23"), ("9fr0-03-pef-20230817", "03-ER-JUN23"),
    ("9fr0-01-que-20220627", "01-QP-JUN22"), ("9fr0-02-que-20220627", "02-QP-JUN22"), ("9fr0-01-rms-20220818", "01-MS-JUN22"),
    ("9fr0-02-rms-20220818", "02-MS-JUN22"), ("9fr0-03-rms-20220818", "03-MS-JUN22"), ("9fr0-01-pef-20220818", "01-ER-JUN22"),
    ("9fr0-02-pef-20220818", "02-ER-JUN22"), ("9fr0-03-pef-20220818", "03-ER-JUN22"),
    ("B2:9fr0-03-teacher-examiner-booklet-june-2022", "03-TB-JUN22"), ("B2:9fr0-03-candidate-booklet-june-2022", "03-CB-JUN22"),
    ("9FR0_01_que_20211016", "01-QP-NOV21"), ("9FR0_02_que_20211022", "02-QP-NOV21"), ("9FR0_01_rms_20211216", "01-MS-NOV21"),
    ("9FR0_02_rms_20211216", "02-MS-NOV21"), ("9FR0_01_pef_20211216", "01-ER-NOV21"), ("9FR0_02_pef_20211216", "02-ER-NOV21"),
    ("9FR0_01_que_20201017", "01-QP-OCT20"), ("9FR0_02_que_20201023", "02-QP-OCT20"), ("9FR0_01_msc_20201217", "01-MS-OCT20"),
    ("9FR0_02_msc_20201217", "02-MS-OCT20"), ("9FR0_01_pef_20201217", "01-ER-OCT20"), ("9FR0_02_pef_20201217", "02-ER-OCT20"),
    ("9FR0_01_que_20190614", "01-QP-JUN19"), ("9FR0_02_que_20190620", "02-QP-JUN19"), ("9FR0_01_rms_20190815", "01-MS-JUN19"),
    ("9FR0_02_rms_20190815", "02-MS-JUN19"), ("9FR0-03-june-2019-indicative-content", "03-MS-JUN19"),
    ("9FR0_01_transcript_20190815", "01-TR-JUN19"), ("9FR0_01_pef_20190815", "01-ER-JUN19"), ("9FR0_02_pef_20190815", "02-ER-JUN19"),
    ("9FR0_03_pef_20190815", "03-ER-JUN19"),
    ("9FR0_03_que_20190822%20Speaking%20Teacher%20or%20Examiner%20Booklet", "03-TB-JUN19"),
    ("9FR0_03_que_20190822%20Speaking%20Candidate%20Booklet", "03-CB-JUN19"),
    ("9FR0_01_que_20180620", "01-QP-JUN18"), ("9FR0_02_que_20180621", "02-QP-JUN18"), ("9FR0_01_rms_20180815", "01-MS-JUN18"),
    ("9FR0_02_rms_20180815", "02-MS-JUN18"), ("9FR0_3A_rms_20180815", "03-MS-JUN18"), ("9FR0_01_pef_20180815", "01-ER-JUN18"),
    ("9FR0_02_pef_20180815", "02-ER-JUN18"), ("9FR0_3A_pef_20180815", "03-ER-JUN18"),
    ("B2:Question-Paper-A-Level-Unit-3-9FR003-June-2018-CV", "03-CB-JUN18"), ("B2:Question-Paper-A-Level-Unit-3-9FR003-June-2018-TV", "03-TB-JUN18"),
    ("B2:9FR0-01-Transcript-A-Level", "01-TR-JUN18"),
]
AUDIO = {"JUN25": "9fr0-01-recording-2506.mp3", "JUN24": "9fr0-01-recording-2406.mp3", "JUN23": "9fr0-01-recording-2306.mp3", "JUN22": "9fr0-01-recording-tracked-2206.zip",
         "NOV21": "9FR0_01_Recording_2111.mp3", "OCT20": "9FR0_01_recording_20201217.mp3", "JUN18": "B2:9FR0_01_aud_1806.mp3"}
# June 2022 has only the zipped tracked recording; it is linked as a zip.
ZIPAUDIO = {"JUN22": "9fr0-01-recording-tracked-2206.zip"}


def url_of(f):
    return (B2 + f[3:] if f.startswith("B2:") else B1 + f) + ".pdf"


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = [{"name": f"EDX-9FR0-{c}.pdf", "url": url_of(f)} for f, c in FILES]
    for r in rows:
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 10000:
            continue
        try:
            data = get(r["url"])
        except Exception as e:
            print("  ! failed:", r["name"], e)
            continue
        if not data.startswith(b"%PDF"):
            print("  ! not a PDF:", r["name"])
            continue
        open(path, "wb").write(data)
        print(f"  {r['name']:30s} {len(data) // 1024:6d} KB")
    json.dump({"files": rows, "audio": {**{s: (B2 + a[3:] if a.startswith("B2:") else B1 + a) for s, a in AUDIO.items()}, **{s: B1 + a for s, a in ZIPAUDIO.items()}}}, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
