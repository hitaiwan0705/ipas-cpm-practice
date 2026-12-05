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
specs = ["5PB 3/4","5PB 4/4","5PB 5/4","5PB 6/4","5PB 7/4",
 "5R 5/2","5R 5/4","5R 5/6","5R 5/8","5R 5/10",
 "5Y 8/10","5Y 5/10","5Y 8/4","5GY 8/10",
 "5Y 4/6","5R 6/6","5G 5/6","5PB 7/6","5P 8/4","5P 3/6",
 "5BG 3/6","5BG 4/6","5BG 5/6","5BG 6/6","5BG 7/6","5BG 5/4","10G 5/6","5BG 5.5/6",
 "5Y 8/4","10YR 7/4","5GY 8/4","5Y 9/2","5Y 7/6","5Y 4/4","5PB 8/4","5RP 8/4","N 9","N 3","5Y 8/12",
 "5B 3/4","5R 5/12","5R 4/12"]
out={}
for s in specs:
    try:
        if s.startswith("N"):
            v=float(s.split()[1]); rgb=munsell(f"N{v}")
        else: rgb=munsell(s)
        h,o=hexof(rgb); out[s]=h; print(s,h,"OOG" if o else "")
    except Exception as e: print(s,"ERR",e)
for L,a,b in [(60,-30,30),(60,30,-30),(60,30,30),(60,-30,-30)]:
    h,o=hexof(lab(L,a,b)); out[f"LAB {L},{a},{b}"]=h; print(L,a,b,h,"OOG" if o else "")
json.dump(out,open("chips.json","w"),ensure_ascii=False,indent=1)
