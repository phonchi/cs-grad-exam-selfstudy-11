"""產生 data/papers/{ncku,nycu,nthu}.json（十一校複本新增的三校）。重跑會覆寫；sha256 依磁碟現況計算。"""
import json, hashlib
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
def sha(p): return hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
def pages(p):
    import subprocess
    out = subprocess.run(["pdfinfo", str(ROOT / p)], capture_output=True, text=True).stdout
    return int(next(l.split()[-1] for l in out.splitlines() if l.startswith("Pages")))

NCKU_SEQ = {115: (1, 2, 3), 114: (1, 2, 3), 113: (1, 2, 3), 112: (1, 2, 3), 111: (1, 2, 3),
            110: (1, 4, 5), 109: (2, 4, 3), 108: (2, 3, 5), 107: (1, 3, 6), 106: (1, 3, 5)}
NCKU_SUBJ = [("co_os", "co_sys", "計算機組織與系統", ["co", "os"]),
             ("ds_prog", "prog", "程式設計", ["ds", "prog"]),
             ("dm_la", "cmath", "計算機數學", ["la", "dm"])]
NCKU_GROUP = {106: "電機資訊學院資訊聯招（資工、醫資共卷）", 107: "電機資訊學院資訊聯招（資工、醫資、製造所丙組共卷）"}
ncku = []
for y, seq in sorted(NCKU_SEQ.items(), reverse=True):
    for (code, fn, raw, subj), n in zip(NCKU_SUBJ, seq):
        lp = f"raw/ncku/{y}/{fn}.pdf"
        note = "官方圖書館考古題系統，靜態 PDF、免登入。掃描檔無文字層。"
        if code == "ds_prog": note += "Part I 資料結構 50%，其餘為程式設計題。"
        if code == "dm_la": note += "線性代數 50%＋離散數學 50%。"
        if y == 110 and code == "co_os": note += "110 科目表另有 201 人工智慧列於「資工／人工」，資工是否必考人工智慧未證實；人工智慧不在十科範圍，未收。"
        ncku.append(dict(paper_id=f"ncku-{y}-{code}", school="ncku", year=y, dept="資訊工程學系",
            group=NCKU_GROUP.get(y, "電機資訊學院資訊聯招（資工、醫資、人工智慧學程共卷）"), subject_raw=raw, subjects=subj,
            status="obtained", tier="A", public=True,
            source_url=f"https://exam.lib.ncku.edu.tw/exam/EC24_{y}_{n}.pdf",
            source_page="https://exam.lib.ncku.edu.tw/master_subject.php?department_code=EC24",
            local_path=lp, sha256=sha(lp), pages=pages(lp), text_layer=False, points_shown=True, notes=note))

NYCU_SUBJ = [("ds_algo", "ds_algo", "資料結構與演算法", ["ds", "algo"]),
             ("dm_la", "la_dm", "線性代數與離散數學", ["la", "dm"]),
             ("co_os", "co_os", "計算機系統（含作業系統及計算機組織）", ["co", "os"])]
nycu = []
for y in range(115, 105, -1):
    for code, fn, raw, subj in NYCU_SUBJ:
        lp = f"raw/nycu/{y}/{fn}.pdf"
        nycu.append(dict(paper_id=f"nycu-{y}-{code}", school="nycu", year=y, dept="資訊學院資訊聯招（資工所等共卷）",
            group="資訊聯招（各班組共用試卷，選考科目與權重不同）", subject_raw=raw, subjects=subj,
            status="obtained", tier="U", public=False,
            source_url=None, source_page="https://www.lib.nycu.edu.tw/custom?menu=120&cid=451",
            local_path=lp, sha256=sha(lp), pages=pages(lp), text_layer=False, points_shown=True,
            notes="官方不提供線上瀏覽或下載；使用者提供的掃描檔（不公開卷：網站只列考點索引，不放題目與詳解）。"))

NTHU_WB = {(106, "2101"): "20240509225146", (106, "2102"): "20240511005020", (107, "2301"): "20250516045020",
           (107, "2302"): "20240509225150", (108, "2301"): "20240509225155", (108, "2302"): "20240509225146",
           (109, "2301"): "20250326031924"}
nthu = []
def nthu_subjects(y):
    if y <= 112:
        return [("ds_algo_dm", "基礎計算機科學", ["ds", "algo", "dm"]), ("co_os", "計算機系統", ["co", "os"])]
    return [("ds_algo", "計算機科學", ["ds", "algo"]), ("co_os", "計算機系統", ["co", "os"]), ("dm_la", "計算機數學", ["dm", "la"])]
for y in range(115, 105, -1):
    for i, (code, raw, subj) in enumerate(nthu_subjects(y)):
        fcode = {106: ["2101", "2102"]}.get(y, ["2301", "2302"])[i] if y <= 109 else None
        e = dict(paper_id=f"nthu-{y}-{code}", school="nthu", year=y, dept="資訊工程學系", group="單一組",
                 subject_raw=raw, subjects=subj, source_page="https://www.lib.nthu.edu.tw/library/department/lrs/exam/eecs/cs.html")
        if fcode and (y, fcode) in NTHU_WB:
            lp = f"raw/nthu/{y}/{fcode}.pdf"; orig = f"https://www.lib.nthu.edu.tw/library/department/ref/exam/eecs/cs/{y}/{fcode}.pdf"
            e.update(status="obtained", tier="A", public=True, source_url=orig,
                     mirror_url=f"https://web.archive.org/web/{NTHU_WB[(y, fcode)]}id_/{orig}",
                     local_path=lp, sha256=sha(lp), pages=pages(lp), text_layer=False, points_shown=True,
                     notes="清大圖書館舊考古題路徑（現已下架、僅剩殘留直連），原卷連 Wayback 備份。OCR 層為亂碼，視為無文字層。")
        elif (y, code) == (110, "ds_algo_dm"):
            lp = "raw/nthu/110/yamol/exam105771.txt"
            e.update(status="obtained", tier="B", public=False, source_url=None,
                     secondary_url="https://yamol.tw/exam.php?id=105771", local_path=lp, sha256=sha(lp), pages=None,
                     text_layer=True, points_shown=True, provenance="secondary_retyped",
                     notes="官方不公開。來源為阿摩線上測驗網友重打版（含 OCR 錯字），附圖未取得（MST 圖、AVL 初始樹、absolute center 範例圖等），部分題幹截斷；"
                           "原始網頁與圖片碎片存於 raw/nthu/110/yamol/。不公開卷：網站只列考點索引。")
        else:
            e.update(status="missing", tier=None, public=False, source_url=None, local_path=None, sha256=None,
                     pages=None, text_layer=None, points_shown=None, notes="清大圖書館標「試題不公開」或尚未上架；非官方來源搜尋中。")
        nthu.append(e)
for name, rows in (("ncku", ncku), ("nycu", nycu), ("nthu", nthu)):
    json.dump(rows, open(ROOT / f"data/papers/{name}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(name, len(rows), sum(r["status"] == "obtained" for r in rows))
