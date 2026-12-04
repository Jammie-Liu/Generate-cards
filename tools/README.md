# tools

PNG 圖卡產生器（Claude 用）。

- `png_parts.py`：共用插圖元件（人物、頁面、烏雲、對話框、時鐘…）與版型 CSS
- `build_tftp_png.py`：TFTP 系列範例，輸出 `png/src/*.html`
- `shotpng.js`：用 Playwright 把 HTML 截成 1080×1350 PNG（`node tools/shotpng.js png/src/01-tftp.html`）

新主題：複製 `build_tftp_png.py`，換掉四格內容與文字。輸出路徑在檔案開頭 `OUT` 改成 repo 的 `png/src`。
