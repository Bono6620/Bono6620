# v2 cinematic hacker scene, pure HTML/CSS/SVG/canvas.
# usage: python3 scene2.py out.html icon accent "TAG" "headline" "footer" rtl|ltr "SCREEN TEXT" [seed]
import sys,random
out,icon,acc,tag,h,foot,d,scr=sys.argv[1:9]; seed=int(sys.argv[9]) if len(sys.argv)>9 else 7
A={'red':'#ff2440','green':'#1dff7a','amber':'#ffae1a','blue':'#2f9bff','purple':'#b45cff'}[acc]
R=random.Random(seed)
ICONS={
'windows':'<g fill="none" stroke="ACC" stroke-width="9"><rect x="-95" y="-95" width="85" height="85"/><rect x="10" y="-95" width="85" height="85"/><rect x="-95" y="10" width="85" height="85"/><rect x="10" y="10" width="85" height="85"/></g><path d="M-18 -125 L12 -35 L-22 18 L16 125" stroke="#fff" stroke-width="7" fill="none"/>',
'cloud':'<path d="M-130 50 a60 60 0 0 1 18-115 a82 82 0 0 1 155-18 a65 65 0 0 1 78 82 a52 52 0 0 1-18 51z" fill="none" stroke="ACC" stroke-width="9"/><path d="M-8 -82 L18 -18 L-12 26 L8 58" stroke="#fff" stroke-width="6" fill="none"/>'+''.join(f'<rect x="{x}" y="{80+(x*7)%40}" width="7" height="{26+(x*3)%36}" fill="ACC"/>' for x in range(-105,115,20)),
'phone':'<rect x="-65" y="-120" width="130" height="240" rx="20" fill="none" stroke="ACC" stroke-width="9"/><rect x="-22" y="-107" width="44" height="9" rx="4" fill="ACC"/><path d="M-42 -55 H42 M-42 -28 H25 M-42 -1 H38" stroke="ACC" stroke-width="7" opacity=".6"/><path d="M0 30 L-28 82 L28 82 Z" fill="none" stroke="#fff" stroke-width="6"/><path d="M0 48 V66" stroke="#fff" stroke-width="6"/>',
'lock':'<rect x="-85" y="-15" width="170" height="125" rx="14" fill="none" stroke="ACC" stroke-width="10"/><path d="M-50 -15 V-58 a50 50 0 0 1 100 0 V-15" fill="none" stroke="ACC" stroke-width="10"/><circle cx="0" cy="38" r="15" fill="ACC"/><rect x="-5" y="42" width="10" height="34" fill="ACC"/>',
'firewall':''.join(f'<rect x="{-130+(r%2)*30+c*60}" y="{-100+r*42}" width="54" height="34" fill="none" stroke="ACC" stroke-width="5"/>' for r in range(5) for c in range(4) if -130+(r%2)*30+c*60<110)+'<path d="M-140 40 L145 -40" stroke="#fff" stroke-width="8"/>',
'terminal':'<rect x="-145" y="-100" width="290" height="200" rx="10" fill="none" stroke="ACC" stroke-width="9"/><path d="M-110 -50 L-68 -15 L-110 20" stroke="ACC" stroke-width="10" fill="none"/><rect x="-52" y="8" width="80" height="12" fill="ACC"/>',
'linux':'<ellipse cx="0" cy="25" rx="70" ry="90" fill="none" stroke="ACC" stroke-width="9"/><ellipse cx="0" cy="40" rx="42" ry="60" fill="none" stroke="ACC" stroke-width="5" opacity=".6"/><circle cx="-20" cy="-30" r="8" fill="ACC"/><circle cx="20" cy="-30" r="8" fill="ACC"/><path d="M-15 -10 L0 2 L15 -10 Z" fill="#fff"/><path d="M-60 110 h45 M15 110 h45" stroke="ACC" stroke-width="12"/>',
}
ic=ICONS[icon].replace('ACC',A)
def codeblock(w,n,cols):
  s='';y=26
  for i in range(n):
    x=14+R.choice([0,0,22,44,66]);
    while x<w-30:
      L=R.randint(20,90);
      if x+L>w-14: break
      s+=f'<rect x="{x}" y="{y}" width="{L}" height="7" rx="3" fill="{R.choice(cols)}" opacity="{R.uniform(.45,.95):.2f}"/>';x+=L+R.randint(8,18)
      if R.random()<.35: break
    y+=17
  return s
