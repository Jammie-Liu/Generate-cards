---
name: make-cards
description: 把使用者提供的整理好的筆記，依三階段（notes → html → png）做成風格統一的 IG 教學圖卡。使用者說「做圖卡」「做成卡片」或附上筆記要做圖時使用。
---

# 教學圖卡製作流程

把使用者**已整理好的資訊**做成風格統一的單頁教學圖卡。完整規則在 repo 根目錄 `CLAUDE.md`，本檔是操作步驟。

## 開始前先確認（不要自己猜）

1. **用哪段內容**：筆記有多段時，問要做哪一段。
2. **檔名主題**：例 `tftp`、`sql-join`；編號「主題號-卡號」：新主題的主題號＝`notes/` 底下最大主題號 +1（例：已有 01–03 → 新主題 `04-1-sql-join`），卡號從 1 起。
3. **規格**：HTML 預設 A4、PNG 預設 IG 1080×1350；使用者有另外說就照說的。

## 鐵則

- **三階段，每階段產完就停**：貼預覽 → 等使用者回「OK」才進下一階段。**不可一條龍。**
- 推 GitHub、上網搜尋等外部動作**先問**。
- 回覆簡短、分點、舉例。
- **每個主題一個子資料夾**：`notes/主題/`、`html/主題/`、`png/主題/`（PNG 原始 HTML 在 `png/主題/src/`）。
- 三階段**同名**：`notes/tftp/01-1-tftp.md` / `html/tftp/01-1-tftp.html` / `png/tftp/01-1-tftp.png`。
- 系列封面只有 PNG：`png/主題/主題號-0-主題-cover.png`（例 `png/tftp/01-0-tftp-cover.png`）。

## 階段 1：`notes/主題/*.md`

固定欄位：主標題、一句話總結、重點區塊 2–4 個、圖解 / 插圖說明、補充區（選用）。

- 主要工作是**檢查內容**：找錯誤或不清楚處，提建議但不擅自改主題。
- 內容太多 → **拆系列**：主內容 1 張、補充 1–2 張（例 `01-1-tftp`、`01-2-tftp-pitfalls`、`01-3-tftp-port-error`）。先問使用者要不要拆。
- 保留 LaTeX（`$...$`）與程式碼區塊。
- 預覽：在回覆裡列出主標題、一句話、各區塊標題、補充區有什麼。

## 階段 2：`html/主題/*.html`（A4，日系說明書風）

- **複製範本** `html/tftp/01-1-tftp.html`（2×2 等寬）或 `html/tftp/01-2-tftp-pitfalls.html`（第 1 區塊整排＋下排 3 格），只換 `<main class="card">` 內的內容，CSS 不動。
- 結構：頂部黑條（`主題 使用說明書` ＋ 頁碼 `01 / 03`）→ 標題區（英文小標、大標、一句話總結、右側「規格一覽」表）→ 4 個 `STEP` 區塊 → 底部「▶ 下一頁：…」＋ `P.01`。
- 可用元件：`.point`（POINT 標籤）、`.warn`（⚠ 注意框）、`.cmp` 比較表、`.ops` 編號列表、SVG 時序圖 `.seq`、長條 `.bars`、程式碼 `pre code`（highlight.js）、數學 `$...$`（KaTeX）。
- 不放美化插圖，只用排版、色塊、表格、簡單圖解。
- 預覽：`node tools/shothtml.js html/主題/XX.html /tmp/預覽.png`，確認 `overflow: []`（沒有內容被切掉）、下方沒有大片留白，再把預覽圖給使用者。

## 階段 3：`png/主題/*.png`（IG 1080×1350）

- 插圖用程式畫 SVG（環境沒有 AI 生圖工具），元件在 `tools/png_parts.py`：`person()` 人物、`page()` 頁面、`cloud()` 烏雲、`bubble()` 對話框、`clock()` 時鐘；`tools/build_tftp_png.py` 另有 `tag()` 標籤、`arrow()`、`sign()` 招牌、`locker()` 置物櫃、`odo()` 計數器。
- **內容卡＝四格漫畫版**：大標＋副標、黃底一句話總結、2×2 四格（每格一個步驟＋格下一句說明）。角色固定：**黃衣＝要檔案的人、白衣＝傳檔的人**，第三人用灰衣。
- **封面＝說明書插畫版**：黃底大標題、一張大插圖、章節目錄、「往右滑，開始看 ▶」。
- IG 字少：只留核心流程，程式碼與完整表格不放。
- 做法：複製 `tools/build_tftp_png.py` 成新檔，改 `cards` 與每格的 SVG → 新檔命名 `tools/build_主題_png.py`，開頭 `OUT` 改成 `png/主題/src` → `python3 tools/新檔.py`（輸出 `png/主題/src/*.html`）→ `node tools/shotpng.js png/主題/src/XX.html`（輸出到 `png/主題/XX.png`）。
- 自己先看過截圖：文字不重疊、故事方向正確（誰傳給誰）、沒有大片留白，再給使用者。

## 每階段結束

1. 把檔案放進 `/mnt/project-files/Generate-cards/`（或 repo 對應資料夾，同樣按主題分子資料夾）並附預覽。
2. 問使用者 OK 嗎、要改什麼。
3. 使用者 OK 後問「可以推上 GitHub 嗎？」，同意才 commit + push。

## 環境備註

- 雲端環境擋 cdn.jsdelivr.net 時，HTML 預覽的 KaTeX／程式碼高亮不會出現：在 repo 根目錄 `npm i katex@0.16.11 @highlightjs/cdn-assets@11.9.0`，`tools/shothtml.js` 會自動改用本機檔案。
- 截圖用預裝的 Playwright，不要重新安裝。
