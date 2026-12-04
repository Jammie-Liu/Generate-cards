import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from png_parts import *
from build_endianness_png import tag, arrow, txt, comic, thought, pv, P1_CSS, HEAD, BG, Y, R
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","png","socket","src")
GRAY="#bdbdbd"

def mailbox(x,y,s=1,label="",lfill="#fff",body="#111"):
    """郵筒：(x,y) = 柱子底部中心"""
    lc = "#111"
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-7" y="-62" width="14" height="62" fill="#111"/>'
            f'<path d="M-44 -62 V-150 Q-44 -176 0 -176 Q44 -176 44 -150 V-62 Z" fill="{body}" stroke="#111" stroke-width="5"/>'
            f'<rect x="-28" y="-156" width="56" height="9" rx="3" fill="{Y}"/>'
            f'<rect x="-36" y="-136" width="72" height="40" fill="{lfill}" stroke="#111" stroke-width="4"/>'
            f'<text x="0" y="-108" text-anchor="middle" font-family="JetBrains Mono" font-weight="800" font-size="{22 if len(label)<=3 else 17}" fill="{lc}">{label}</text>'
            f'</g>')

def envelope(x,y,s=1,rot=0,fill="#fff",label=""):
    lb = f'<text x="0" y="40" text-anchor="middle" font-family="JetBrains Mono" font-weight="800" font-size="15" fill="#111">{label}</text>' if label else ''
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<rect x="-34" y="-22" width="68" height="44" fill="{fill}" stroke="#111" stroke-width="4"/>'
            f'<path d="M-34 -22 L0 4 L34 -22" fill="none" stroke="#111" stroke-width="4" stroke-linejoin="round"/>{lb}</g>')

def phone_ring(x,y,s=1):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-18 -26 Q-4 -30 0 -18 L-4 -10 Q4 4 12 10 L20 6 Q32 10 28 24 Q18 34 0 22 Q-24 4 -26 -14 Q-26 -24 -18 -26Z" fill="{Y}" stroke="#111" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M14 -30 Q28 -28 32 -14 M20 -42 Q42 -38 46 -16" fill="none" stroke="{R}" stroke-width="4" stroke-linecap="round"/></g>')

# ---------- 07 socket ----------
q1=pv(person(95,205,0.72,shirt=Y,mouth="smile")
      +mailbox(320,342,1.05,"NEW",lfill=Y)
      +tag(250,14,200,"socket()",22,h=44)
      +bubble(14,14,200,56,"買一個郵筒！",tail="left",fs=24)
      +tag(392,180,74,"IPv4",16,"#fff","#111",h=30)+tag(392,216,74,"UDP",16,"#fff","#111",h=30)
      +'<rect x="392" y="180" width="74" height="66" fill="none" stroke="#111" stroke-width="3"/>')
q2=pv(person(385,205,0.72,shirt="#fff",flip=True,mouth="smile")
      +mailbox(200,342,1.05,"69",lfill=Y)
      +txt(200,150,"叩叩！",24,R)
      +tag(14,14,250,"bind((IP, 69))",20,h=44)
      +bubble(250,80,206,56,"釘上門牌 69",tail="right",fill=Y,fs=24)
      +txt(80,300,"Client",18,"#888",font="JetBrains Mono",w=800)+txt(80,326,"不用 bind",18,"#888"))
q3=pv(person(85,205,0.72,shirt=Y,mouth="smile")
      +mailbox(390,342,0.95,"69",lfill=Y)
      +arrow(150,165,320,165,dash="12 8")
      +envelope(235,165,1.1,-6,fill=Y)
      +tag(160,210,150,"(IP, 69)",18,h=36)
      +tag(270,14,186,"sendto()",22,h=44)
      +bubble(14,14,220,56,"寄出一串 byte！",tail="left",fs=22))
q4=pv(person(385,205,0.72,shirt="#fff",flip=True,mouth="o")
      +mailbox(220,342,0.95,"69",lfill=Y)
      +envelope(220,120,1.1,0,fill=Y)
      +tag(90,166,260,"寄件人 54321",18,"#fff","#111",h=34)
      +'<rect x="90" y="166" width="260" height="34" fill="none" stroke="#111" stroke-width="3"/>'
      +clock(60,250,28)+txt(60,310,"等…",22)
      +tag(14,14,210,"recvfrom()",22,h=44)
      +bubble(236,14,220,56,"回信給 54321",tail="right",fill=Y,fs=22))
c07=[(q1,'<b>socket()</b>：開一個 UDP 郵筒'),(q2,'<b>bind</b>：Server 釘門牌，別人才寄得到'),(q3,'<b>sendto</b>：寄信一定要寫地址'),(q4,'<b>recvfrom</b>：等信，順便知道誰寄的')]

# ---------- 08 thread ----------
r1=pv(person(80,205,0.72,shirt=Y,mouth="smile")
      +person(395,205,0.72,shirt="#fff",flip=True,mouth="smile")
      +mailbox(285,342,0.95,"69",lfill=Y)
      +tag(245,120,80,"總機",18,h=32)
      +envelope(180,150,1,-8,fill=Y)+arrow(140,190,230,190,dash="10 7")
      +tag(150,64,90,"RRQ",20,h=36)
      +bubble(14,8,210,50,"我要讀檔！",tail="left",fs=22))
