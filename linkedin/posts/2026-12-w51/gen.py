import html, sys
BASE = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:#07090d;font-family:'DejaVu Sans',Arial,sans-serif;color:#e6edf3;position:relative;overflow:hidden}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(0,255,140,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(0,255,140,.05) 1px,transparent 1px);background-size:40px 40px}
.glow{position:absolute;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,ACCENTA,transparent 65%);top:-250px;right:-300px}
.wrap{position:relative;padding:80px}
.tag{display:inline-block;background:ACCENT;color:#fff;font-weight:800;font-size:28px;letter-spacing:4px;padding:14px 28px;border-radius:6px}
.live{display:inline-block;margin-left:18px;color:ACCENT;font-size:26px;font-weight:700;letter-spacing:3px}
h1{font-size:HSIZEpx;line-height:1.04;font-weight:900;margin-top:56px;letter-spacing:-2px}
h1 span{color:ACCENT}
.sub{font-size:40px;color:#9fb0c0;margin-top:28px;line-height:1.3}
.box{margin-top:54px;border:2px solid #1f2a36;background:rgba(13,18,25,.85);border-radius:16px;padding:36px 44px;font-family:'DejaVu Sans Mono',monospace;font-size:31px;line-height:1.75}
.k{color:#00ff8c}.r{color:#ff5a6e}.y{color:#ffd166}
.foot{position:absolute;bottom:70px;left:80px;right:80px;display:flex;justify-content:space-between;font-size:30px;color:#9fb0c0}
.foot b{color:#00ff8c}
.num{position:absolute;top:84px;right:80px;font-size:28px;color:#5f7a94;font-family:'DejaVu Sans Mono',monospace}
</style></head><body><div class="grid"></div><div class="glow"></div>
NUM<div class="wrap"><span class="tag">TAG</span><span class="live">LIVE</span>
<h1>H1</h1><div class="sub">SUB</div>BOX</div>
<div class="foot"><span>Mohamed Abo Elnour</span><span><b>Follow</b> FOOT</span></div></body></html>"""
COL = {'red':('#ff2846','rgba(255,40,70,.28)'),'blue':('#1f8bff','rgba(0,140,255,.28)'),'amber':('#ff9f1c','rgba(255,159,28,.25)'),'green':('#00c46a','rgba(0,196,106,.22)')}
def card(out, tag, live, h1, sub, rows, foot, color='red', hsize=104, num=''):
    a, ga = COL[color]
    box = ''
    if rows:
        box = '<div class="box">' + ''.join(f'<div><span class="k">$</span> {k.ljust(10).replace(" ","&nbsp;")} <span class="{c}">{v}</span></div>' for k,v,c in rows) + '</div>'
    s = (BASE.replace('ACCENTA', ga).replace('ACCENT', a).replace('HSIZE', str(hsize))
         .replace('TAG', tag).replace('LIVE', live).replace('H1', h1).replace('SUB', sub)
         .replace('BOX', box).replace('FOOT', foot).replace('NUM', f'<div class="num">{num}</div>' if num else ''))
    open(out, 'w').write(s)
