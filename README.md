# 資工所考古題衝刺站

整理 11 校資工所一般考試主組 106–115 學年的筆試考古題，涵蓋六科：資料結構、演算法、計算機組織、作業系統、離散數學、線性代數，另含程式設計、計算機網路、資訊安全、機率等加考科目。學校為臺大、清大、陽明交大、成大、臺師大、中央、政大、中興、中正、中山、北科。內容包括考點出現率、各校考試攻略、準備方向、概念卡、180 題改寫代表題詳解，以及互動模擬器。

- 陽明交大試卷屬不公開卷：網站只列考點統計，不收錄題目文字、原卷或自測題。清大目前只取得圖書館公開的 106–109 學年部分試卷。

- 網站：直接開啟 `index.html`，或瀏覽本 repo 的 GitHub Pages。
- 名詞對照表（`content/glossary/`）改過後，先執行 `python3 tools/glossary_counts.py` 更新卷數，再重建。
- 網路與資安有 16 題代表題是手動選的，重跑 `tools/select_reps.py` 會洗掉，跑之前先備份 `data/solutions/selection.json`。
- 原始試卷不收錄在本 repo；各題出處連到學校公開的原始網址。中興大學的官方資料庫須先選系所與學年，無法直連單一考卷，改連查詢頁並列出選單步驟；臺師大另附 Internet Archive 備份連結（只收錄與原卷 sha256 相同的快照）。題目經過改寫，詳解為自行撰寫，並經多個模型交叉驗算。
- 重建：`python3 tools/fetch/merge_papers.py && python3 tools/analyze.py && python3 tools/build_site.py && python3 tools/validate.py`
- 統計方法與限制：見 `sources.html`。
