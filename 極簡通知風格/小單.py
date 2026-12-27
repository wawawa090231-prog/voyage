# 用法：python3 小單.py　→ 產生 小單版.html（改文字改這裡）
slip='''<section><div class=card>
<header><span class=tag>代課通知</span><div class=date><b>15</b><p>星期五<small>2027 年 1 月</small></p></div></header>
<h1>陳○○ 老師</h1><div class=sub>請協助代課</div>
<div class=info><p><span>班級</span>七年一班</p><p><span>科目</span>國文</p><p><span>節次</span><em>第 3 節</em></p><p><span>時間</span>10:10–10:55</p></div>
<div class=swap><div class=old><small>原任課</small><b>王○○<i></i></b></div><div class=arrow>→</div><div class=new><small>代課</small><b>陳○○</b></div></div>
<div class=note>事由：公假</div>
<footer><span>教務處教學組</span></footer>
</div></section>'''
css='''@page{size:A4;margin:0}*{margin:0;padding:0;box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{width:210mm;height:296.5mm;display:grid;grid-template:1fr 1fr/1fr 1fr;font-family:"Noto Sans CJK TC","WenQuanYi Zen Hei","Microsoft JhengHei",sans-serif;color:#2f2c29;background:#fff}
section{padding:8mm;overflow:hidden}
section:nth-child(odd){border-right:1px dashed #999}section:nth-child(-n+2){border-bottom:1px dashed #999}
.card{height:100%;border:1.5px solid #aea69b;border-radius:6mm;padding:6mm;display:flex;flex-direction:column}
header{display:flex;justify-content:space-between;align-items:flex-start}
.tag{background:#c9d1c4;border-radius:20mm;padding:1.5mm 4mm;font-size:11pt}
.date{display:flex;gap:2mm;align-items:center}.date b{font-size:40pt;font-weight:400;line-height:1}.date p{font-size:11pt}small{display:block;font-size:8.5pt}
h1{font-size:21pt;margin-top:4mm}.sub{font-size:12pt;margin-bottom:3mm}
.swap{display:flex;align-items:center;gap:3mm;margin-top:3mm;text-align:center}
.swap>div:not(.arrow){flex:1;border:1px solid #c9c2b8;border-radius:2mm;padding:1.5mm}
.swap b{font-size:14pt;font-weight:500;position:relative;display:inline-block}.swap .new{background:#eaded9}.arrow{font-size:16pt;color:#8397a4}
.old i{position:absolute;left:0;top:52%;height:2px;background:#8a4033;width:100%}
.info{border:1px solid #c9c2b8;border-left:1.5mm solid #8397a4;border-radius:2mm;padding:3mm 4mm;font-size:13pt;line-height:1.65}
.info span{display:inline-block;width:14mm;color:#55504a}em{font-style:normal;color:#8a4033;font-weight:700}
.note{margin-top:3mm;font-size:12pt;line-height:1.7}
footer{margin-top:auto;display:flex;justify-content:flex-end;font-size:11pt}
u{display:inline-block;width:28mm;border-bottom:1px solid #2f2c29;text-decoration:none}'''
open('小單版.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset=utf-8><title>調代課小單</title><style>{css}</style>'+slip*4)

# 動畫版（單張）
js="""<script>
const $=q=>document.querySelector(q),c=x=>Math.min(1,Math.max(0,x)),ease=x=>1-Math.pow(1-c(x),3),back=x=>{x=c(x)-1;return 1+2.7*x*x*x+1.7*x*x}
function show(e,p,x=0,y=14){e.style.opacity=ease(p);e.style.transform=`translate(${(1-ease(p))*x}px,${(1-ease(p))*y}px)`}
window.seek=t=>{
 if(t<0.5)t=99
 const k=ease(t<99?(t-0.5)/0.5:1);show($('.card'),k,0,24)
 const g=$('.tag');g.style.opacity=c((t-0.9)/0.15);g.style.transform=`scale(${0.6+0.4*back((t-0.9)/0.5)})`
 const d=c((t-1.2)/0.8);$('.date b').textContent=Math.round(11+4*ease(d));show($('.date'),(t-1.2)/0.3,0,0)
 show($('h1'),(t-2)/0.4);show($('.sub'),(t-2.3)/0.4)
 show($('.info'),(t-2.7)/0.3,0,0);document.querySelectorAll('.info p').forEach((p,i)=>show(p,(t-2.9-i*0.25)/0.4,-20,0))
 show($('.old'),(t-4.1)/0.3);$('.old i').style.width=ease((t-4.7)/0.4)*100+'%'
 show($('.arrow'),(t-5.1)/0.3,-20,0);show($('.new'),(t-5.4)/0.4,-30,0)
 $('.new b').style.transform=`scale(${1+0.2*Math.sin(Math.PI*c((t-6)/0.6))})`
 show($('.note'),(t-6.4)/0.4);show($('footer'),(t-6.7)/0.4)
}
</script>"""
one='''body{width:105mm;height:148mm;grid-template:1fr/1fr;background:#d8d3cc}section{border:0!important;padding:6mm}
.card{border:0;background:linear-gradient(145deg,#e8e3dc,#dcd6ce);box-shadow:-8px -8px 18px #f6f3ee,10px 11px 22px #aea69b}
.tag{background:#a7b3a0;box-shadow:-3px -3px 7px #f6f3ee,4px 4px 9px #b4ada2}
.info,.swap .old{border:0;background:#ddd7cf;box-shadow:inset 3px 3px 7px #bdb6ac,inset -3px -3px 7px #f6f3ee;border-radius:4mm}
.info{border-left:1.5mm solid #8397a4}.swap b{display:inline-block}
.swap .new{border:0;background:#d9c1b9;border-radius:4mm;box-shadow:-3px -3px 7px #f6f3ee,4px 5px 10px #aea69b}'''
open('調代課動畫.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset=utf-8><title>調代課通知</title><style>{css}{one}</style>'+slip+js)
