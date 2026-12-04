import os
# 每個主題的產生器自己設 OUT（png/<主題>/src）
Y="#ffd400"; K="#111"; R="#e60012"; BG="#fffef6"; SKIN="#ffe1c2"

def person(x,y,s=1,shirt=Y,flip=False,hair="#111",mouth="smile",phone=True):
    t=f'translate({x},{y}) scale({-s if flip else s},{s})'
    m={'smile':'<path d="M-10 6 Q0 16 10 6" fill="none" stroke="#111" stroke-width="4" stroke-linecap="round"/>',
       'o':'<ellipse cx="0" cy="9" rx="6" ry="8" fill="#111"/>',
       'flat':'<path d="M-9 9 H9" stroke="#111" stroke-width="4" stroke-linecap="round"/>',
       'sad':'<path d="M-10 13 Q0 4 10 13" fill="none" stroke="#111" stroke-width="4" stroke-linecap="round"/>'}[mouth]
    ph=('<g transform="translate(46,40) rotate(-12)"><rect x="-16" y="-30" width="32" height="56" rx="6" fill="#fff" stroke="#111" stroke-width="4"/>'
        '<rect x="-9" y="-21" width="18" height="30" fill="'+Y+'" stroke="#111" stroke-width="2"/></g>'
        '<path d="M24 86 Q44 70 44 54" fill="none" stroke="#111" stroke-width="16" stroke-linecap="round"/>'
        '<path d="M24 86 Q44 70 44 54" fill="none" stroke="'+SKIN+'" stroke-width="9" stroke-linecap="round"/>') if phone else ''
    return f'''<g transform="{t}">
<path d="M-58 190 Q-60 80 0 74 Q60 80 58 190 Z" fill="{shirt}" stroke="#111" stroke-width="5"/>
{ph}
<circle cx="0" cy="0" r="48" fill="{SKIN}" stroke="#111" stroke-width="5"/>
<path d="M-48 -4 Q-50 -56 0 -54 Q52 -56 48 -6 Q30 -30 -6 -26 Q-30 -26 -48 -4Z" fill="{hair}" stroke="#111" stroke-width="5" stroke-linejoin="round"/>
<circle cx="-16" cy="-6" r="5" fill="#111"/><circle cx="18" cy="-6" r="5" fill="#111"/>
{m}
</g>'''

def page(x,y,label,rot=0,s=1,fill="#fff",lost=False):
    lines=''.join(f'<line x1="-24" y1="{-20+i*11}" x2="24" y2="{-20+i*11}" stroke="#111" stroke-width="2.5" opacity=".35"/>' for i in range(4))
    x_=('<path d="M-30 -30 L30 30 M30 -30 L-30 30" stroke="'+R+'" stroke-width="9" stroke-linecap="round"/>') if lost else ''
    return f'''<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-34" y="-42" width="68" height="84" fill="{fill}" stroke="#111" stroke-width="4"/>{lines}
<text x="0" y="32" text-anchor="middle" font-family="Noto Sans TC" font-weight="900" font-size="17" fill="#111">{label}</text>{x_}</g>'''

def cloud(x,y,s=1):
    return f'''<g transform="translate({x},{y}) scale({s})"><path d="M-80 30 Q-110 30 -105 0 Q-100 -30 -65 -25 Q-55 -65 -10 -60 Q25 -85 55 -50 Q100 -55 100 -10 Q120 25 85 30 Z" fill="#555" stroke="#111" stroke-width="5" stroke-linejoin="round"/>
<path d="M-40 42 l-12 26 M0 42 l-12 26 M40 42 l-12 26" stroke="#111" stroke-width="5" stroke-linecap="round"/>
<path d="M10 30 L-6 60 L10 60 L-4 92" fill="none" stroke="{Y}" stroke-width="7" stroke-linejoin="round"/></g>'''

def bubble(x,y,w,h,text,tail="left",fill="#fff",fs=24,color="#111"):
    tx = x+30 if tail=="left" else x+w-30
    tp = f'M{tx-12} {y+h} L{tx + (-22 if tail=="left" else 22)} {y+h+26} L{tx+14} {y+h}'
    return f'''<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{fill}" stroke="#111" stroke-width="4"/><path d="{tp}" fill="{fill}" stroke="#111" stroke-width="4" stroke-linejoin="round"/><rect x="{tx-12}" y="{y+h-6}" width="26" height="8" fill="{fill}"/>
<text x="{x+w/2}" y="{y+h/2+fs*0.36}" text-anchor="middle" font-family="Noto Sans TC" font-weight="900" font-size="{fs}" fill="{color}">{text}</text></g>'''

