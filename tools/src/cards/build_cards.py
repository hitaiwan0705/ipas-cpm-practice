import json
from locus import LOCUS,px,py,path
s=open('devices.tpl.html').read()
grid=[];axis=[]
for i in range(0,9):
    v=i/10; grid.append(f'<line x1="{px(v)}" y1="{py(0)}" x2="{px(v)}" y2="{py(0.9)}"/>'); axis.append(f'<text x="{px(v)}" y="{py(0)+14}" text-anchor="middle">{v:.1f}</text>')
for i in range(0,10):
    v=i/10; grid.append(f'<line x1="{px(0)}" y1="{py(v)}" x2="{px(0.8)}" y2="{py(v)}"/>'); axis.append(f'<text x="{px(0)-6}" y="{py(v)+3}" text-anchor="end">{v:.1f}</text>')
axis.append(f'<text x="{px(0.8)}" y="{py(0)+28}" text-anchor="end" font-size="11">x</text><text x="{px(0)-6}" y="{py(0.9)-6}" font-size="11">y</text>')
wl=[]
off={460:(-28,6),470:(-28,4),480:(-28,4),490:(6,4),500:(6,4),510:(6,6),520:(4,-8),540:(8,-4),560:(8,-2),580:(8,0),600:(8,2),620:(8,4),700:(6,10),380:(-26,4)}
for w,x,y in LOCUS:
    if w in off:
        dx,dy=off[w]; wl.append(f'<circle cx="{px(x)}" cy="{py(y)}" r="2" fill="#30343A"/><text x="{px(x)+dx}" y="{py(y)+dy}">{w}</text>')
a,b=LOCUS[-1],LOCUS[0]
rep={'{{GRID}}':''.join(grid),'{{AXIS}}':''.join(axis),'{{LOCUS}}':path(),'{{WL}}':''.join(wl),
 '{{PL_X1}}':str(px(a[1])),'{{PL_Y1}}':str(py(a[2])),'{{PL_X2}}':str(px(b[1])),'{{PL_Y2}}':str(py(b[2])),
 '{{PL_TX}}':str(px(0.44)),'{{PL_TY}}':str(py(0.06)),
 '{{SRGB}}':' '.join(f'{px(x)},{py(y)}' for x,y in [(0.64,0.33),(0.30,0.60),(0.15,0.06)]),
 '{{SRGB_TX}}':str(px(0.33)),'{{SRGB_TY}}':str(py(0.52)),
 '{{W_X}}':str(px(0.3127)),'{{W_Y}}':str(py(0.329)),'{{W_TX}}':str(px(0.3127)+8),'{{W_TY}}':str(py(0.329)+14),
 '{{LOCUS_JSON}}':json.dumps([list(t) for t in LOCUS])}
for k,v in rep.items(): s=s.replace(k,v)
assert '{{' not in s
open('/home/claude/ipas-cpm-practice/devices.html','w').write(s); print('ok',len(s))
