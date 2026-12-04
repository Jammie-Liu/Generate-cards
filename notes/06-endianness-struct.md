# Python struct：數字和 byte 的互換

## 一句話總結

`struct.pack` 把數字裝箱成 byte（寄信前），`struct.unpack` 把 byte 拆回數字（收信後）；格式開頭寫 `!` 就是網路順序。

## 重點區塊

### 1. 格式符號

| 符號 | 意思 |
| --- | --- |
| `!` | 網路順序（= Big-Endian，寫網路程式用這個） |
| `>` / `<` | Big-Endian / Little-Endian |
| `B` / `b` | unsigned / signed char，1 byte |
| `H` | unsigned short，2 bytes |
| `I` | unsigned int，4 bytes |
| `s` | 字串（bytes），前面加數字代表長度，如 `5s` |
| `x` | 填充 byte，沒有值 |

### 2. pack：裝箱

```python
struct.pack('!H', 48)         # hexlify 後為 b'0030'
struct.calcsize('!H')         # 2
data = struct.pack('!HHIxxxx', 127, 5000, 8888)
# 007f | 1388 | 000022b8 | 00000000（共 12 bytes）
```

- `binascii.hexlify` 只是把 byte 用十六進位顯示，方便看。

### 3. unpack：拆箱

```python
struct.unpack('!HHIxxxx', data)   # (127, 5000, 8888)，填充被跳過
struct.unpack('!H', b'\x00\x03')[0]   # 3
```

- 格式要跟 pack **一模一樣**，否則會讀錯。
- 回傳的是 tuple，例如 `(3,)`，要用 `[0]` 取出數字。

### 4. 不滿 1 byte 的欄位

IP header 開頭的 Version（4 bit）和 IHL（4 bit）合起來才 1 byte，struct 最小單位是 1 byte → 要自己先拼：

- Version 4 = `0100`，IHL 5 = `0101` → `0100 0101` = 0x45
- 程式：`(4 << 4) | 5`，再 `struct.pack('!B', 0x45)`
- 只有 1 byte → 沒有 Endianness 問題。

## 圖解 / 插圖說明

- 區塊 2：數字 127 / 5000 / 8888 走進「pack」箱子，出來變成一條 byte 帶（007f | 1388 | 000022b8 | 00000000），填充格用灰色斜線。
- 區塊 3：反方向，byte 帶進「unpack」箱子，出來是 tuple `(127, 5000, 8888)`。
- 區塊 4：兩個 4 bit 小方塊 `0100`、`0101` 拼成一個 byte `0x45`。