def clock(x,y,r=26):
    return f'<g transform="translate({x},{y})"><circle r="{r}" fill="{Y}" stroke="#111" stroke-width="5"/><path d="M0 -{r*0.6} V0 L{r*0.45} {r*0.3}" fill="none" stroke="#111" stroke-width="5" stroke-linecap="round"/></g>'

HEAD='''<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><title>%T%</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700;900&family=JetBrains+Mono:wght@500;700;800&display=swap">
<style>*{margin:0;padding:0;box-sizing:border-box}body{background:#ccc}
.c{width:1080px;height:1350px;background:%BG%;position:relative;overflow:hidden;font-family:'Noto Sans TC',sans-serif;color:#111}
%CSS%</style></head><body><div class="c">%BODY%</div></body></html>'''

# ---------- P1: 說明書插畫版 ----------
hero=f'''<svg width="1080" height="430" viewBox="0 0 1080 430">
<path d="M250 210 Q540 60 830 210" fill="none" stroke="#111" stroke-width="4" stroke-dasharray="14 10"/>
{page(360,150,"第 1 頁",-10)}{page(540,150,"第 2 頁",4,lost=True)}{page(720,150,"第 3 頁",10)}
{cloud(540,70,0.9)}
{person(170,230,1,shirt=Y)}
{person(910,230,1,shirt="#fff",flip=True,mouth="o")}
<rect x="300" y="345" width="480" height="64" fill="#111"/>
<text x="540" y="387" text-anchor="middle" font-size="26" font-weight="900" fill="{Y}" font-family="Noto Sans TC">網路很爛，訊息有時會不見！</text>
</svg>'''

icon_locker=f'''<svg viewBox="0 0 120 110" width="120" height="110"><rect x="8" y="8" width="104" height="96" fill="#fff" stroke="#111" stroke-width="5"/>
{''.join(f'<rect x="{14+c*34}" y="{14+r*30}" width="28" height="24" fill="{Y if (r,c)==(1,1) else "#fff"}" stroke="#111" stroke-width="3"/>' for r in range(3) for c in range(3))}
<circle cx="64" cy="58" r="3" fill="#111"/></svg>'''
icon_split=f'''<svg viewBox="0 0 130 110" width="130" height="110"><rect x="6" y="16" width="42" height="78" fill="{Y}" stroke="#111" stroke-width="5"/><text x="27" y="62" text-anchor="middle" font-size="15" font-weight="900" font-family="Noto Sans TC">小說</text>
<path d="M56 55 H74" stroke="#111" stroke-width="5"/><path d="M70 47 L80 55 L70 63" fill="none" stroke="#111" stroke-width="5"/>
{''.join(f'<rect x="86" y="{10+i*31}" width="38" height="25" fill="#fff" stroke="#111" stroke-width="4"/><text x="105" y="{28+i*31}" text-anchor="middle" font-size="12" font-weight="800" font-family="JetBrains Mono">512</text>' for i in range(3))}</svg>'''
icon_ack=f'''<svg viewBox="0 0 130 110" width="130" height="110">
<rect x="4" y="6" width="80" height="28" rx="14" fill="#fff" stroke="#111" stroke-width="4"/><text x="44" y="26" text-anchor="middle" font-size="14" font-weight="900" font-family="Noto Sans TC">第 N 頁</text>
<rect x="46" y="42" width="80" height="28" rx="14" fill="{Y}" stroke="#111" stroke-width="4"/><text x="86" y="62" text-anchor="middle" font-size="14" font-weight="900" font-family="Noto Sans TC">收到 N</text>
{clock(24,88,17)}<text x="48" y="96" font-size="15" font-weight="900" font-family="Noto Sans TC" fill="{R}">沒回就重傳</text></svg>'''
icon_end=f'''<svg viewBox="0 0 140 110" width="140" height="110">
<rect x="4" y="20" width="56" height="34" fill="#fff" stroke="#111" stroke-width="4"/><text x="32" y="43" text-anchor="middle" font-size="14" font-weight="800" font-family="JetBrains Mono">512</text>
<rect x="62" y="20" width="56" height="34" fill="#fff" stroke="#111" stroke-width="4"/><text x="90" y="43" text-anchor="middle" font-size="14" font-weight="800" font-family="JetBrains Mono">512</text>
<rect x="120" y="20" width="14" height="34" fill="{R}" stroke="#111" stroke-width="4"/>
<path d="M127 58 V72" stroke="#111" stroke-width="3"/><text x="134" y="94" text-anchor="end" font-size="16" font-weight="900" font-family="Noto Sans TC" fill="#e60012">76 B → 結束</text></svg>'''

