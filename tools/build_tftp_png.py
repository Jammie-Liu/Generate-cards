import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from png_parts import *
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","png","tftp","src")
GRAY="#cfcfcf"

def tag(x,y,w,text,fs=20,bg="#111",fg=Y):
    return f'<rect x="{x}" y="{y}" width="{w}" height="40" fill="{bg}"/><text x="{x+w/2}" y="{y+28}" text-anchor="middle" font-family="JetBrains Mono" font-weight="800" font-size="{fs}" fill="{fg}">{text}</text>'
def arrow(x1,y1,x2,y2,color="#111",w=5,dash=""):
    import math
    a=math.atan2(y2-y1,x2-x1); hx=x2-14*math.cos(a); hy=y2-14*math.sin(a)
    l1=(hx-8*math.sin(a),hy+8*math.cos(a)); l2=(hx+8*math.sin(a),hy-8*math.cos(a))
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{hx}" y2="{hy}" stroke="{color}" stroke-width="{w}"{d}/><path d="M{x2} {y2} L{l1[0]} {l1[1]} L{l2[0]} {l2[1]}Z" fill="{color}"/>'
def txt(x,y,t,fs=22,color="#111",anchor="middle",font="Noto Sans TC",w=900):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" font-weight="{w}" font-size="{fs}" fill="{color}">{t}</text>'
def sign(x,y,w,text,sub=""):
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="{56 if sub else 42}" fill="#111" stroke="#111" stroke-width="4"/>'
            +txt(x+w/2,y+28,text,22,Y)+(txt(x+w/2,y+50,sub,16,"#fff","middle","JetBrains Mono",700) if sub else '')+'</g>')
def locker(x,y,s=1,open_=False):
    cells=''.join(f'<rect x="{6+c*36}" y="{6+r*32}" width="30" height="26" fill="{Y if (r,c)==(1,1) else "#fff"}" stroke="#111" stroke-width="3"/>' for r in range(3) for c in range(3))
    door=f'<path d="M72 38 L96 30 L96 62 L72 64Z" fill="#fff" stroke="#111" stroke-width="3"/>' if open_ else ''
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="114" height="104" fill="#fff" stroke="#111" stroke-width="5"/>{cells}{door}</g>'
def odo(x,y,a,b):
    return (f'<g transform="translate({x},{y})"><rect x="0" y="0" width="150" height="62" fill="#111"/>'+txt(75,43,a,30,Y,font="JetBrains Mono",w=800)
            +arrow(165,31,205,31)+f'<rect x="220" y="0" width="150" height="62" fill="#fff" stroke="#111" stroke-width="5"/>'+txt(295,43,b,30,"#111",font="JetBrains Mono",w=800)+'</g>')
def sweat(x,y):
    return f'<path d="M{x} {y} q8 14 0 20 q-8 -6 0 -20Z" fill="#7cc8ff" stroke="#111" stroke-width="3"/>'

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

L,Rx,PY=90,380,205   # left/right person positions
# ---------- 01 ----------
c01=[(p1,'先發 <b>RRQ</b>：「我要讀這個檔」'),(p2,'傳一塊，等一個 <b>ACK</b>'),(p3,'封包掉了沒回應 → <b>逾時重傳</b>'),(p4,'收到 <b>不滿 512</b> 的塊 = 結束')]
# ---------- 02 ----------
a1=pv(person(L,PY,0.72,shirt=Y,mouth="flat")+person(Rx,PY,0.72,shirt="#fff",flip=True,mouth="o")+sweat(415,150)
     +tag(14,14,130,"DATA 5")+clock(410,46,26)
     +f'<g transform="translate(150,118)"><rect x="0" y="0" width="150" height="44" rx="22" fill="{GRAY}" stroke="#111" stroke-width="4"/>'+txt(75,30,"ACK 5 塞車中…",19)+'</g>'
     +arrow(330,180,150,180,"#111",4,"8 6")
     +bubble(150,300,200,50,"沒回？重傳！",tail="right",fs=22,color=R))
