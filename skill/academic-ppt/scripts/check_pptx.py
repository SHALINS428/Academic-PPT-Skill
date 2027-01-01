"""Read-only, dependency-free review of explicit slide content and presentation order."""
import argparse
import json
import posixpath as path
import re
import sys
import zipfile
from collections import Counter
from urllib.parse import unquote
from xml.etree import ElementTree as ET

def local(e):
    return e.tag.split('}')[-1]

def text(e):
    return ''.join(t.text or '' for t in e.findall('.//{*}t')).strip()

def links(z, name):
    rel = path.join(path.dirname(name), '_rels', path.basename(name) + '.rels')
    if rel not in z.namelist():
        return {}
    return {r.get('Id'): path.normpath(path.join(path.dirname(name),
            unquote(r.get('Target')))).lstrip('/')
            for r in ET.fromstring(z.read(rel)) if r.get('TargetMode') != 'External'}

def rgb(node):
    if node is None:
        return ''
    return node.get('val', '').upper()

def bounds(s):
    xf = s.find('./{*}spPr/{*}xfrm')
    if xf is None:
        xf = s.find('./{*}xfrm')
    if xf is None or int(xf.get('rot', 0)) % 21600000:
        return None
    off, ext = xf.find('{*}off'), xf.find('{*}ext')
    if off is None or ext is None:
        return None
    return tuple(int(o.get(k, 0)) for o, k in [(off,'x'), (off,'y'), (ext,'cx'), (ext,'cy')])

def has_notes(z, slide):
    target = next((p for p in links(z, slide).values() if '/notesSlides/' in p), None)
    if not target:
        return False
    for s in ET.fromstring(z.read(target)).findall('.//{*}sp'):
        ph = s.find('.//{*}ph')
        if (ph is None or ph.get('type') in ('body', 'obj')) and text(s):
            return True
    return False

def inspect(z, name, index, count, W, H):
    slide = ET.fromstring(z.read(name))
    tree = slide.find('./{*}cSld/{*}spTree')
    if tree is None:
        raise ValueError('找不到幻灯片对象树')
    issues = []
    fonts, colors = Counter(), Counter()
    def flag(code, detail=''):
        issues.append({'check':code, 'object':detail})
    ids = {v.get('id') for v in tree.findall('.//{*}cNvPr')}
    for target in sorted({v.get('spid','') for v in slide.findall('.//{*}timing//{*}spTgt')} - ids):
        flag('动画引用不存在的对象', target)
    clicks = sum(e.get('nodeType') == 'clickEffect' for e in slide.findall('.//{*}cTn'))
    effects = Counter(e.get('filter','?') for e in slide.findall('.//{*}animEffect'))
    notes = has_notes(z,name)
    if not notes:
        flag('未发现有效备注')
    if 1 < index < count and not clicks:
        flag('未发现单击动画，核对是否单一内容页')
    if set(effects) - {'fade'}:
        flag('含非淡入效果', ', '.join(sorted(set(effects)-{'fade'})))
    bg = rgb(slide.find('./{*}cSld/{*}bg/{*}bgPr/{*}solidFill/{*}srgbClr')) or 'FFFFFF'
    layers, pages, strips = [], [], []
    for s in tree.iter():
        if local(s) not in ('sp','pic','graphicFrame','cxnSp'):
            continue
        nv = s.find('.//{*}cNvPr')
        label = text(s)[:26] or (nv.get('name','') if nv is not None else '')
        geom = s.find('./{*}spPr/{*}prstGeom')
        kind = geom.get('prst','') if geom is not None else ''
        fill = rgb(s.find('./{*}spPr/{*}solidFill/{*}srgbClr'))
        solid = s.find('./{*}spPr/{*}solidFill') is not None
        if kind.startswith('round') or kind == 'snipRoundRect':
            flag('圆角形状',label)
        value = text(s)
        if re.fullmatch(r'\d{1,3}', value) and solid:
            flag('纯数字对象带底色',label)
        run_colors = Counter()
        for r in s.findall('.//{*}r'):
            if not text(r):
                continue
            color = rgb(r.find('./{*}rPr/{*}solidFill/{*}srgbClr'))
            if color:
                run_colors[color] += 1
            for key in ('ea','latin'):
                face = r.find('./{*}rPr/{*}'+key)
                if face is not None:
                    fonts[face.get('typeface','?')] += 1
        colors.update(run_colors)
        extra = set(run_colors) - {'000000','FFFFFF','1B3E6F','B03A2E'}
        if extra:
            flag('复核额外文字颜色', label+' '+','.join(sorted(extra)))
        # Group coordinates are local. Do not compare them with slide dimensions.
        if s not in tree:
            continue
        box = bounds(s)
        if box is None:
            continue
        x,y,w,h = box
        if x < -0.002*W or y < -0.002*H or x+w > 1.002*W or y+h > 1.002*H:
            flag('可能超出画布',label)
        if x+w/2 > .78*W and y+h/2 > .9*H:
            match = re.fullmatch(r'(\d+)(?:\s*/\s*(\d+))?', value)
            if match:
                pages.append(match.groups())
        if y >= H*.938 and 0 < h <= H*.032 and w >= W*.05 and (solid or kind=='line'):
            strips.append((w,label))
        if 'FFFFFF' in run_colors and local(s)=='sp':
            under = next((c for a,b,u,v,c in reversed(layers)
                          if a <= x+w/2 <= a+u and b <= y+h/2 <= b+v),bg)
            if (fill if solid else under) in ('FFFFFF','EDF3FB','FBEEEC'):
                flag('浅底白字风险',label)
        if kind=='rect' and solid:
            layers.append((x,y,w,h,fill))
        elif local(s)=='pic':
            layers.append((x,y,w,h,'image'))
    if sum(w for w,_ in strips) >= .4*W:
        flag('疑似页底进度条',str(len(strips))+' 段')
    if not pages:
        flag('右下角未识别页码，检查母版')
    elif len(pages)>1 or any(int(p)!=index or (n and int(n)!=count) for p,n in pages):
        flag('页码与放映顺序不符或重复', str(pages))
    elif pages[0][0] != f'{index:02d}':
        flag('页码未使用两位编号',pages[0][0])
    return dict(page=index, part=name, notes=notes, clicks=clicks,
                effects=effects, fonts=fonts, colors=colors, issues=issues)

