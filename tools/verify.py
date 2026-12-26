#!/usr/bin/env python3
"""Check a fresh main.pdf against the sources and the original-edition concordances."""
import re
import csv
from pathlib import Path
from collections import Counter
import pymupdf as fitz

root = Path(__file__).resolve().parents[1]
def check(condition, message):
    if not condition:
        raise ValueError(message)

def load(name):
    with (root/'proof'/f'{name}.tsv').open(encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def read(name):
    return (root/name).read_text(encoding='utf-8')

def verify():
    d = fitz.open(root/'main.pdf')
    ns = d.resolve_names()
    check(len(d) == 565, 'Pagination changed. Refresh the proof tables.')
    check([p.number+1 for p in d if not p.get_contents() or not (p.get_text() or p.get_drawings())] == [2], 'Blank pages')
    check(not any(p.get_images() for p in d), 'Unexpected raster images')
    toc = d.get_toc()
    sec = [row[1:] for row in toc if row[0] == 2]
    expected = load('sections')
    check(len(sec) == len(expected) == 158, 'Sections')
    for i,(row,(title,page)) in enumerate(zip(expected,sec),1):
        check(row['title'] == title and int(row['pdf']) == page and row['section'] == (str(i) if i<=152 else chr(96+i-152)), f'Section {i}')
    links = [a for p in d for a in p.get_links()]
    check(all(0 <= a.get('page',-1) < len(d) for a in links), 'Broken PDF link')
    idx = [a['nameddest'][9:] for a in links if a.get('nameddest','').startswith('original.')]
    refs = re.findall(r'\\(?:iref\{|hyperlink\{original\.)([^}]+)\}',read('index.tex'))[1:]
    check(len(idx)==1050 and Counter(refs)==Counter(idx), 'Index referrals')
    check(read('index.tex').count(r'\entry{') == 689, 'Index entries')
    check([ns[f'original.{i}']['page']+1 for i in range(1,671)] == [int(r['anchor_pdf']) for r in load('pages')[17:687]], 'Original page anchors')
    pages = load('pages')
    check([int(x['scan']) for x in pages] == list(range(1,695)), 'Original scan order')
    check({i for x in pages for i in range(int(x['first_pdf']),int(x['last_pdf'])+1)} == set(range(1,len(d)+1)), 'Page coverage')
    for x in pages:
        check(int(x['first_pdf']) <= int(x['anchor_pdf']) <= int(x['last_pdf']), x['scan'])
    for x in load('chapters'):
        check(ns['chapter.'+x['chapter'] if x['chapter']!='19' else 'section.appendix.a']['page']+1 == int(x['first_pdf']), x['title'])
    chapters = [f'chapter{i}.tex' for i in range(1,19)] + ['appendix.tex']
    src = '\n'.join(read(f) for f in chapters)
    check(list(map(int,re.findall(r'% Source PDF (\d+)',src))) == list(range(18,688)), 'Source page order')
    check(list(map(int,re.findall(r'\\origpage\{(\d+)\}',src))) == list(range(1,671)), 'Folio order')
    check(len(re.findall(r'\\solution\b',src))==187, 'Solutions')
    check(len(re.findall(r'\\problem |\\scshape Problem\}',src))==187, 'Problems')
    tags = re.findall(r'\\tag\{([^}]+)\}',src)
    ams = sorted((int(k[4:]),v) for k,v in ns.items() if k.startswith('AMS.'))
    eq = load('equations')
    check(len(tags) == len(ams) == len(eq) == 1664, 'Equation count')
    check(len({t for t in tags if '.' in t}) == 1508, 'Numbered equations')
    lines = {name: read(name).splitlines() for name in chapters + ['publication.tex']}
    for table in (eq, load('figures')):
        for row in table:
            txt = lines[row.get('parent', row['file'])][int(row['line'])-1]
            marker = (r'\tag{'+row['tag']+'}' if 'tag' in row else r'\input{'+row['file'][:-4]+'}')
            if 'parent' in row and r'\qedgraph{' in txt:
                marker = r'\qedgraph{'+Path(row['file']).stem+'}'
            check(marker in txt, marker)
            page = pages[int(row['scan'])-1]
            check(int(page['first_pdf']) <= int(row['pdf']) <= int(page['last_pdf']), marker)
            if row['folio']:
                check(int(row['scan'])-17==int(row['folio']),marker)
    words = [p.get_text('words') for p in d]
    for tag,(_,target),row in zip(tags,ams,eq):
        j = target['page']
        y = d[j].rect.height - target['to'][1]
        check(tag == row['tag'] and j+1==int(row['pdf']),f'Tag {tag}')
        match = [w for w in words[j] if w[4]==f'({tag})' and w[2]>519 and abs(w[1]-y)<14]
        check(len(match)==1, f'Printed tag {tag} on PDF page {j+1}')
    figs = load('figures')
    files = {f.stem for f in (root/'figures').glob('*.tex')}
    names = re.findall(r'\\input\{figures/([^}]+)\}',src+read('publication.tex'))
    names += re.findall(r'\\qedgraph\{([^}]+)\}',src)
    check(len(files)==len(figs)==len(names)==67 and files==set(names), 'Figure inventory')
    for row in figs:
        name = Path(row['file']).stem
        page = int(row['pdf'])
        check(name in files and r'\begin{tikzpicture}' in read(row['file']), name)
        if name.startswith('fig'):
            check(re.search(r'Fig\.\s*'+str(int(name[3:]))+r'\b',d[page-1].get_text()), name)
        elif name.startswith('young-') or name in ('regge-contour','eq043-04'):
            check(page==ns['original.'+row['folio']]['page']+1 and d[page-1].get_drawings(),name)
        else:
            check(ns['graph.'+name]['page']+1==page, name)
    tables=load('tables')
    check(len(tables)==11, 'Table count')
    for row in tables:
        num = row['number']
        check(r'\label{tab:'+num+'}' in lines[row['file']][int(row['line'])-1],num)
        for page in range(int(row['pdf']),int(row['last_pdf'])+1):
            check(re.search(r'Table\s+'+num+r'\b', d[page-1].get_text(),re.I),f'Table {num} page {page}')
    check(read('main.tex').count(r'\include{cover}')==1 and r'\begin{tikzpicture}' in read('cover.tex'),'Cover')
    print(f'{len(d)} pages, {len(sec)} sections, {len(eq)} printed tags, {len(figs)} TikZ files, {len(links)} links including {len(idx)} index links. OK')

if __name__ == '__main__':
    verify()
