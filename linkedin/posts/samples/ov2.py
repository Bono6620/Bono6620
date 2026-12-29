import sys
img,out,tag,h,sub,d=sys.argv[1:7]
open(out,'w').write(f'''<html dir="{d}"><body style="margin:0;width:1080px;height:1350px;position:relative;font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;overflow:hidden">
<img src="{img}" style="position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover">
<div style="position:absolute;inset:0;background:linear-gradient(to bottom,rgba(0,0,0,.55) 0%,rgba(0,0,0,0) 25%,rgba(0,0,0,0) 50%,rgba(0,0,0,.92) 78%)"></div>
<div style="position:absolute;top:50px;{'right' if d=='rtl' else 'left'}:60px;background:#e11d2e;color:#fff;font-weight:800;font-size:34px;padding:10px 26px;border-radius:8px;direction:ltr">{tag}</div>
<div style="position:absolute;bottom:150px;left:60px;right:60px;color:#fff;font-weight:900;font-size:76px;line-height:1.2;text-shadow:0 4px 20px #000">{h}</div>
<div style="position:absolute;bottom:80px;left:60px;right:60px;color:#4ade80;font-size:34px;font-weight:700">{sub}</div>
</body></html>''')