def audit(filename):
    with zipfile.ZipFile(filename) as z:
        source='ppt/presentation.xml'
        pres=ET.fromstring(z.read(source))
        size=pres.find('{*}sldSz')
        if size is None:
            raise ValueError('缺少幻灯片尺寸')
        W,H=int(size.get('cx')),int(size.get('cy'))
        rel=links(z,source)
        order=[rel[next(v for k,v in s.attrib.items() if k.endswith('}id'))]
               for s in pres.findall('./{*}sldIdLst/{*}sldId')]
        if not order:
            raise ValueError('空演示文稿')
        return [inspect(z,name,i,len(order),W,H) for i,name in enumerate(order,1)]

def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8',errors='replace')
    parser=argparse.ArgumentParser(description='只读检查 PPTX 的页面、备注、样式和动画')
    parser.add_argument('pptx')
    parser.add_argument('--json',action='store_true')
    args=parser.parse_args()
    try:
        pages=audit(args.pptx)
    except (OSError,zipfile.BadZipFile,ET.ParseError,KeyError,ValueError,TypeError,StopIteration,RuntimeError) as e:
        print('无法检查文件：'+str(e),file=sys.stderr)
        return 2
    total=sum(len(p['issues']) for p in pages)
    if args.json:
        print(json.dumps({'pages':pages,'review_count':total},ensure_ascii=False,indent=2))
    else:
        print(f"{len(pages)} 页，{sum(p['notes'] for p in pages)} 页有备注，"
              f"{sum(p['clicks']>0 for p in pages)} 页有单击动画，{total} 项待复核")
        for key,title in [('fonts','显式字体'),('colors','显式文字颜色')]:
            print(title,'、'.join(sorted({k for p in pages for k in p[key]})) or '未指定')
        for p in pages:
            for issue in p['issues']:
                print(f"第 {p['page']:02d} 页  {issue['check']}  {issue['object']}")
    return int(total>0)

if __name__=='__main__':
    sys.exit(main())
