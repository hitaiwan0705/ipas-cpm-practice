# 題庫與頁面的原始檔

網站上的 `bank.js`、`data/題庫.csv`、`devices.html`、`terms.html` 都由這裡的腳本產生，請改原始檔再重新產生，不要直接改輸出檔。

| 要改的內容 | 改這個檔 | 重新產生 |
|---|---|---|
| 色彩管理新題（v4、v5） | `bank_v4.py`、`bank_v5.py` | `python3 build2.py` |
| 其他題目、選項修正 | `bank_*.py`、`opts_*.py` | `python3 build2.py` |
| 原理圖卡 | `cards/devices.tpl.html` | `python3 cards/build_cards.py` |
| 術語表 | `cards/terms.py` | `python3 cards/build_terms.py` |

注意：腳本裡的輸出路徑是當初建置環境的絕對路徑（`/home/claude/...`），在其他電腦執行前請先改成本機路徑。難度的實測答對率由 `tools/pstat.py` 依作答紀錄產生，作答紀錄含學號，不放在這個 repo。
