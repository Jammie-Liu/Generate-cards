# tools

PNG 圖卡產生器（Claude 用）。

- `png_parts.py`：共用插圖元件（人物、頁面、烏雲、對話框、時鐘…）與版型 CSS
- `build_tftp_png.py`／`build_endianness_png.py`／`build_socket_png.py`：各主題產生器，輸出 `png/主題/src/*.html`
- `shotpng.js`：用 Playwright 把 HTML 截成 1080×1350 PNG（`node tools/shotpng.js png/tftp/src/01-1-tftp.html` → 輸出 `png/tftp/01-1-tftp.png`）

新主題：複製 `build_tftp_png.py`，換掉四格內容與文字。新檔命名 `build_主題_png.py`，檔案開頭 `OUT` 改成 `png/主題/src`。
