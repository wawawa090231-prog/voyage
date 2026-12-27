# 用法：python3 小單.py　→ 產生 小單版.html（改文字改這裡）
slip='''<section><div class=card>
<header><span class=tag>會議通知</span><div class=date><b>15</b><p>星期五<small>2027 年 1 月</small></p></div></header>
<h1>校務會議</h1>
<div class=info><p><span>時間</span><em>13:30</em></p><p><span>地點</span>會議室</p></div>
<div class=note>請各位老師準時出席，<br>並攜帶本學期教學進度表。</div>
<footer><span>簽收：<u></u></span><span>教務處</span></footer>
</div></section>'''
css='''@page{size:A4;margin:0}*{margin:0;padding:0;box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{width:210mm;height:296.5mm;display:grid;grid-template:1fr 1fr/1fr 1fr;font-family:"Noto Sans CJK TC","WenQuanYi Zen Hei","Microsoft JhengHei",sans-serif;color:#2f2c29;background:#fff}
section{padding:8mm;overflow:hidden}
section:nth-child(odd){border-right:1px dashed #999}section:nth-child(-n+2){border-bottom:1px dashed #999}
.card{height:100%;border:1.5px solid #aea69b;border-radius:6mm;padding:6mm;display:flex;flex-direction:column}
header{display:flex;justify-content:space-between;align-items:flex-start}
.tag{background:#c9d1c4;border-radius:20mm;padding:1.5mm 4mm;font-size:11pt}
.date{display:flex;gap:2mm;align-items:center}.date b{font-size:40pt;font-weight:400;line-height:1}.date p{font-size:11pt}small{display:block;font-size:8.5pt}
h1{font-size:21pt;margin:5mm 0 4mm}
.info{border:1px solid #c9c2b8;border-left:1.5mm solid #8397a4;border-radius:2mm;padding:3mm 4mm;font-size:13pt;line-height:1.9}
.info span{display:inline-block;width:14mm;color:#55504a}em{font-style:normal;color:#8a4033;font-weight:700}
.note{margin-top:4mm;font-size:12pt;line-height:1.7}
footer{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;font-size:11pt}
u{display:inline-block;width:28mm;border-bottom:1px solid #2f2c29;text-decoration:none}'''
open('小單版.html','w',encoding='utf-8').write(f'<!DOCTYPE html><meta charset=utf-8><title>教師小單</title><style>{css}</style>'+slip*4)
