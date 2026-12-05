import colour, numpy as np, json, warnings
warnings.filterwarnings("ignore")
C = colour.CCS_ILLUMINANTS['CIE 1931 2 Degree Standard Observer']['C']
D65 = colour.CCS_ILLUMINANTS['CIE 1931 2 Degree Standard Observer']['D65']
def munsell(spec):
    xyY = colour.munsell_colour_to_xyY(spec)
    XYZ = colour.xyY_to_XYZ(xyY)
    rgb = colour.XYZ_to_sRGB(XYZ, illuminant=C, chromatic_adaptation_transform='Bradford')
    return rgb
def lab(L,a,b):
    XYZ = colour.Lab_to_XYZ([L,a,b], D65)
    return colour.XYZ_to_sRGB(XYZ, illuminant=D65)
def hexof(rgb):
    oog = bool(np.any(rgb<-0.01) or np.any(rgb>1.01))
    c = np.clip(rgb,0,1)
    return '#%02X%02X%02X'%tuple(int(round(v*255)) for v in c), oog

import math
def spec_hex(s):
    if s.startswith("LCh"):
        L_,C_,h_=[float(x) for x in s.split()[1].split("/")]
        rgb=lab(L_,C_*math.cos(math.radians(h_)),C_*math.sin(math.radians(h_)))
    elif s.startswith("N"):
        rgb=munsell("N"+s.split()[1])
    else:
        rgb=munsell(s)
    return hexof(rgb)
