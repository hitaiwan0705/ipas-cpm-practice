import math, colour, numpy as np, sys
sys.path.insert(0,'.')
from items import A,B,C
print("A11", math.sqrt(2**2+3**2+4**2))
print("A13", 100/150, 100/60)
print("A19", 250*(2/1)**2, 250*(2/0.5)**2, 250*(2/1.41)**2)
print("B5", math.hypot(25,25), math.degrees(math.atan2(25,-25))%360)
print("B8", (5*12)/(3*4))
print("D13", math.hypot(0,-40), math.degrees(math.atan2(-40,0))%360)
print("D19", math.sqrt(2))
def lab(h):
    rgb=np.array([int(h[i:i+2],16) for i in (1,3,5)])/255
    return colour.XYZ_to_Lab(colour.sRGB_to_XYZ(rgb))
for it in B:
    if it.get('type')=='order' and it['chips']:
        print(it['id'], [(c['label'], round(lab(c['hex'])[0],1), round(math.hypot(*lab(c['hex'])[1:]),1)) for c in it['chips']])
