from config import *
import csv
rows=list(csv.DictReader(open('proof/chapters.tsv'),delimiter='\t'))
notes=[s.split('\t') for s in (root/'notes').read_text().splitlines() if s.strip()]
with open('PROOFREADING.md','w') as f:
 def line(s=''):print(s,file=f)
 line('''# Quantum Mechanics · 校對紀錄

[逐頁對照](compare.html) · [編譯與查閱](README.md) · [原稿](Quantum-Mechanic-Non-Relativistic-Theory.pdf) · [重排本](main.pdf)

## 核對方式

以提供的第三版掃描檔為底本。從影像辨識文字和公式，結合原檔文字層與另一輪文字辨識尋找漏行，再依掃描影像校訂。每章獨立用 Tectonic 編譯，比對原頁與重排版轉出的圖，針對難辨的小字、分母、負號、撇號、共軛與上下標放大查看。圖表另查標記、箭頭、切線、分組和續表。校對以辨明原版印刷內容為準，未逐式重新推導。原稿疑點及少數依上下文辨讀的字形列於下方，掃描品質所限，仍可能有辨識錯誤。

- 原稿共 694 張，重排 565 頁。卷首重排目錄，第 2 頁另留白。原書正文頁碼 1–670 對應掃描序號 18–687，索引 671–677 對應 688–694。下方各章校記採用原書印刷頁碼，圖表段落則用圖號和表號。點範圍可開啟該組首張原稿。
- 全書與 19 個獨立編譯單元的紀錄均無溢出、缺字或排版警告。1,508 個帶節號的式號含 70 個附錄式號，另有 156 個局部式號。逐項查驗 1,664 個標籤在成品印出的字樣與頁面，並核查 187 組習題及解答、689 筆索引主副條目和 1,769 個 PDF 內部連結的目的地。
- 圖數含正文與附錄的 57 幅編號圖及 8 幅未編號插圖，另有 2 個出版標誌。封面另檔。原稿沒有數值資料的示意曲線依圖形和正文重繪，圖 24 的離散點由原圖估讀。

## 編譯結果

| 章 | 節 | 原稿掃描序號 | 新版 PDF 頁序 | 式號含局部編號 | 圖 | 習題 |
| --- | --- | --- | --- | --- | --- | --- |''')
 roman='I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII 附錄'.split()
 for n,r in zip(roman,rows):
  line(('| ['+n+'](compare.html#{first_scan}) | {first_section}–{last_section} | {first_scan}–{last_scan} | {first_pdf}–{last_pdf} | {tags} | {figures} | {solutions} |').format(**r))
 line('\n## 各章核對重點與原印疑點')
 for n in ['卷首','插圖','表']+roman+['索引']:
  line('\n### '+n+'\n')
  for k,p,t in notes:
   if k!=n:continue
   i=int(re.search(r'\d+',p)[0])
   v=1 if n=='卷首' else figpages[i-1] if n=='插圖' else {1:272,7:396,9:456}[i] if n=='表' else i+17
   line('- [**'+p+'**](compare.html#'+str(v)+')　'+t.strip())
