# 用法：python3 產生.py 統整單.html 輸出資料夾（輸出含真實姓名，資料夾請放在專案外）
import re,json,html,sys,os
HERE=os.path.dirname(os.path.abspath(__file__));src,out=sys.argv[1:3];os.makedirs(out,exist_ok=True)
s=open(src,encoding='utf-8').read()
t=lambda x:html.unescape(re.sub(r'<[^>]+>','',x)).strip()
name=re.search(r'class="nm">([^<]+)<',s).group(1)
grid=re.search(r'<table class="g">(.*?)</table>',s,re.S).group(1)
dates=re.findall(r'<th>(\d+/\d+)<br><small>\((.)\)',grid)
cells={}
for tr in re.findall(r'<tr>(.*?)</tr>',grid,re.S):
    m=re.search(r'class="pc"><b>(\d)</b><small>([\d:]+)',tr)
    if not m: continue
    for i,td in enumerate(re.findall(r'<td>(.*?)</td>',tr,re.S)):
        c=re.search(r'class="(on|off)">(.*?)<br>(.*?)<em>',td)
        if c: cells[(dates[i][0],int(m[1]))]=dict(on=c[1]=='on',cls=c[2]+' '+c[3],time=m[2],note='')
slot=r'(\d+/\d+)\(.\) 第(\d)節'
used=set()
for tr in re.findall(r'<tr>(.*?)</tr>',s.split('<table class="l">')[1],re.S):
    c=[t(x) for x in re.findall(r'<td[^>]*>(.*?)</td>',tr,re.S)]
    if len(c)==3:
        d,p=re.search(slot,c[0]).groups();k=(d,int(p));cells[k]['note']=c[2];used.add(k);continue
    who=re.search(r'與 (.+?) 老師',c[3])[1];other=re.search(r'改上(.+?)）',c[3])[1]
    a=re.search(slot,c[0]);b=re.search(slot,c[2])
    kb=(b[1],int(b[2]));cells[kb]["note"]=f"改上{other}（與{who}老師對調"+("" if a else "，原課已上過")+"）";used.add(kb)
    if a and (a[1],int(a[2])) in cells:
        ka=(a[1],int(a[2]));cells[ka]['note']=f'與{who}老師對調，原 {b[1]} 第{b[2]}節';used.add(ka)
assert used==set(cells),(set(cells)^used)
days=[dict(d=d,w=w,items=[dict(p=p,**v) for (dd,p),v in sorted(cells.items()) if dd==d]) for d,w in dates]
data=dict(name=name,days=days)
on=sum(v['on'] for v in cells.values());print(len(days),'days',on,'on',len(cells)-on,'off')
open(os.path.join(out,'v.html'),'w',encoding='utf-8').write(open(os.path.join(HERE,'版型.html'),encoding='utf-8').read().replace('__DATA__',json.dumps(data,ensure_ascii=False)))