P1_CSS='''
.band{height:76px;background:#111;color:#ffd400;display:flex;justify-content:space-between;align-items:center;padding:0 48px;font-weight:900;font-size:24px;letter-spacing:3px}
.band span:last-child{background:#ffd400;color:#111;padding:2px 16px}
.ttl{padding:34px 48px 0}
.ttl small{font-size:22px;font-weight:700;color:#555;letter-spacing:2px;display:block}
.ttl h1{font-size:76px;font-weight:900;line-height:1.15;margin-top:14px}
.ttl h1 em{font-style:normal;background:#ffd400;padding:0 10px}
.ttl p{font-size:29px;font-weight:700;margin-top:14px;line-height:1.5}
.hero{margin-top:18px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;padding:0 48px}
.it{border:5px solid #111;background:#fff;display:grid;grid-template-columns:150px 1fr;align-items:center;gap:12px;padding:30px 18px;position:relative;min-height:200px}
.it .n{position:absolute;top:-5px;left:-5px;background:#111;color:#ffd400;font-weight:900;font-size:22px;width:40px;height:40px;display:grid;place-items:center}
.it b{display:block;font-size:32px;font-weight:900;line-height:1.25}
.it span{font-size:23px;font-weight:500;color:#333;line-height:1.4;display:block;margin-top:4px}
.it svg{justify-self:center;transform:scale(1.15)}
.foot{position:absolute;left:48px;right:48px;bottom:30px;display:flex;justify-content:space-between;align-items:center;border-top:5px solid #111;padding-top:16px;font-size:22px;font-weight:900}
.foot .pg{background:#111;color:#fff;padding:2px 14px}
'''
P1_BODY=f'''<div class="band"><span>TFTP 使用說明書</span><span>01 / 03</span></div>
<div class="ttl"><small>Trivial File Transfer Protocol</small><h1><em>TFTP</em> 最陽春的檔案傳輸</h1>
<p>像用 LINE 把小說<b>一頁一頁拍照</b>傳給朋友</p></div>
<div class="hero">{hero}</div>
<div class="grid">
<div class="it"><div class="n">1</div>{icon_locker}<div><b>UDP、免登入</b><span>只能讀檔、寫檔，像取貨櫃</span></div></div>
<div class="it"><div class="n">2</div>{icon_split}<div><b>切成 512 bytes</b><span>檔案一塊一塊送</span></div></div>
<div class="it"><div class="n">3</div>{icon_ack}<div><b>傳一塊等 ACK</b><span>Stop-and-wait，逾時重傳</span></div></div>
<div class="it"><div class="n">4</div>{icon_end}<div><b>不滿 512 = 結束</b><span>剛好整除要補 0 bytes</span></div></div>
</div>
<div class="foot"><span>▶ 下一張：TFTP 的兩個坑</span><span class="pg">P.01</span></div>'''

# ---------- P2: 四格漫畫版 ----------
def panel(n, svg, cap):
    return f'<div class="pn"><div class="pn-n">{n}</div>{svg}<div class="cap">{cap}</div></div>'
W,H=470,380
def pv(inner): return f'<svg viewBox="0 0 {W} {H}" width="100%" height="{H}">{inner}</svg>'
p1=pv(person(110,205,0.72,shirt=Y,mouth="smile")+person(360,205,0.72,shirt="#fff",flip=True,mouth="flat")
      +bubble(20,10,240,60,"把小說傳給我！",tail="left",fs=26)
      +f'<rect x="300" y="18" width="150" height="40" fill="#111"/><text x="375" y="46" text-anchor="middle" font-family="JetBrains Mono" font-weight="800" font-size="22" fill="{Y}">RRQ</text>')
p2=pv(person(90,205,0.72,shirt=Y,mouth="o")+person(380,205,0.72,shirt="#fff",flip=True,mouth="smile")
      +page(235,150,"第 1 頁",-6,0.9)+f'<path d="M290 150 H320" stroke="#111" stroke-width="5"/><path d="M195 150 H165" stroke="#111" stroke-width="5"/><path d="M175 140 L163 150 L175 160" fill="none" stroke="#111" stroke-width="5"/>'
      +bubble(14,10,210,54,"收到第 1 頁！",tail="left",fill=Y,fs=24)
      +f'<rect x="330" y="16" width="120" height="40" fill="#111"/><text x="390" y="44" text-anchor="middle" font-family="JetBrains Mono" font-weight="800" font-size="20" fill="{Y}">DATA 1</text>'
      +f'<rect x="40" y="76" width="110" height="34" fill="#111"/><text x="95" y="100" text-anchor="middle" font-family="JetBrains Mono" font-weight="800" font-size="18" fill="{Y}">→ ACK 1</text>')
