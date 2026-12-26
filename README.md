# Quantum Mechanics (Non-relativistic Theory)

Landau & Lifshitz · Course of Theoretical Physics · Volume 3 · Third Edition

[閱讀重排本](main.pdf) · [逐頁對照](compare.html) · [校對紀錄與原版疑點](PROOFREADING.md)

原稿共 694 張掃描頁，A4 雙面重排本共 565 頁。含出版頁、目錄、四篇序言、符號表、18 章 152 節、187 組習題與解答、數學附錄 a–f 及索引。目錄與書籤依新版定位，索引保留原版頁碼，點數字可跳到原頁對應的文字起點。

## 編譯

在專案根目錄執行下列命令即可產生全書。使用 Tectonic 0.17.0 驗證，首次編譯可能需要下載 TeX 套件與字型。編譯不依賴掃描檔、Python、預製封面或圖檔。

~~~sh
tectonic main.tex
~~~

用 Python 3 可單獨編譯各章。第 19 個編譯單元是數學附錄。輸出位於 build/，保留全書的章、節、圖、表編號，頁碼由 1 起算。

~~~sh
python3 tools/chapter.py 1
python3 tools/chapter.py 18
python3 tools/chapter.py 19
~~~

- 主檔 [main.tex](main.tex) 透過 \include{cover} 載入 [封面](cover.tex)，次頁無文字或頁碼。卷首使用 publication.tex、preface.tex 與 notation.tex，目錄由 LaTeX 生成。
- 正文依序使用 chapter1.tex 至 chapter18.tex，接 [附錄](appendix.tex) 和 [索引](index.tex)。原稿每頁均有對照紀錄。正文與附錄的 % Source PDF 註解指出掃描序號，\origpage 放置原書頁碼錨點。
- [figures/](figures/) 每圖一檔，透過 \input 載入。57 幅編號圖、8 幅非編號圖、2 個出版標誌皆為 TikZ。顏色與線型集中在主檔及 diagram-styles.tex。數值曲線的座標已寫入圖檔。若需重新取樣，tools/curves.py 會改寫圖 49、55，tools/thomas_fermi.py 將圖 23 曲線與切線的 TikZ 指令輸出至終端，兩者需要 NumPy、SciPy。
- 微分符號 \dd 使用正體 d，長度和偶極矩等變數 d 保持斜體。向量微分使用 ∇ 系列記法。註腳改用連續數字，部分寬表調整欄列方向，保留資料關係。

## 逐頁核對

用瀏覽器直接開啟 [compare.html](compare.html)。左右方向鍵切換掃描序號，右側可獨立翻頁。可選節、圖或表，也能輸入 148.22 或 b.6 查式號。局部式號重複時可再選掃描頁。原稿與重排本斷頁不同，頁面範圍涵蓋跨頁內容和浮動圖表。頁序均從 PDF 第一張起算。

| 對照表 | 查閱內容 |
| --- | --- |
| [pages.tsv](proof/pages.tsv) | 掃描序號、原頁碼、新版起訖頁與原始碼行號 |
| [chapters.tsv](proof/chapters.tsv) | 章節及頁面範圍、各章獨立編譯頁數 |
| [sections.tsv](proof/sections.tsv) | 節標題與所在位置 |
| [equations.tsv](proof/equations.tsv) | 1,508 個帶節號的式號、156 個局部式號 |
| [figures.tsv](proof/figures.tsv) | 67 個 TikZ 圖檔、父檔和頁序 |
| [tables.tsv](proof/tables.tsv) | 11 張編號表與續表位置 |

原始碼壓縮檔收錄所有編譯來源、對照表、校對紀錄、檢查工具與網頁。兩份 PDF 和對照用 PNG 另存於專案。若只解壓原始碼，先編譯，再將原稿 Quantum-Mechanic-Non-Relativistic-Theory.pdf 放在專案根目錄，即可執行下面的工具。驗證程式只需重排本，轉圖程式會重建 proof/old 與 proof/new。

~~~sh
python3 -m pip install pymupdf
python3 tools/verify.py
python3 tools/render.py
~~~

對照表以交付版本的分頁和原始碼行號為準。修改版面後如有頁序移動，須同步更新對照表與網頁。校記標示原版疑點及辨讀限制，圖 24 的點位按掃描圖估讀。
