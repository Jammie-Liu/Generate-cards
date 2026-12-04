import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from png_parts import *
import os, math
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","png","endianness","src")
GRAY="#cfcfcf"

def tag(x,y,w,text,fs=20,bg="#111",fg=Y,h=40):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/><text x="{x+w/2}" y="{y+h/2+fs*0.36}" text-anchor="middle" font-family="JetBrains Mono" font-weight="800" font-size="{fs}" fill="{fg}">{text}</text>'
def arrow(x1,y1,x2,y2,color="#111",w=5,dash=""):
    a=math.atan2(y2-y1,x2-x1); hx=x2-14*math.cos(a); hy=y2-14*math.sin(a)
    l1=(hx-8*math.sin(a),hy+8*math.cos(a)); l2=(hx+8*math.sin(a),hy-8*math.cos(a))
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{hx}" y2="{hy}" stroke="{color}" stroke-width="{w}"{d}/><path d="M{x2} {y2} L{l1[0]} {l1[1]} L{l2[0]} {l2[1]}Z" fill="{color}"/>'
def txt(x,y,t,fs=22,color="#111",anchor="middle",font="Noto Sans TC",w=900):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" font-weight="{w}" font-size="{fs}" fill="{color}">{t}</text>'
def cell(x,y,w,h,t,fill="#fff",fs=28,color="#111",sw=5,font="JetBrains Mono"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#111" stroke-width="{sw}"/>'+txt(x+w/2,y+h/2+fs*0.36,t,fs,color,font=font,w=800)
def row(x,y,vals,w=70,h=62,fills=None,fs=28,color="#111"):
    return ''.join(cell(x+i*w,y,w,h,v,(fills[i] if fills else "#fff"),fs,color) for i,v in enumerate(vals))
def calendar(x,y,mon,day,s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-55" y="-50" width="110" height="104" fill="#fff" stroke="#111" stroke-width="5"/>'
            f'<rect x="-55" y="-50" width="110" height="32" fill="#111"/>'+txt(0,-26,mon,20,Y)+txt(0,36,day,52,"#111",font="JetBrains Mono",w=800)
            +'<path d="M-30 -60 V-40 M30 -60 V-40" stroke="#111" stroke-width="6" stroke-linecap="round"/></g>')
def thought(x,y,w,h,t,fs=22,color="#111",fill="#fff"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{fill}" stroke="#111" stroke-width="4"/>'
            f'<circle cx="{x+40}" cy="{y+h+14}" r="8" fill="{fill}" stroke="#111" stroke-width="3"/><circle cx="{x+30}" cy="{y+h+32}" r="5" fill="{fill}" stroke="#111" stroke-width="3"/>'
            +txt(x+w/2,y+h/2+fs*0.36,t,fs,color))

W,H=470,380
def pv(inner): return f'<svg viewBox="0 0 {W} {H}" width="100%" height="{H}">{inner}</svg>'
def panel(n,svg,cap): return f'<div class="pn"><div class="pn-n">{n}</div>{svg}<div class="cap">{cap}</div></div>'
def comic(title, sub, pg, summary, panels, foot, pno):
    body=f'''<div class="hd"><h1>{title}<small>{sub}</small></h1><div class="tag">{pg}</div></div>
<div class="sum">{summary}</div>
<div class="comic">{''.join(panel(i+1,s,c) for i,(s,c) in enumerate(panels))}</div>
<div class="foot"><span>{foot}</span><span class="pg">{pno}</span></div>'''
    return HEAD.replace('%T%',title).replace('%BG%',BG).replace('%CSS%',P2_CSS+EXTRA).replace('%BODY%',body)
EXTRA='.hd h1{font-size:80px}.hd h1 small{font-size:34px}'
L,Rx,PY=90,380,205

# ---------- 04 Endianness ----------
e1=pv(person(L,PY,0.72,shirt=Y,mouth="o")+person(Rx,PY,0.72,shirt="#fff",flip=True,mouth="smile")
      +bubble(250,10,206,56,"03/12 見！",tail="right",fs=26)
      +thought(14,74,190,50,"3 月 12 日？",22,R)
      +calendar(235,215,"12 月","3",0.9)+txt(235,300,"其實是這天",18,"#555"))
e2=pv(txt(140,40,"a",18,"#555",font="JetBrains Mono",w=700)+txt(210,40,"a+1",18,"#555",font="JetBrains Mono",w=700)+txt(280,40,"a+2",18,"#555",font="JetBrains Mono",w=700)+txt(350,40,"a+3",18,"#555",font="JetBrains Mono",w=700)
      +tag(14,74,86,"Big",20,h=54)+row(105,70,["12","34","56","78"],fills=[Y,"#fff","#fff","#fff"])
      +tag(14,194,86,"Little",18,h=54)+row(105,190,["78","56","34","12"],fills=[Y,"#fff","#fff","#fff"])
      +txt(140,160,"↑ 先放",18,R)+txt(140,280,"↑ 先放",18,R)
      +f'<rect x="100" y="310" width="270" height="48" fill="#fff" stroke="#111" stroke-width="4"/>'+txt(235,343,"同一個 0x12345678",22))
e3=pv(person(L,PY,0.72,shirt=Y,mouth="smile")+person(Rx,PY,0.72,shirt="#fff",flip=True,mouth="smile")
      +tag(300,14,156,"網路 = Big",18,R,"#fff")
      +row(175,110,["00","30"],w=60,h=54,fills=["#111","#111"],fs=26,color=Y)+arrow(330,196,145,196)
      +bubble(60,10,200,56,"48 bytes ✓",tail="left",fill=Y,fs=26)
      +thought(140,270,220,46,"讀反 → 12288 ✕",20,R))
e4=pv(person(L,PY,0.72,shirt=Y,mouth="smile")+person(Rx,PY,0.72,shirt="#fff",flip=True,mouth="smile")
      +tag(60,14,300,"pack('!H', 1)",22)
      +row(175,130,["00","01"],w=60,h=56,fills=[Y,"#fff"],fs=28)+txt(205,215,"先放",18,R)
      +bubble(150,290,200,50,"寫 ! 就對了",tail="right",fill="#fff",fs=24))
c04=[(e1,'同一天，<b>寫的順序不同</b>就讀錯'),(e2,'<b>Big</b> 大的先放、<b>Little</b> 小的先放'),(e3,'網路一律用 <b>Big-Endian</b>'),(e4,'Python 寫 <b>!</b> = 網路順序')]

# ---------- 05 hex ----------
bits="01101001"
h1=pv(''.join(cell(70+i*48,40,48,54,b,Y if i<4 else "#fff",26) for i,b in enumerate(bits))
      +'<path d="M76 106 V118 H448 V106" fill="none" stroke="#111" stroke-width="4"/>'+txt(262,146,"8 個 bit",22)
      +arrow(262,154,262,192)
      +person(80,PY+50,0.55,shirt=Y,mouth="o")
      +f'<rect x="170" y="200" width="270" height="80" fill="#111"/>'+txt(305,252,"= 1 byte",34,Y))
h2=pv(cell(30,110,180,90,"1010",fs=40)+txt(120,230,"4 個 bit",20,"#555")
      +arrow(222,155,272,155)
      +cell(290,95,130,120,"A",fill="#111",fs=72,color=Y)+txt(355,245,"1 個符號",20,"#555")
      +txt(235,60,"2×2×2×2 = 16 種",26)
      +f'<rect x="40" y="280" width="390" height="70" fill="#fff" stroke="#111" stroke-width="4"/>'
      +txt(235,326,"0–9、A–F 共 16 個",24))
h3=pv(txt(235,64,"0x9A",54,"#111",font="JetBrains Mono",w=800)
      +cell(110,96,100,80,"9",fill=Y,fs=48)+cell(260,96,100,80,"A",fs=48)
      +txt(160,214,"9 × 16",26,"#111",font="JetBrains Mono",w=800)+txt(235,214,"+",30)+txt(310,214,"10",26,"#111",font="JetBrains Mono",w=800)
      +f'<rect x="120" y="240" width="230" height="66" fill="#111"/>'+txt(235,286,"= 154",36,Y)
      +txt(235,350,"左邊 ×16，右邊 ×1",20,"#555"))
cuts=''.join(f'<line x1="{88+i*82}" y1="70" x2="{88+i*82}" y2="200" stroke="{R}" stroke-width="5" stroke-dasharray="10 6"/>'+txt(88+i*82,62,"✂",30,R) for i in range(1,4))
h4=pv(txt(40,158,"0x",34,"#888",font="JetBrains Mono",w=800)
      +row(88,110,["12","34","56","78"],w=82,h=72,fills=[Y,"#fff",Y,"#fff"],fs=34)+cuts
      +''.join(txt(129+i*82,222,str(i+1),22,"#555",font="JetBrains Mono",w=800) for i in range(4))
      +f'<rect x="120" y="250" width="230" height="66" fill="#111"/>'+txt(235,296,"= 4 byte",34,Y))
c05=[(h1,'<b>8 bit = 1 byte</b>'),(h2,'4 bit = <b>1 個十六進位符號</b>'),(h3,'0x9A = 9×16 + 10 = <b>154</b>'),(h4,'<b>兩個符號切一刀</b> = 1 byte')]

# ---------- 06 struct ----------
def tape(x,y,u=27,h=58,fs=20):
    segs=[("007f",2,Y),("1388",2,Y),("000022b8",4,"#fff"),("00000000",4,GRAY)]
    out='';cx=x
    for t,n,f in segs:
        out+=cell(cx,y,n*u*1.33,h,t,f,fs,"#888" if f==GRAY else "#111",4); cx+=n*u*1.33
    return out
s1=pv(tag(40,24,100,"127",24,h=46)+tag(185,24,100,"5000",24,h=46)+tag(330,24,100,"8888",24,h=46)
      +arrow(235,82,235,118)
      +f'<rect x="85" y="124" width="300" height="70" fill="#fff" stroke="#111" stroke-width="5"/>'+txt(235,170,"pack('!HHIxxxx')",24,"#111",font="JetBrains Mono",w=800)
      +arrow(235,200,235,236)
      +tape(19,246)+txt(235,346,"共 12 bytes",22))
s2=pv(tape(19,50)
      +arrow(235,112,235,136)
      +f'<rect x="70" y="140" width="330" height="58" fill="#fff" stroke="#111" stroke-width="5"/>'+txt(235,177,"unpack('!HHIxxxx')",22,"#111",font="JetBrains Mono",w=800)
      +arrow(300,202,330,240)
      +person(90,PY+60,0.55,shirt=Y,mouth="smile")
      +bubble(180,250,270,60,"(127, 5000, 8888)",tail="left",fill=Y,fs=22))
s3=pv(person(L,PY,0.72,shirt=Y,mouth="o")+person(Rx,PY,0.72,shirt="#fff",flip=True,mouth="smile")
      +tag(230,14,226,"pack('!H', 1)",20)+tag(60,70,226,"unpack('&lt;H')",20,R,"#fff")
      +row(175,130,["00","01"],w=60,h=54,fs=26)+arrow(330,206,145,206)
      +bubble(150,290,190,54,"= 256 ✕",tail="left",fill="#fff",fs=26,color=R))
s4=pv(cell(30,90,130,70,"0100",fill=Y,fs=30)+txt(95,190,"Version 4",20,"#555")
      +txt(185,135,"+",40)
      +cell(210,90,130,70,"0101",fs=30)+txt(275,190,"IHL 5",20,"#555")
      +txt(365,135,"=",40)
      +cell(385,82,72,86,"45",fill="#111",fs=30,color=Y)+txt(421,190,"0x45",20,"#555",font="JetBrains Mono",w=800)
      +tag(70,236,330,"(4 << 4) | 5",24,h=50)
      +txt(235,340,"只有 1 byte → 沒有順序問題",20))
c06=[(s1,'<b>pack</b>：數字裝箱成 byte'),(s2,'<b>unpack</b>：byte 拆回數字（tuple）'),(s3,'格式要跟 pack <b>一模一樣</b>'),(s4,'不滿 1 byte → <b>自己先拼</b>')]

cards=[
 ("02-1-endianness","Endianness","byte 先放哪一端？","01 / 03","Big-Endian 大的先放、Little-Endian 小的先放；網路一律用 Big-Endian。",c04,"▶ 下一張：看懂 0x","P.01"),
 ("02-2-endianness-hex","看懂 0x","bit、byte 與十六進位","02 / 03","1 byte = 8 bit = 2 個十六進位符號；每兩個符號切一刀，就知道幾個 byte。",c05,"▶ 下一張：Python struct","P.02"),
 ("02-3-endianness-struct","Python struct","數字 ⇄ byte","03 / 03","pack 把數字裝箱成 byte、unpack 拆回數字；格式開頭寫 ! 就是網路順序。",c06,"▶ Endianness 系列完","P.03"),
]
for name,t,sub,pg,summ,pan,foot,pno in cards:
    open(f"{OUT}/{name}.html","w",encoding="utf-8").write(comic(t,sub,pg,summ,pan,foot,pno))

# ---------- cover ----------
hero=f'''<svg width="1080" height="430" viewBox="0 0 1080 430">
{person(170,230,1,shirt=Y,mouth="o")}
{person(910,230,1,shirt="#fff",flip=True,mouth="smile")}
<g transform="translate(300,40)">{tag(0,0,480,"同一個數字 0x12345678",24,h=48)}</g>
<g transform="translate(330,110)">{tag(0,8,90,"Big",20,h=50)}{row(100,0,["12","34","56","78"],w=80,h=66,fills=[Y,"#fff","#fff","#fff"],fs=30)}</g>
<g transform="translate(330,200)">{tag(0,8,90,"Little",18,h=50)}{row(100,0,["78","56","34","12"],w=80,h=66,fills=[Y,"#fff","#fff","#fff"],fs=30)}</g>
<text x="540" y="318" text-anchor="middle" font-size="64" font-weight="900" fill="{R}" font-family="Noto Sans TC">?</text>
<rect x="300" y="345" width="480" height="64" fill="#111"/>
<text x="540" y="387" text-anchor="middle" font-size="26" font-weight="900" fill="{Y}" font-family="Noto Sans TC">順序不同，數字就讀錯！</text>
</svg>'''
COVER_CSS=P1_CSS+'''
.ttl h1{font-size:96px}
.ch{display:flex;flex-direction:column;gap:22px;padding:10px 48px 0}
.ch div{border:5px solid #111;background:#fff;display:grid;grid-template-columns:90px 1fr auto;align-items:center;min-height:128px}
.ch .n{background:#111;color:#ffd400;font-family:'JetBrains Mono';font-weight:800;font-size:34px;height:100%;display:grid;place-items:center}
.ch b{font-size:32px;font-weight:900;padding-left:20px}
.ch span{font-size:22px;color:#444;padding-right:22px;font-weight:500}
'''
cover_body=f'''<div class="band"><span>Endianness 使用說明書</span><span>全 3 章</span></div>
<div class="ttl"><small>Byte Order</small><h1><em>Endianness</em> 圖解</h1>
<p>數字的 byte 先放哪一端：像日期寫 <b>2026/12/03</b> 還是 <b>03/12/2026</b></p></div>
<div class="hero">{hero}</div>
<div class="ch">
<div><span class="n">01</span><b>byte 先放哪一端？</b><span>Big・Little・網路順序</span></div>
<div><span class="n">02</span><b>看懂 0x</b><span>bit・byte・十六進位</span></div>
<div><span class="n">03</span><b>Python struct</b><span>pack・unpack・!</span></div>
</div>
<div class="foot"><span>往右滑，開始看 ▶</span><span class="pg">COVER</span></div>'''
open(f"{OUT}/02-0-endianness-cover.html","w",encoding="utf-8").write(HEAD.replace('%T%','Endianness 圖解 封面').replace('%BG%',BG).replace('%CSS%',COVER_CSS).replace('%BODY%',cover_body))
print("ok")
