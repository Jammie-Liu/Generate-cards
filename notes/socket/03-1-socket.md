# Socket：程式收發封包的郵筒

## 一句話總結

Socket 就是程式收發網路封包的**郵筒**；寫 UDP 程式只要 4 個動作：**開郵筒、釘門牌、寄信、等信**。

## 重點區塊

### 1. 開 socket：買一個郵筒

```python
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
```

- `AF_INET` = IPv4，`SOCK_DGRAM` = **UDP**。
- UDP 沒有「連線」，每封信各自獨立 → 送到沒有要自己確認，所以 TFTP 要自己做 ACK。

### 2. `bind`：釘門牌

```python
s.bind((IP, port))
```

- 把 socket 固定在某個地址，別人才寄得到。
- **只有 Server 需要**（例：TFTP Server 釘在 port 69）；Client 不用 bind。

### 3. `sendto`：寄信

```python
s.sendto(資料, (IP, port))
```

- 寄出一串 **byte**，要寫收件人地址。
- Socket 只管寄，不管內容；內容怎麼排是 TFTP + `struct` 的事。

### 4. `recvfrom`：守在信箱前等信

```python
資料, 地址 = s.recvfrom(1024)
```

- 程式**停在這行等**，收到後回傳「內容」和「寄件人地址」。
- 寄件人地址很重要：靠它知道**要回信給誰**。
- `s.settimeout(秒數)`：等太久就丟出 `socket.timeout` → 用來做**超時重送**。

## 圖解 / 插圖說明

- 4 個區塊各配一個小圖示：郵筒（socket）、門牌（bind）、信封＋箭頭（sendto）、守在信箱前的人＋時鐘（recvfrom / settimeout）。
- 區塊 4：信封上同時寫「內容」與「寄件人：IP, port」，強調兩個回傳值。
- `POINT`：UDP 沒有連線 → 可靠性要自己做（連回 TFTP 的 ACK）。

## 補充區

- （建議補充，請確認要不要放）`recvfrom(1024)` 的 1024 = 一次最多收幾 byte；TFTP 封包最大 516 bytes，所以 1024 夠用。
- （小提醒）Python 3.10 起 `socket.timeout` 就是 `TimeoutError`，兩個名字都能接到。
- Server / Client 分工與 Thread → 放下一張 `03-2-socket-thread`。