side='right' if d=='rtl' else 'left'; oside='left' if d=='rtl' else 'right'
html=f'''<html><head><style>
body{{margin:0;width:1080px;height:1350px;overflow:hidden;position:relative;background:#010302;font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif}}
.abs{{position:absolute}} .mono{{font-family:'DejaVu Sans Mono',monospace}}
</style></head><body>
<div class="abs" style="inset:0;background:radial-gradient(ellipse 80% 55% at 50% 30%,#0b1f15 0%,#040b07 55%,#010201 100%)"></div>
<canvas id="rain" width="1080" height="1350" class="abs" style="inset:0;opacity:.55"></canvas>
<div class="abs" style="left:50%;top:330px;width:1400px;height:900px;transform:translate(-50%,-50%);background:radial-gradient(ellipse,{A}50 0%,{A}1c 35%,transparent 65%)"></div>
<!-- side monitors -->
<div class="abs" style="left:-40px;top:250px;width:330px;height:250px;transform:perspective(900px) rotateY(32deg);border-radius:10px;background:#03100a;border:3px solid #1dff7a55;box-shadow:0 0 50px #1dff7a33;overflow:hidden">
<svg width="330" height="250">{codeblock(330,13,['#1dff7a','#1dff7a','#7dffb8',A])}</svg></div>
<div class="abs" style="right:-40px;top:250px;width:330px;height:250px;transform:perspective(900px) rotateY(-32deg);border-radius:10px;background:#03100a;border:3px solid #1dff7a55;box-shadow:0 0 50px #1dff7a33;overflow:hidden">
<svg width="330" height="250">{codeblock(330,13,['#1dff7a','#7dffb8',A,'#e8fff2'])}</svg></div>
<!-- main monitor -->
<div class="abs" style="left:250px;top:150px;width:580px;height:380px;border-radius:12px;background:linear-gradient(165deg,#0a1a12,#020604);border:4px solid {A};box-shadow:0 0 0 10px #050505,0 0 120px {A}aa,inset 0 0 80px {A}40;overflow:hidden">
<div class="abs mono" style="left:0;right:0;top:0;height:40px;background:{A};color:#000;font-weight:900;font-size:20px;letter-spacing:3px;display:flex;align-items:center;justify-content:center">⚠ {scr}</div>
<svg class="abs" style="left:0;top:40px" width="580" height="340"><defs><filter id="gl"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<g transform="translate(290 150)" filter="url(#gl)">{ic}</g>
<g transform="translate(296 150)" opacity=".35" style="mix-blend-mode:screen"><g style="filter:hue-rotate(160deg)">{ic.replace(A,'#00e5ff')}</g></g>
<rect x="60" y="300" width="460" height="10" rx="5" fill="#ffffff18"/><rect x="60" y="300" width="{R.randint(260,420)}" height="10" rx="5" fill="{A}"/>
</svg>
<div class="abs" style="inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.28) 0 2px,transparent 2px 5px)"></div>
<div class="abs" style="left:0;right:0;top:{R.randint(120,260)}px;height:14px;background:{A}44;mix-blend-mode:screen"></div>
</div>
<div class="abs" style="left:500px;top:530px;width:80px;height:60px;background:linear-gradient(#111,#050505)"></div>
<!-- desk + light spill -->
<div class="abs" style="left:0;right:0;top:585px;height:200px;background:linear-gradient(#0d0f0e,#030303)"></div>
<div class="abs" style="left:160px;right:160px;top:585px;height:180px;background:radial-gradient(ellipse 60% 70% at 50% 0%,{A}55,transparent 70%)"></div>
<!-- person from behind -->
<svg class="abs" style="left:0;top:0" width="1080" height="1350">
<defs>
<linearGradient id="rimL" x1="0" x2="1"><stop offset="0" stop-color="#1dff7a"/><stop offset=".12" stop-color="#1dff7a" stop-opacity="0"/></linearGradient>
<linearGradient id="rimR" x1="1" x2="0"><stop offset="0" stop-color="{A}"/><stop offset=".12" stop-color="{A}" stop-opacity="0"/></linearGradient>
<radialGradient id="cloth" cx=".5" cy=".15" r=".9"><stop offset="0" stop-color="#1a1d1c"/><stop offset=".5" stop-color="#0a0b0b"/><stop offset="1" stop-color="#020202"/></radialGradient>
</defs>
<path id="body" d="M540 545 C 470 545 425 585 410 640 C 398 690 400 745 418 790 C 425 808 430 820 428 832 C 360 850 250 885 190 950 C 135 1010 110 1120 95 1350 L 985 1350 C 970 1120 945 1010 890 950 C 830 885 720 850 652 832 C 650 820 655 808 662 790 C 680 745 682 690 670 640 C 655 585 610 545 540 545 Z" fill="url(#cloth)"/>
<use href="#body" fill="url(#rimL)" opacity=".55"/><use href="#body" fill="url(#rimR)" opacity=".65"/>
<path d="M540 545 C 470 545 425 585 410 640 C 398 690 400 745 418 790" fill="none" stroke="#1dff7a" stroke-width="4" opacity=".8"/>
<path d="M540 545 C 610 545 655 585 670 640 C 682 690 680 745 662 790" fill="none" stroke="{A}" stroke-width="4" opacity=".9"/>
<path d="M190 950 C 250 885 360 850 428 832" fill="none" stroke="#1dff7a" stroke-width="3" opacity=".5"/>
<path d="M890 950 C 830 885 720 850 652 832" fill="none" stroke="{A}" stroke-width="3" opacity=".6"/>
<path d="M540 560 C 500 600 495 700 515 820" fill="none" stroke="#000" stroke-width="5" opacity=".6"/>
<path d="M470 850 C 500 880 580 880 610 850" fill="none" stroke="#000" stroke-width="4" opacity=".5"/>
</svg>
<canvas id="grain" width="540" height="675" class="abs" style="inset:0;width:1080px;height:1350px;opacity:.09;mix-blend-mode:screen"></canvas>
<div class="abs" style="inset:0;background:linear-gradient(to bottom,rgba(0,0,0,.55),transparent 14%,transparent 66%,rgba(0,0,0,.82) 84%,rgba(0,0,0,.95))"></div>
<div class="abs" style="inset:0;box-shadow:inset 0 0 260px #000"></div>
<div class="abs" style="top:46px;{side}:56px;display:flex;gap:12px;direction:ltr">
 <div style="background:{A};color:#000;font-weight:900;font-size:30px;padding:9px 22px;border-radius:6px;letter-spacing:1px">{tag}</div></div>
<div class="abs mono" style="top:58px;{oside}:56px;color:#e8fff2;font-size:22px;opacity:.85;direction:ltr"><span style="color:{A}">●</span> LIVE</div>
<div class="abs" style="bottom:148px;left:60px;right:60px;direction:{d};color:#fff;font-weight:900;font-size:76px;line-height:1.16;text-shadow:3px 0 0 {A}66,-3px 0 0 #00e5ff44,0 6px 28px #000">{h}</div>
<div class="abs" style="bottom:118px;{side}:60px;width:140px;height:6px;background:{A};border-radius:3px"></div>
<div class="abs" style="bottom:62px;left:60px;right:60px;direction:{d};color:#e8fff2;font-size:30px;font-weight:700">{foot}</div>
<script>
let s={seed};function r(){{s=(s*16807)%2147483647;return s/2147483647}}
const c=document.getElementById('rain').getContext('2d');c.font='20px monospace';
const ch='01アイウエオカキクケコサシスセソ<>/{{}}$#=;ABCDEF';
for(let x=0;x<1080;x+=22){{let y0=r()*1350,len=6+r()*28;for(let i=0;i<len;i++){{let y=(y0+i*24)%1350;c.fillStyle=i==len-1?'rgba(210,255,225,.85)':'rgba(29,255,122,'+((i/len)*.4)+')';c.fillText(ch[Math.floor(r()*ch.length)],x,y)}}}}
const g=document.getElementById('grain').getContext('2d');const im=g.createImageData(540,675);
for(let i=0;i<im.data.length;i+=4){{const v=r()*255;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=255}}g.putImageData(im,0,0);
</script>
</body></html>'''
open(out,'w').write(html)