r2=pv(person(80,205,0.72,shirt=Y,mouth="o")
      +person(395,205,0.72,shirt="#fff",flip=True,mouth="smile")
      +mailbox(285,342,0.95,"50123",lfill=Y)
      +tag(245,120,80,"專員",18,h=32)
      +envelope(180,150,1,8,fill=Y)+arrow(230,190,140,190,dash="10 7")
      +tag(140,64,120,"DATA 1",20,h=36)
      +bubble(276,8,180,50,"開新 port！",tail="right",fill=Y,fs=22)
      +thought(10,80,120,40,"50123?",18))
r3=pv(person(70,215,0.6,shirt=Y,mouth="flat")
      +person(215,215,0.6,shirt="#fff",flip=True,mouth="flat")
      +person(400,215,0.6,shirt=GRAY,flip=True,mouth="sad",phone=False)
      +phone_ring(318,200,0.9)
      +bubble(110,20,200,50,"等 A 的 ACK…",tail="left",fs=20)
      +txt(330,110,"✕ 沒人接",24,R)
      +tag(40,120,60,"A",20,h=34)+tag(370,120,60,"B",20,"#777","#fff",h=34))
r4=pv(person(55,230,0.55,shirt=Y,mouth="smile")
      +person(170,230,0.55,shirt="#fff",flip=True,mouth="smile")
      +person(300,230,0.55,shirt="#fff",mouth="smile")
      +person(415,230,0.55,shirt=GRAY,flip=True,mouth="smile",phone=False)
      +tag(115,120,110,"店員 1",18,h=34)+tag(245,120,110,"店員 2",18,Y,"#111",h=34)
      +'<rect x="245" y="120" width="110" height="34" fill="none" stroke="#111" stroke-width="3"/>'
      +tag(30,140,50,"A",18,h=30)+tag(390,140,50,"B",18,"#777","#fff",h=30)
      +tag(110,20,250,"Thread(...).start()",20,h=44)
      +txt(235,95,"主程式不等，馬上接下一位",18,"#555"))
c08=[(r1,'Client 先寄到 <b>總機 69</b>'),(r2,'Server 開<b>新 port</b> 專門服務你'),(r3,'只有一個店員 → <b>B 要等 A 傳完</b>'),(r4,'開 <b>Thread</b>：多請一個店員')]

cards=[
 ("03-1-socket","Socket","程式收發封包的郵筒","01 / 02","開郵筒、釘門牌、寄信、等信：4 個動作就能寫 UDP 程式。",c07,"▶ 下一張：Server、Client 與 Thread","P.01"),
 ("03-2-socket-thread","Thread","同時服務很多人","02 / 02","port 是地址、thread 是做事的人：新 port 分開信件，Thread 讓每位客人都有人接。",c08,"▶ Socket 系列完","P.02"),
]

# ---------- cover ----------
hero=f'''<svg width="1080" height="430" viewBox="0 0 1080 430">
{person(150,230,1,shirt=Y,mouth="smile")}
{person(930,230,1,shirt="#fff",flip=True,mouth="o")}
{mailbox(790,420,1.25,"69",lfill=Y)}
<path d="M250 230 Q470 40 700 200" fill="none" stroke="#111" stroke-width="4" stroke-dasharray="14 10"/>
{envelope(330,130,1.3,-14,fill=Y)}{envelope(470,88,1.3,0)}{envelope(610,130,1.3,14,fill=Y)}
{tag(110,120,160,"sendto()",20,h=38)}{tag(560,250,170,"recvfrom()",20,h=38)}
<rect x="300" y="345" width="420" height="64" fill="#111"/>
<text x="510" y="387" text-anchor="middle" font-size="26" font-weight="900" fill="{Y}" font-family="Noto Sans TC">把 byte 寄出去、收進來！</text>
</svg>'''
COVER_CSS=P1_CSS+'''
.ttl h1{font-size:96px}
.ch{display:flex;flex-direction:column;gap:30px;padding:30px 48px 0}
.ch div{border:5px solid #111;background:#fff;display:grid;grid-template-columns:100px 1fr auto;align-items:center;min-height:185px}
.ch .n{background:#111;color:#ffd400;font-family:'JetBrains Mono';font-weight:800;font-size:38px;height:100%;display:grid;place-items:center}
.ch b{font-size:36px;font-weight:900;padding-left:24px}
.ch span{font-size:23px;color:#444;padding-right:24px;font-weight:500}
'''
cover_body=f'''<div class="band"><span>Socket 使用說明書</span><span>全 2 章</span></div>
<div class="ttl"><small>Socket Programming (UDP)</small><h1><em>Socket</em> 圖解</h1>
<p>程式收發封包的<b>郵筒</b>：開郵筒、釘門牌、寄信、等信</p></div>
<div class="hero">{hero}</div>
<div class="ch">
<div><span class="n">01</span><b>Socket：程式的郵筒</b><span>socket・bind・sendto・recvfrom</span></div>
<div><span class="n">02</span><b>Server、Client 與 Thread</b><span>總機・專員・店員</span></div>
</div>
<div class="foot"><span>往右滑，開始看 ▶</span><span class="pg">COVER</span></div>'''

if __name__=="__main__":
    for name,t,sub,pg,summ,pan,foot,pno in cards:
        open(f"{OUT}/{name}.html","w",encoding="utf-8").write(comic(t,sub,pg,summ,pan,foot,pno))
    open(f"{OUT}/03-0-socket-cover.html","w",encoding="utf-8").write(HEAD.replace('%T%','Socket 圖解 封面').replace('%BG%',BG).replace('%CSS%',COVER_CSS).replace('%BODY%',cover_body))
    print("ok")