a2=pv(person(L,PY,0.72,shirt=Y,mouth="o")+person(Rx,PY,0.72,shirt="#fff",flip=True,mouth="smile")
     +page(200,140,"第 6 頁",-8,0.8)+page(270,150,"第 6 頁",8,0.8)
     +txt(235,230,"×2",44,R)
     +bubble(14,10,230,54,"又是第 6 頁？",tail="left",fill="#fff",fs=24)
     +tag(300,18,150,"ACK 5 ×2",18))
a3=pv(person(L,PY,0.72,shirt=Y,mouth="smile")+person(Rx,PY,0.72,shirt="#fff",flip=True,mouth="flat")
     +f'<g transform="translate(150,120)"><rect x="0" y="0" width="140" height="44" rx="22" fill="#fff" stroke="#111" stroke-width="4"/>'+txt(70,30,"重複 ACK 5",19)+'<path d="M6 6 L134 38" stroke="'+R+'" stroke-width="7" stroke-linecap="round"/></g>'
     +clock(425,40,24)
     +bubble(140,10,240,54,"只看計時器！",tail="right",fill=Y,fs=24))
a4=pv(odo(50,40,"FF FF","00 00")+txt(125,128,"65535",20,"#555",font="JetBrains Mono",w=700)+txt(345,128,"0",20,"#555",font="JetBrains Mono",w=700)
     +person(L,PY+40,0.6,shirt=Y,mouth="o")
     +f'<g transform="translate(180,170)"><rect x="0" y="0" width="270" height="150" fill="#fff" stroke="#111" stroke-width="4"/>'
     +txt(135,40,"編號只有 2 byte",22)+txt(135,82,"512 × 65535",26,"#111",font="JetBrains Mono",w=800)+f'<rect x="60" y="100" width="150" height="36" fill="{Y}"/>'+txt(135,127,"≈ 32 MB",24)+'</g>')
c02=[(a1,'ACK <b>遲到</b>，計時器先響 → 重傳'),(a2,'遲到的 ACK 也照送 → <b>每塊傳兩次</b>'),(a3,'解法：<b>重複的 ACK 不理</b>'),(a4,'65535 之後 <b>從 0 重來</b>（roll-over）')]
# ---------- 03 ----------
b1=pv(person(L,PY,0.72,shirt=Y,mouth="smile")+person(Rx,PY,0.72,shirt="#fff",flip=True,mouth="smile",hair="#555")
      +sign(300,14,150,"總機","port 69")
      +bubble(14,10,240,60,"我要讀 a.txt",tail="left",fs=26)+tag(40,84,110,"RRQ"))
b2=pv(person(L,PY,0.72,shirt=Y,mouth="smile")+person(Rx,PY,0.72,shirt=GRAY,flip=True,mouth="smile",hair="#7a4b2a")
      +sign(290,14,160,"專員","port 50123")
      +page(235,150,"DATA",-6,0.8)+arrow(300,150,280,150)+arrow(190,150,160,150)
      +bubble(14,10,230,54,"之後跟我傳！",tail="left",fill="#fff",fs=24).replace('<text','<text',1)
      +tag(40,80,130,"TID",22))
b2=pv(person(L,PY,0.72,shirt=Y,mouth="smile")+person(Rx,PY,0.72,shirt=GRAY,flip=True,mouth="smile",hair="#7a4b2a")
      +sign(290,14,160,"專員","port 50123")
      +page(235,150,"DATA",-6,0.8)+arrow(300,150,282,150)+arrow(190,150,162,150)
      +tag(14,14,250,"69 空出來接下一位",18,"#555","#fff"))
