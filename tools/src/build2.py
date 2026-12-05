import json, re, csv, sys, random
sys.path.insert(0,'.')
from items import A, C, DOMAINS
from bank_l11 import L11
from bank_l12 import L12
from bank_l13 import L13
from bank_old import OLD
from bank_gap import GAP
from bank_fix import FIX, FAMILIES
from bank_l12b import L12B
from bank_prac import PRAC
from bank_par import PAR, PAR_FAMILIES, PRAC_EXTRA
from bank_v4 import V4
from bank_v5 import V5
PRAC.update(PRAC_EXTRA)
import colorconv
HEX={}
def hx(s):
    if s not in HEX: HEX[s]=colorconv.spec_hex(s)[0]
    return HEX[s]
import bank_fix3, os, importlib
FAMILIES={**FAMILIES, **bank_fix3.MORE_FAMILIES, **PAR_FAMILIES}
FAM={i:f for f,ids in FAMILIES.items() for i in ids}
OPTS={}
for m in ('opts_L11','opts_L1213','opts_fix5'):
    if os.path.exists(f'/home/claude/cpm/{m}.py'): OPTS.update(importlib.import_module(m).OPTS)
print('OPTS loaded',len(OPTS))
card=json.load(open('/home/claude/site/card.json'))
S2N={c['spec']:c['no'] for c in card}
def dom_of(code):
    if code.startswith("L111"):
        return {"L11105":"D2","L11106":"D3"}.get(code,"D1")
    if code.startswith("L112"):
        return {"L11201":"D3","L11202":"D6","L11204":"D3","L11205":"D5","L11207":"D3"}.get(code,"D7")
    if code.startswith("L113") or code.startswith("L114"): return "D4"
    if code.startswith("L121"): return "D2"
    if code.startswith("L122"): return "D5"
    if code.startswith("L131"): return "D1" if code in("L13101","L13102") else "D6"
    return "D7"
TOK=re.compile(r"\[([^\]]+)\]")
def rs(t):
    def f(m):
        assert m.group(1) in S2N, m.group(1)
        pre=t[:m.start()]
        if pre.endswith('票號 ') or pre.endswith('票號') or pre.endswith('、'): return S2N[m.group(1)]
        return '票號 '+S2N[m.group(1)]
    return TOK.sub(f,t)
def rx(t):
    def f(m):
        assert m.group(1) in S2N, m.group(1); return f"{S2N[m.group(1)]}（{m.group(1)}）"
    return TOK.sub(f,t)
SUBJ={"L11":"色彩學","L12":"色彩計畫實務","L13":"色彩管理"}
L="ABCD"; rng=random.Random(20261114)
POS=[]
for _ in range(80):
    blk=[0,1,2,3]; rng.shuffle(blk); POS+=blk
bank=[]
def add(it, origin, diag=False):
    it=dict(it); it.update(FIX.get(it['id'],{}))
    if it['id'] in OPTS:
        it['opts']=list(OPTS[it['id']]['opts']); it['trap']=OPTS[it['id']].get('trap',it.get('trap',''))
    import opts_fix5
    if it['id'] in getattr(opts_fix5,'OVR',{}): it.update(opts_fix5.OVR[it['id']])
    it=bank_fix3.apply(it)
    it['fam']=FAM.get(it['id'],it.get('fam',it['id']))
    if it['id'] in PRAC:
        return add_prac(it, origin, diag)
    t=it.get('type','mc'); it['type']=t
    it['subj']=it['codes'][0][:3]; it.setdefault('dom', dom_of(it['codes'][0]))
    it['origin']=it.get('origin',origin); it['diag']=diag
    if t=='mc':
        tgt=POS.pop(0); opts=it['opts'][1:]; opts.insert(tgt,it['opts'][0])
        it['opts']=[rs(o) for o in opts]; it['ans']=L[tgt]
    elif t in('seq','set','one'):
        it['ans']=[S2N[s] for s in it['ans']]
    it['stem']=rs(it['stem']); it['explain']=rx(it['explain']); it['trap']=rx(it['trap'])
    for k in ('chips','ends','groups'): it.pop(k,None)
    bank.append(it)

