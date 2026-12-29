# Hacker-movie style scene, pure HTML/CSS/SVG (no external image tools).
# usage: python3 scene.py out.html <icon> <accent> "<TAG>" "<headline>" "<footer>" <rtl|ltr> [seed]
import sys
out,icon,acc,tag,h,foot,d=sys.argv[1:8]; seed=int(sys.argv[8]) if len(sys.argv)>8 else 7
A={'red':'#ff2a3d','green':'#22ff88','amber':'#ffb020','blue':'#3da5ff'}[acc]
ICONS={
'windows':'<g fill="none" stroke="ACC" stroke-width="10"><rect x="-110" y="-110" width="100" height="100"/><rect x="10" y="-110" width="100" height="100"/><rect x="-110" y="10" width="100" height="100"/><rect x="10" y="10" width="100" height="100"/></g><path d="M-20 -140 L15 -40 L-25 20 L20 140" stroke="#fff" stroke-width="8" fill="none"/>',
'cloud':'<path d="M-150 60 a70 70 0 0 1 20-135 a95 95 0 0 1 180-20 a75 75 0 0 1 90 95 a60 60 0 0 1-20 60z" fill="none" stroke="ACC" stroke-width="10"/><path d="M-10 -95 L20 -20 L-15 30 L10 70" stroke="#fff" stroke-width="7" fill="none"/>'+''.join(f'<rect x="{x}" y="{90+(x*7)%60}" width="8" height="{30+(x*3)%40}" fill="ACC" opacity=".8"/>' for x in range(-120,130,22)),
'phone':'<rect x="-75" y="-140" width="150" height="280" rx="24" fill="none" stroke="ACC" stroke-width="10"/><rect x="-25" y="-125" width="50" height="10" rx="5" fill="ACC"/><path d="M-50 -60 L50 -60 M-50 -30 L30 -30 M-50 0 L45 0 M-50 30 L20 30" stroke="ACC" stroke-width="8" opacity=".7"/><path d="M0 50 L-30 105 L30 105 Z" fill="none" stroke="#fff" stroke-width="7"/><path d="M0 70 L0 88" stroke="#fff" stroke-width="7"/>',
'lock':'<rect x="-100" y="-20" width="200" height="150" rx="16" fill="none" stroke="ACC" stroke-width="12"/><path d="M-60 -20 V-70 a60 60 0 0 1 120 0 V-20" fill="none" stroke="ACC" stroke-width="12"/><circle cx="0" cy="45" r="18" fill="ACC"/><rect x="-6" y="50" width="12" height="40" fill="ACC"/>',
'firewall':''.join(f'<rect x="{-150+(r%2)*35+c*70}" y="{-120+r*48}" width="62" height="40" fill="none" stroke="ACC" stroke-width="6"/>' for r in range(5) for c in range(4) if -150+(r%2)*35+c*70<130)+'<path d="M-160 40 L170 -40" stroke="#fff" stroke-width="9"/>',
'terminal':'<rect x="-170" y="-120" width="340" height="240" rx="12" fill="none" stroke="ACC" stroke-width="10"/><path d="M-130 -60 L-80 -20 L-130 20" stroke="ACC" stroke-width="12" fill="none"/><rect x="-60" y="10" width="90" height="14" fill="ACC"/>',
'bug':'<ellipse cx="0" cy="20" rx="70" ry="95" fill="none" stroke="ACC" stroke-width="10"/><circle cx="0" cy="-95" r="38" fill="none" stroke="ACC" stroke-width="10"/><path d="M-70 -10 H-140 M70 -10 H140 M-65 50 H-135 M65 50 H135 M-55 100 L-115 140 M55 100 L115 140 M0 -75 V115" stroke="ACC" stroke-width="9"/>',
}
ic=ICONS[icon].replace('ACC',A)
side='right' if d=='rtl' else 'left'
html=f'''<html><body style="margin:0;width:1080px;height:1350px;background:radial-gradient(ellipse at 50% 55%,#0c2418 0%,#04100a 45%,#010302 80%);overflow:hidden;position:relative;font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif">
<canvas id="c" width="1080" height="1350" style="position:absolute;inset:0"></canvas>
<script>
let s={seed};function r(){{s=(s*16807)%2147483647;return s/2147483647}}
const c=document.getElementById('c').getContext('2d');c.font='22px monospace';
const ch='01アイウエオカキクケコサシスセソ<>/{{}}$#=;ABCDEF';
for(let x=0;x<1080;x+=24){{let y0=r()*1350,len=8+r()*30;for(let i=0;i<len;i++){{let y=y0+i*26;let a=(i/len);c.fillStyle=i==len-1?'rgba(200,255,220,.9)':'rgba(34,255,136,'+(a*.35)+')';c.fillText(ch[Math.floor(r()*ch.length)],x,y%1350)}}}}
</script>
<div style="position:absolute;left:50%;top:560px;width:1300px;height:1100px;transform:translate(-50%,-50%);background:radial-gradient(ellipse,{A}66 0%,{A}30 30%,transparent 62%)"></div>
<div style="position:absolute;left:190px;top:110px;width:700px;height:440px;border-radius:14px;background:linear-gradient(160deg,#07140d,#020604);border:3px solid {A}99;box-shadow:0 0 80px {A}88, inset 0 0 60px {A}33"></div>
<svg style="position:absolute;left:0;top:0" width="1080" height="1350">
<defs><filter id="g"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="rim" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{A}"/><stop offset=".5" stop-color="{A}" stop-opacity="0.15"/></linearGradient></defs>
<g transform="translate(540 330)" filter="url(#g)">{ic}</g>
<g opacity=".25">{''.join(f'<rect x="190" y="{110+i*9}" width="700" height="2" fill="#000"/>' for i in range(49))}</g>
<path d="M540 560 C 425 560 370 660 370 760 C 370 830 388 875 405 905 C 320 940 215 985 175 1100 L 140 1350 L 940 1350 L 905 1100 C 865 985 760 940 675 905 C 692 875 710 830 710 760 C 710 660 655 560 540 560 Z" fill="#010101"/>
<path d="M540 560 C 425 560 370 660 370 760 C 370 830 388 875 405 905 C 320 940 215 985 175 1100" fill="none" stroke="url(#rim)" stroke-width="7" opacity="1"/>
<path d="M540 560 C 655 560 710 660 710 760 C 710 830 692 875 675 905 C 760 940 865 985 905 1100" fill="none" stroke="url(#rim)" stroke-width="7" opacity="1"/>
<ellipse cx="540" cy="790" rx="95" ry="125" fill="#000"/>
</svg>
<div style="position:absolute;inset:0;background:linear-gradient(to bottom,rgba(0,0,0,.35),transparent 18%,transparent 68%,rgba(0,0,0,.85) 86%)"></div>
<div style="position:absolute;inset:0;box-shadow:inset 0 0 220px #000"></div>
<div style="position:absolute;top:44px;{side}:56px;background:{A};color:#000;font-weight:900;font-size:32px;padding:10px 24px;border-radius:6px;direction:ltr;letter-spacing:1px">{tag}</div>
<div style="position:absolute;bottom:150px;left:60px;right:60px;direction:{d};color:#fff;font-weight:900;font-size:74px;line-height:1.18;text-shadow:0 4px 24px #000">{h}</div>
<div style="position:absolute;bottom:78px;left:60px;right:60px;direction:{d};color:{A};font-size:32px;font-weight:700">{foot}</div>
</body></html>'''
open(out,'w').write(html)
