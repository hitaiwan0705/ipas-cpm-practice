exec(open('chips.py').read().split("specs =")[0])
import json
out=json.load(open('chips.json'))
for s in ["5BG 3/4","5BG 4/4","5BG 5/4","5BG 6/4","5BG 7/4","5BG 5/2","10G 5/4","5BG 5.5/4","5BG 5/6","5Y 6/10","5Y 6/8","5Y 8/8"]:
    h,o=hexof(munsell(s)); out[s]=h; print(s,h,"OOG" if o else "")
for L,a,b in [(65,-25,25),(65,25,-25),(65,25,25),(65,-25,-25)]:
    h,o=hexof(lab(L,a,b)); out[f"LAB {L},{a},{b}"]=h; print(L,a,b,h,"OOG" if o else "")
json.dump(out,open("chips.json","w"),ensure_ascii=False,indent=1)