def add_prac(it, origin, diag):
    p=PRAC[it['id']]; r=random.Random(it['id']); it['type']=p['type']; it['stem']=p['stem']; it['prac']=True
    it['subj']=it['codes'][0][:3]; it.setdefault('dom', dom_of(it['codes'][0])); it['origin']=it.get('origin',origin); it['diag']=diag
    lab={}
    if p.get('chips'):
        order=list(p['chips'])
        for _ in range(50):
            r.shuffle(order)
            if it['type']!='seq' or [s for s in order if s in it['ans']]!=list(it['ans']): break
        it['chips']=[{'label':str(k+1),'spec':s,'hex':hx(s)} for k,s in enumerate(order)]
        for k,s in enumerate(order): lab[s]=f"色票 {k+1}"
    if p.get('main'):
        ml=p.get('main_label','主色'); it['main']={'label':ml,'spec':p['main'],'hex':hx(p['main'])}; lab[p['main']]=ml
    if p.get('ends'):
        it['ends']=[{'label':l,'spec':s,'hex':hx(s)} for l,s in p['ends']]
        for l,s in p['ends']: lab[s]=l
    if p.get('groups'):
        gs=list(enumerate(p['groups']))
        if it['id']!='L12-3013': r.shuffle(gs)
        it['groups']=[]
        for k,(orig,(name,specs)) in enumerate(gs):
            label=name if it['id']=='L12-3013' else f"第 {k+1} 組"
            it['groups'].append({'label':label,'chips':[{'label':'','spec':s,'hex':hx(s)} for s in specs]})
            if 'groupans' in p and orig==p['groupans']: it['ans']=[str(k+1)]
    if it['id'] in ('L12-3013','L12-3014','L12-5008','L12-5009','L12-5014'):
        it['stem']=it['stem'].replace('【全對全錯】', bank_fix3.SAME_TONE+'【全對全錯】')
    if it['id']=='L12-5014':
        it['stem']='系列包裝要讓兩種口味一眼可區分、又維持同一調性。'+it['stem']
    if p.get('hues'):
        it['stem']=it['stem'].replace('{HUES}','、'.join(f"{lab[s]}：{p['hues'][s]}°" for s in [c['spec'] for c in it['chips']]))
    if it['type'] in ('seq','set','one') and 'groupans' not in p:
        nums=[lab[s].split()[-1] for s in it['ans']]
        it['ans']=sorted(nums,key=int) if it['type']=='set' else nums
    a=''.join(it.get('ans',[])) if isinstance(it.get('ans',''),list) else it.get('ans','')
    m=re.search(r'例如 (\d+)',it['stem'])
    if m and m.group(1)==a:
        alt=a[::-1] if a[::-1]!=a else '24'
        if sorted(alt)==sorted(a) and it['type']=='set': alt='25' if a!='25' else '14'
        it['stem']=it['stem'].replace('例如 '+a,'例如 '+alt)
    # 範例數字改為格式說明，避免照抄範例（11/12 作答分析）
    if it['type']=='seq':
        n=len(it['ans']); cn='零一二三四五六七八九'[n] if n<10 else str(n)
        it['stem']=re.sub(r'請依序輸入(三個)?色票編號，例如 \d+。', f'請依序輸入{cn}個色票編號（數字連寫，不加空格）。', it['stem'])
    elif it['type']=='set':
        it['stem']=re.sub(r'，例如 \d+。', '（數字連寫；張數不一定，請自己判斷）。', it['stem'])
    elif it['type']=='code':
        it['stem']=re.sub(r'例如 1234。', f'（{len(it["ans"])} 個代號連寫）。', it['stem'])
    def sub_stem(t): return TOK.sub(lambda m: lab.get(m.group(1), m.group(1)), t)
    def sub_exp(t): return TOK.sub(lambda m: (lab[m.group(1)]+'（'+m.group(1)+'）') if m.group(1) in lab else m.group(1), t)
    it['stem']=sub_stem(it['stem'])
    if it['type']=='mc':
        tgt=POS.pop(0); opts=[sub_stem(o) for o in it['opts']]; c0=opts[0]; opts=opts[1:]; opts.insert(tgt,c0); it['opts']=opts; it['ans']=L[tgt]
    else:
        it.pop('opts',None)
    it['explain']=sub_exp(it['explain']); it['trap']=sub_exp(it.get('trap',''))
    bank.append(it)

for it in A: add(it,"115考前模擬v1")
for it in C: add(it,"115考前模擬v1（診斷卷）",True)
for it in L11+L12+L13+GAP+L12B: add(it,"115題庫v2")
for it in OLD: add(it,"")
for it in PAR: add(it,"115題庫v3（串講平行題）")
for it in V4: add(it,"115題庫v4（指引覆蓋補題）")
for it in V5: add(it,"115題庫v5（檢核清單補題）")
ids=[b['id'] for b in bank]; assert len(ids)==len(set(ids))
from collections import Counter
print(len(bank), Counter(b['subj'] for b in bank), Counter(b['diff'] for b in bank))
print("ans", Counter(b['ans'] for b in bank if b['type']=='mc'))
print("by subj×diff", sorted(Counter((b['subj'],b['diff']) for b in bank).items()))
# parallel diag coverage
need=Counter((b['dom'],b['diff']) for b in bank if b['diag'])
have=Counter((b['dom'],b['diff']) for b in bank if not b['diag'])
for k,v in sorted(need.items()): print(k, "need",v,"have",have[k], "" if have[k]>=v else "<<< 不足")
json.dump(bank,open('bank.json','w'),ensure_ascii=False)
import os
site='/home/claude/site'
with open(f'{site}/bank.js','w') as f:
    f.write("// 自動產生，請勿手改；來源：題庫 CSV／build 腳本\n")
    f.write("window.BANK="+json.dumps(bank,ensure_ascii=False)+";\n")
    if os.path.exists("/home/claude/cpm/pstat.json"): f.write("window.PSTAT="+open("/home/claude/cpm/pstat.json").read().strip()+";\n")
    f.write("window.CARD="+json.dumps(card,ensure_ascii=False)+";\n")
    f.write("window.DOMAINS="+json.dumps(DOMAINS,ensure_ascii=False)+";\n")
    f.write("window.DIAG_IDS="+json.dumps([b['id'] for b in bank if b['diag']])+";\n")
os.makedirs(f'{site}/data',exist_ok=True)
with open(f'{site}/data/題庫.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f)
    w.writerow(["試題編號","科目","主題代碼","內容代碼","難易度","層次","診斷領域","題型","題目內容","Ａ","Ｂ","Ｃ","Ｄ","答案","解析","誘答設計意圖","出處","來源"])
    TY={"mc":"單選","seq":"票號排序（全對全錯）","set":"票號選取（不計順序）","one":"單一票號","code":"代號（全對全錯）"}
    for b in bank:
        o=b.get('opts',["","","",""]) if b['type']=='mc' else ["","","",""]
        a=b['ans'] if isinstance(b['ans'],str) else " ".join(b['ans'])
        w.writerow([b['id'],SUBJ[b['subj']],",".join(sorted({c[:4] for c in b['codes']})),",".join(b['codes']),b['diff'],b['level'],DOMAINS[b['dom']],TY[b['type']],b['stem'],*o,a,b['explain'],b['trap'],b['src'],b['origin']])
print("written")
