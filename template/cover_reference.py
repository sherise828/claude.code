import base64,io
from PIL import Image
from playwright.sync_api import sync_playwright
def bg(n):
    b=io.BytesIO();Image.open(f'plates/{n}.png').convert('RGB').save(b,'JPEG',quality=92);return base64.b64encode(b.getvalue()).decode()
css="""<meta charset=utf-8><style>*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:'Noto Serif CJK SC';color:#fff;background:url(data:image/jpeg;base64,%s) center/cover;text-shadow:0 3px 18px rgba(0,0,0,.55)}
.w{position:absolute;inset:0;padding:72px 76px}.tag{font-size:34px;font-weight:700;color:#ffd978;letter-spacing:3px}h1{font-size:%dpx;font-weight:900;line-height:1.28;margin-top:40px;white-space:nowrap}h1 span{color:#ffd24a}.sub{font-size:38px;font-weight:700;line-height:1.6;margin-top:36px}.en{font-size:26px;line-height:1.5;margin-top:18px;max-width:900px;opacity:.9}
.bt{position:absolute;left:0;right:0;bottom:0;padding:130px 76px 48px;background:linear-gradient(transparent,rgba(0,0,0,.9) 55%%)}.src{font-size:22px;opacity:.8;margin-bottom:18px}.ft{display:flex;justify-content:space-between;font-size:30px;font-weight:900;border-top:2px solid rgba(255,255,255,.7);padding-top:24px}</style>
<div class=w><div class=tag>%s</div><h1>%s</h1><div class=sub>%s</div><div class=en>%s</div></div><div class=bt><div class=src>%s ・ 背景为示意图</div><div class=ft><span>XIN Property</span><span>WhatsApp 019-985 6139</span></div></div>"""
items=[('city',112,'BUKIT JALIL ・ 昌明城市','批了发展令<br>不代表<br><span>一路绿灯</span>','国会公账会促 DBKL 停发发展令<br>市长：暂时不批新的发展申请','PAC urged DBKL to stop issuing development orders. The mayor says no further approvals for now.','资料来源：The Star，2026年12月5日'),
('shop',140,'商铺观察 ・ OUG','谁说老板<br><span>不买店了？</span>','RM930万起的五层店屋<br>发展商称认购率达50%','WCT reports 50% take-up for WCity VOUG Shoppes.','资料来源：EdgeProp'),
('industrial',118,'土地 ・ 地主必看','KL河边黄金地<br><span>也会退回政府</span>','59块 River of Life 地段归还政府<br>首相：规定条件没达到','59 River of Life plots revert to the government after conditions were not met.','资料来源：EdgeProp')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for n,s,*t in items:
        g.set_content(css%(bg(n),s,*t));g.evaluate('document.fonts.ready');g.screenshot(path=f'xin_{n}.jpg',type='jpeg',quality=92)
    b.close()
s=Image.new('RGB',(1640,675),'white')
for i,n in enumerate(['city','shop','industrial']): s.paste(Image.open(f'xin_{n}.jpg').resize((540,675)),(i*550,0))
s.save('sheet2.png')
