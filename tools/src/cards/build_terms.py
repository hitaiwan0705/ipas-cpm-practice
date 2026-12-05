import json,csv,html
from terms import T,PAIRS
rows=''.join(f'<tr data-k="{html.escape((zh+" "+en+" "+d+" "+c).lower())}"><td>{html.escape(c)}</td><td><b>{html.escape(zh)}</b>' + (f' <a class="cardlink" href="devices.html#{a}">看圖卡</a>' if a else '') + f'</td><td lang="en">{html.escape(en)}</td><td>{html.escape(d)}</td><td class="num">{html.escape(q)}</td></tr>' for c,zh,en,d,q,a in T)
pairs=''.join(f'<li><span class="pl">{html.escape(a)}</span><span class="vs">vs</span><span class="pr">{html.escape(b)}</span><p>{html.escape(t)}</p></li>' for a,b,t in PAIRS)
cats=[]
for c,*_ in T:
    if c not in cats: cats.append(c)
opts=''.join(f'<option value="{html.escape(c)}">{html.escape(c)}</option>' for c in cats)
page=f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>色彩管理術語表｜iPAS 色彩規劃管理師練習站</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<style>
  .sheet{{background:var(--card);border:1px solid var(--rule);border-radius:8px;padding:20px;margin:16px 0}}
  .sheet h2{{margin:0 0 6px;font-size:1.2rem}}
  .pairs{{list-style:none;margin:8px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px}}
  .pairs li{{border:1px solid var(--rule);border-radius:6px;padding:10px 12px;display:grid;grid-template-columns:1fr auto 1fr;gap:4px 8px;align-items:center}}
  .pairs .pl,.pairs .pr{{font-weight:700}} .pairs .pr{{text-align:right}}
  .pairs .vs{{font-size:.75rem;color:var(--muted)}}
  .pairs p{{grid-column:1/-1;margin:0;font-size:.9rem;color:var(--muted)}}
  .filters{{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:10px 0}}
  .filters input{{flex:1;min-width:200px}}
  table{{border-collapse:collapse;width:100%;font-size:.92rem}}
  th,td{{border-bottom:1px solid var(--rule);padding:8px;text-align:left;vertical-align:top}}
  th{{background:var(--paper);position:sticky;top:0;font-size:.85rem}}
  td:first-child{{white-space:nowrap;color:var(--muted);font-size:.82rem}}
  td[lang=en]{{font-size:.88rem}}
  .num{{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.82rem;white-space:nowrap}}
  .cardlink{{font-size:.78rem;font-weight:400;white-space:nowrap}}
  @media (max-width:640px){{thead{{display:none}} table,tbody,tr,td{{display:block}} tr{{border-bottom:1px solid var(--rule);padding:8px 0}} td{{border:0;padding:2px 0}} td:first-child{{font-size:.78rem}}}}
  @media print{{body{{background:#fff}} .noprint,.filters{{display:none}} .sheet{{border:0;padding:0}} th{{position:static}} tr{{break-inside:avoid}} @page{{size:A4;margin:12mm}}}}
</style>
</head>
<body>
<div class="wrap">
<p class="noprint"><a href="index.html">回練習站</a>　<a href="devices.html">原理圖卡</a>　<a href="data/術語表.csv" download>下載 CSV</a>　<button class="btn" type="button" onclick="window.print()">列印</button></p>
<header>
  <h1>色彩管理術語表（第一批）</h1>
  <p>{len(T)} 個術語，以題庫 v4 新題用到的為主。建議用法：先遮住右邊三欄，看中文說出英文與一句話定義；再做對應題號。</p>
</header>
<section class="sheet">
  <h2>最容易混淆的 {len(PAIRS)} 組</h2>
  <p class="meta" style="margin:0">考題最常把這些放在一起當選項。每組能用一句話說出差別，就過關。</p>
  <ul class="pairs">{pairs}</ul>
</section>
<section class="sheet">
  <h2>術語一覽</h2>
  <div class="filters noprint">
    <label class="sr" for="q">搜尋術語</label>
    <input id="q" type="search" placeholder="搜尋中文、英文或題號，例如 GCR、景深、L13-7115">
    <label class="sr" for="cat">分類</label>
    <select id="cat"><option value="">全部分類</option>{opts}</select>
    <span id="cnt" class="meta" aria-live="polite"></span>
  </div>
  <table>
    <thead><tr><th>分類</th><th>中文</th><th>English</th><th>一句話</th><th>對應題</th></tr></thead>
    <tbody id="tb">{rows}</tbody>
  </table>
</section>
<p class="meta">資料來源：iPAS 色彩規劃管理師參考指引（科目一 2.7、科目三）；陳鴻興、徐明景、吳瑞卿評量重點簡報；本站題庫 v4。</p>
</div>
<script>
(function(){{
  var q=document.getElementById('q'),cat=document.getElementById('cat'),tr=[].slice.call(document.querySelectorAll('#tb tr')),cnt=document.getElementById('cnt');
  function f(){{var s=q.value.trim().toLowerCase(),c=cat.value,n=0;
    tr.forEach(function(r){{var ok=(!s||r.dataset.k.indexOf(s)>=0)&&(!c||r.cells[0].textContent===c);r.hidden=!ok;if(ok)n++;}});
    cnt.textContent='顯示 '+n+' ／ '+tr.length+' 個';}}
  q.addEventListener('input',f);cat.addEventListener('change',f);f();
}})();
</script>
</body>
</html>'''
open('/home/claude/ipas-cpm-practice/terms.html','w').write(page)
with open('/home/claude/ipas-cpm-practice/data/術語表.csv','w',newline='',encoding='utf-8-sig') as fh:
    w=csv.writer(fh); w.writerow(['分類','中文','English','一句話','對應題號'])
    for c,zh,en,d,q,a in T: w.writerow([c,zh,en,d,q])
print(len(T),len(PAIRS))