p3=pv(person(90,205,0.72,shirt=Y,mouth="flat")+person(380,205,0.72,shirt="#fff",flip=True,mouth="sad")
      +cloud(235,70,0.75)+page(235,195,"第 2 頁",8,0.85,lost=True)
      +clock(380,40,26)+bubble(150,300,190,50,"逾時 → 重傳！",tail="right",fill="#fff",fs=22,color=R))
p4=pv(person(90,205,0.72,shirt=Y,mouth="o")+person(380,205,0.72,shirt="#fff",flip=True,mouth="smile")
      +f'<g transform="translate(235,160) rotate(-6)"><rect x="-34" y="-22" width="68" height="44" fill="{R}" stroke="#111" stroke-width="4"/><text x="0" y="8" text-anchor="middle" font-family="JetBrains Mono" font-weight="800" font-size="20" fill="#fff">76 B</text></g>'
      +bubble(20,10,260,60,"不滿 512 → 傳完了！",tail="left",fill=Y,fs=24)
      +'<text x="420" y="60" font-size="44" font-weight="900" fill="#111" font-family="Noto Sans TC" text-anchor="middle">✓</text>')

P2_CSS='''
.c{background-color:#fffef6;background-image:radial-gradient(#e9e2c8 2px,transparent 2.4px);background-size:16px 16px}
.hd{padding:40px 48px 0;display:flex;justify-content:space-between;align-items:flex-end}
.hd h1{font-size:88px;font-weight:900;line-height:1;letter-spacing:-1px}
.hd h1 small{display:block;font-size:34px;letter-spacing:0;margin-top:10px}
.tag{background:#111;color:#ffd400;font-weight:900;font-size:24px;padding:6px 16px;transform:rotate(3deg)}
.sum{margin:22px 48px 0;background:#ffd400;border:5px solid #111;font-size:27px;font-weight:700;padding:12px 18px;line-height:1.45;box-shadow:8px 8px 0 #111}
.comic{display:grid;grid-template-columns:1fr 1fr;gap:18px;padding:30px 48px 0}
.pn{border:6px solid #111;background:#fff;position:relative}
.pn-n{position:absolute;top:-6px;left:-6px;background:#111;color:#fff;width:44px;height:44px;display:grid;place-items:center;font-weight:900;font-size:24px;z-index:2}
.cap{border-top:5px solid #111;padding:10px 14px;font-size:22px;font-weight:700;line-height:1.35;background:#fffef6}
.cap b{background:#ffd400;padding:0 4px}
.foot{position:absolute;left:48px;right:48px;bottom:28px;display:flex;justify-content:space-between;font-size:22px;font-weight:900}
.foot .pg{background:#111;color:#fff;padding:2px 14px}
'''
P2_BODY=f'''<div class="hd"><h1>TFTP<small>最陽春的檔案傳輸協定</small></h1><div class="tag">01 / 03</div></div>
<div class="sum">UDP、免登入、只能讀寫；檔案切成 512 bytes 一塊，傳一塊等一個 ACK。</div>
<div class="comic">
{panel(1,p1,'先發 <b>RRQ</b>：「我要讀這個檔」')}
{panel(2,p2,'傳一塊，等一個 <b>ACK</b>')}
{panel(3,p3,'封包掉了沒回應 → <b>逾時重傳</b>')}
{panel(4,p4,'收到 <b>不滿 512</b> 的塊 = 結束')}
</div>
<div class="foot"><span>▶ 下一張：TFTP 的兩個坑</span><span class="pg">P.01</span></div>'''

if __name__=="__main__":
  OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","png","drafts"); os.makedirs(OUT,exist_ok=True)
  for k,t,css,body in [("p1","01 TFTP（說明書插畫版）",P1_CSS,P1_BODY),("p2","01 TFTP（四格漫畫版）",P2_CSS,P2_BODY)]:
    open(f"{OUT}/sample-{k}.html","w",encoding="utf-8").write(HEAD.replace('%T%',t).replace('%BG%',BG).replace('%CSS%',css).replace('%BODY%',body))
  print("ok")
