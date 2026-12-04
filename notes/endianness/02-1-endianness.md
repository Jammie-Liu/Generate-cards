# Endianness：數字的 byte 要先放哪一端？

## 一句話總結

超過 1 byte 的數字存進記憶體或送上網路時，要決定先放哪一端：**Big-Endian 大的先放**、**Little-Endian 小的先放**；網路一律用 **Big-Endian**。

## 重點區塊

### 1. 為什麼會有順序問題？

比喻：同一天，台灣寫 **2026/12/03**（大單位先寫），法國寫 **03/12/2026**（小單位先寫）。資訊相同，順序不同；不知道對方用哪種就會讀錯。

- 記憶體像一排編了號的置物櫃（位址 a、a+1、a+2…），**每格只放 1 byte**。
- 1 byte 的資料（如 C 的 `char`）只占一格 → 沒有順序問題。
- 超過 1 byte → 要決定哪個 byte 放進第一格。

### 2. Big-Endian vs Little-Endian

```text
位址:          a     a+1   a+2   a+3
0x12345678
Big-Endian:    12    34    56    78    ← 大的先放，跟平常讀數字一樣
Little-Endian: 78    56    34    12    ← 整個倒過來
```

- 只倒 **byte 的順序**，每個 byte 裡的內容不變（`12` 不會變成 `21`）。
- 誰用哪種：早期 Mac 的 IBM / Motorola CPU 是 Big-Endian；現在多數電腦（Intel / AMD）是 Little-Endian。

### 3. 網路位元組順序（network byte order）

- 網路上統一用 **Big-Endian**，像國際文件統一寫「年-月-日」。
- 例：IP header 的 Total Length（16-bit），Wireshark 抓到 `00 30`：

| 讀法 | 結果 |
| --- | --- |
| Big-Endian（正確） | 0x0030 = **48** bytes |
| Little-Endian（讀錯） | 0x3000 = **12288** bytes |

### 4. 程式裡怎麼寫：`!`

Python `struct` 的格式開頭決定順序：

```python
struct.pack('!H', 1)   # b'\x00\x01'：網路順序，大的先放
struct.pack('<H', 1)   # b'\x01\x00'：Little-Endian，小的先放
```

- 寫網路程式一律用 `!`（= Big-Endian）。
- 讀錯的真實後果：TFTP 區塊編號 1（`00 01`）被讀成 **256**（`01 00`）。

## 圖解 / 插圖說明

- 主視覺：日期比喻，「2026/12/03」與「03/12/2026」兩張日曆並排，中間問號。
- 區塊 1：一排 4 格置物櫃，標位址 a ~ a+3，每格一個 byte。
- 區塊 2：同一個 0x12345678 放進兩排置物櫃，上排 Big（12 34 56 78）、下排 Little（78 56 34 12），用箭頭標出順序相反。
- 區塊 3：封包欄位 `00 30`，兩個箭頭分別指向「48 ✅」與「12288 ✕」（紅色）。
- 區塊 4：程式碼兩行，`!` 與 `<` 黃底強調。

## 補充區

建議拆成系列：

- `02-2-endianness-hex.md`：bit / byte、十六進位怎麼讀、怎麼數 byte 數
- `02-3-endianness-struct.md`：Python `struct` 格式表、pack / unpack 範例、不滿 1 byte 的欄位
