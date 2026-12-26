from pathlib import Path
q=Path('tmp/pdfs')
p=Path('tools/verify.py')
s=p.read_text().replace('316','565').replace('== 91','== 158').replace("int(row['section']) == i","row['section'] == (str(i) if i<=152 else chr(96+i-152))").replace('==294','==1050').replace('== 216','== 689').replace('1,385','1,671').replace('10:394','17:687').replace('1,398','1,695').replace("ns['chapter.'+x['chapter']]","ns['chapter.'+x['chapter'] if x['chapter']!='19' else 'section.appendix.a']").replace('range(1,10)]',"range(1,19)] + ['appendix.tex']").replace('11,395','18,688').replace('==39','==187').replace('1229','1664').replace('1193','1508').replace('])-10==','])-17==').replace('==83','==67')
s=s.replace("        else:\n            check(ns['graph.'+name]", """        elif name.startswith('young-') or name in ('regge-contour','eq043-04'):
            check(page==ns['original.'+row['folio']]['page']+1 and d[page-1].get_drawings(),name)
        else:
            check(ns['graph.'+name]""")
s=s.replace("    print(f'{len(d)} pages",r'''    tables=load('tables')
    check(len(tables)==11, 'Table count')
    for row in tables:
        num = row['number']
        check(r'\label{tab:'+num+'}' in lines[row['file']][int(row['line'])-1],num)
        for page in range(int(row['pdf']),int(row['last_pdf'])+1):
            check(re.search(r'Table\s+'+num+r'\b', d[page-1].get_text(),re.I),f'Table {num} page {page}')
    check(read('main.tex').count(r'\include{cover}')==1 and r'\begin{tikzpicture}' in read('cover.tex'),'Cover')
    print(f'{len(d)} pages''')
p.write_text(s)
p=q/'compare.tpl';s=p.read_text().replace('Statistical Physics, Part 2','Quantum Mechanics · Vol. 3').replace('式 90.4','式 148.22').replace('選擇插圖','選擇圖表').replace('原稿留白，對應正文結尾','原稿留白說明').replace("if(n===394)hit('索引',314);","if(n===687)hit('索引',558);")
s=s[:s.index('const chapters=')]+"""const chapters=[[1,'封面'],[2,'出版資料'],[6,'目錄'],[11,'留白'],[12,'序言'],[16,'符號表'],[17,'留白'],...data.sections,[687,'索引前留白'],[688,'索引']];
"""+s[s.index('for(const [v,label]'):]
p.write_text(s)
p=q/'viewer.py';s=p.read_text().replace('row[:9]','row[:11]').replace("q=Path", """for num,start,end,pdf,last,_,_,_ in read('tables'):
 for i in range(int(end)-int(start)+1):
  data['figures'].append(['Table '+num+(' (cont.)' if i else ''),int(start)+i,'',int(pdf)+i])
q=Path""")
p.write_text(s)
p=q/'preview.swift';s=p.read_text().replace('355/283','669/543').replace('jump(397)','jump(694)').replace('jump(394)','jump(687)').replace('90.4','148.22')
p.write_text(s)
