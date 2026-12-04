# TFTP 的門牌與出錯處理：Port 69、TID、錯誤碼

## 一句話總結

Server 在 port 69 接請求，再開一個新 port 跟每位客人傳檔（TID）；出錯就回 ERROR 封包，但因為沒有帳密，只適合在內網用。

## 重點區塊

### 1. Port 69 與 TID

- Server 在 UDP **port 69** 等請求 → 像餐廳總機。
- 收到請求後，開一個**新的隨機 port** 跟這位客人傳檔 → 轉給專員；69 空出來接下一位。
- 這對 port 叫 **TID（Transfer ID）**，用來辨認是哪一筆傳輸。
- 從錯的 port 寄來的封包 → 回 ERROR 5（Unknown TID），不中斷原本的傳輸。

### 2. 封包格式

| 封包 | 格式 |
| --- | --- |
| RRQ / WRQ | `opcode \| 檔名 \| 0 \| 模式 \| 0` |
| DATA | `opcode \| 區塊編號 \| 資料` |
| ACK | `opcode \| 區塊編號` |
| ERROR | `opcode \| 錯誤碼 \| 訊息 \| 0` |

- 字串後面的 0 = 字串結束記號。
- 模式：octet = 原封不動傳 byte；netascii = 文字模式，統一換行（CR LF）。

### 3. 錯誤碼

| 碼 | 意思 |
| --- | --- |
| 0 | 未定義（看訊息） |
| 1 | File not found |
| 2 | Access violation |
| 3 | Disk full |
| 4 | Illegal TFTP operation |
| 5 | Unknown transfer ID |
| 6 | File already exists |
| 7 | No such user |

### 4. 安全性

- 沒有帳密，知道檔名就能讀寫 → 像不上鎖的取貨櫃。
- 實務：只在內網用、限制在某個資料夾、常關掉寫入。

## 圖解 / 插圖說明

- 區塊 1：總機（port 69）把電話轉給專員（port 50123），旁邊排隊的下一位客人繼續打總機。
- 區塊 2：每種封包畫成一排格子，格子寬度代表 byte 數（opcode 2 byte、區塊編號 2 byte…）。
- 區塊 4：沒上鎖的取貨櫃 + 圍牆（內網）。