b3=pv(person(L,PY,0.72,shirt="#555",mouth="flat",hair="#111")+person(Rx,PY,0.72,shirt=GRAY,flip=True,mouth="flat",hair="#7a4b2a")
      +txt(80,60,"？",50,"#555")+tag(14,90,150,"錯的 port",18,"#555","#fff")
      +arrow(170,150,290,150)
      +bubble(200,10,250,60,"ERROR 5",tail="right",fill="#fff",fs=28,color=R)
      +txt(330,96,"Unknown TID",18,"#111",font="JetBrains Mono",w=700))
b4=pv(locker(40,90,1.3,open_=True)+person(Rx,PY,0.72,shirt="#555",flip=True,mouth="smile",hair="#111")
      +bubble(230,10,220,54,"沒鎖耶～",tail="right",fill="#fff",fs=24)
      +f'<g transform="translate(20,30)">'+tag(0,0,170,"⚠ 沒帳密",20,R,"#fff")+'</g>')
c03=[(b1,'Server 在 <b>port 69</b> 接請求（總機）'),(b2,'開<b>新 port</b> 傳檔，這對 port 叫 <b>TID</b>'),(b3,'錯的 port 寄來 → 回 <b>ERROR 5</b>'),(b4,'沒帳密 → 只在<b>內網</b>用、關掉寫入')]

cards=[
 ("01-1-tftp","TFTP","最陽春的檔案傳輸協定","01 / 03","UDP、免登入、只能讀寫；檔案切成 512 bytes 一塊，傳一塊等一個 ACK。",c01,"▶ 下一張：TFTP 的兩個坑","P.01"),
 ("01-2-tftp-pitfalls","TFTP 的兩個坑","重複傳送與編號用完","02 / 03","ACK 遲到會讓每塊傳兩次；編號只有 2 byte，65535 之後從 0 重來。",c02,"▶ 下一張：門牌與出錯處理","P.02"),
 ("01-3-tftp-port-error","TFTP 的門牌","Port 69、TID、錯誤碼","03 / 03","port 69 接請求、新 port 傳檔；出錯回 ERROR；沒帳密只適合內網。",c03,"▶ TFTP 系列完","P.03"),
]
for name,t,sub,pg,summ,pan,foot,pno in cards:
    open(f"{OUT}/{name}.html","w",encoding="utf-8").write(comic(t,sub,pg,summ,pan,foot,pno))

# ---------- cover ----------
COVER_CSS=P1_CSS+'''
.ttl h1{font-size:96px}
.ch{display:flex;flex-direction:column;gap:22px;padding:10px 48px 0}
.ch div{border:5px solid #111;background:#fff;display:grid;grid-template-columns:90px 1fr auto;align-items:center;min-height:128px}
.ch .n{background:#111;color:#ffd400;font-family:'JetBrains Mono';font-weight:800;font-size:34px;height:100%;display:grid;place-items:center}
.ch b{font-size:32px;font-weight:900;padding-left:20px}
.ch span{font-size:22px;color:#444;padding-right:22px;font-weight:500}
'''
cover_body=f'''<div class="band"><span>TFTP 使用說明書</span><span>全 3 章</span></div>
<div class="ttl"><small>Trivial File Transfer Protocol</small><h1><em>TFTP</em> 圖解</h1>
<p>最陽春的檔案傳輸協定：像用 LINE 把小說<b>一頁一頁</b>傳給朋友</p></div>
<div class="hero">{hero}</div>
<div class="ch">
<div><span class="n">01</span><b>TFTP 怎麼傳檔</b><span>UDP・512 bytes・ACK</span></div>
<div><span class="n">02</span><b>TFTP 的兩個坑</b><span>重複傳送・編號用完</span></div>
<div><span class="n">03</span><b>TFTP 的門牌</b><span>Port 69・TID・錯誤碼</span></div>
</div>
<div class="foot"><span>往右滑，開始看 ▶</span><span class="pg">COVER</span></div>'''
open(f"{OUT}/01-0-tftp-cover.html","w",encoding="utf-8").write(HEAD.replace('%T%','TFTP 圖解 封面').replace('%BG%',BG).replace('%CSS%',COVER_CSS).replace('%BODY%',cover_body))
print("ok")
