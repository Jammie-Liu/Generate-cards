# Server、Client 與 Thread：同時服務很多人

## 一句話總結

**port 是地址，thread 是做事的人**：Server 用新 port 分開每位客人的信，用 Thread 讓一個人卡住等信時，別人照樣有人接。

## 重點區塊

### 1. Server 與 Client 的分工

```text
Client (port 54321)  ──RRQ──►  Server port 69（總機）
                                    │ 開 Thread + 新 socket
Client (port 54321)  ◄──DATA──  Server port 50123（專員）
Client (port 54321)  ──ACK───►  Server port 50123
```

- **Server**：bind 固定 port，一直 `recvfrom` 等請求；收到後開**新 socket（新 port）**跟這位客人傳檔。
- **Client**：不用 bind，第一次寄到 Server 的固定 port；之後寄到 `recvfrom` 拿到的新地址。從頭到尾用**同一個 socket**。

### 2. 新 port 怎麼來？

- Python：新 socket 沒寫 bind，**第一次 `sendto` 時系統自動配一個 port**。
- Java 版：自己挑 49152～65535 的隨機 port 再 bind。
- 好處：port 69 空出來接下一位，像總機把客人轉給專員。

### 3. 沒有 Thread 會怎樣？

比喻：只有一個店員時，多拉一條電話線也沒用；他在跟 A 講電話，B 打總機就沒人接。

- 程式一次只執行一行，`recvfrom` 會停在那裡等。
- 沒有 thread → 整支程式卡在等 A 的 ACK，傳完才回到總機的 `recvfrom`。
- B 的請求不會不見（作業系統先暫存），但要**等 A 傳完**才有人處理。

### 4. 開 Thread：多請幾個店員

```python
Thread(target=函式, args=(...)).start()
```

- 開一條新的執行流程跑這個函式，主程式**不等它**，馬上回去接下一位。

|  | 解決什麼 |
| --- | --- |
| 新 port | A 的 ACK 和 B 的請求不會寄到同一個信箱 |
| Thread | 同時有好幾個人做事，一個卡住等信不會拖累別人 |

## 圖解 / 插圖說明

- 區塊 1：時序圖（照 text 圖），Server 畫成兩個窗口：「總機 69」與「專員 50123」。
- 區塊 3：一個店員拿著 A 的電話，B 的電話在旁邊響、沒人接（紅色 ✕）。
- 區塊 4：主程式店員留在總機，新開的店員各自服務 A、B。
- 表格：新 port vs Thread，重點欄淡黃底。

## 補充區

- （建議補充，請確認）「B 的請求不會不見」的前提是作業系統的暫存區沒滿；同時湧入太多請求、暫存區滿了，UDP 封包還是會被丟掉。
- （小提醒）Python 自動配的 port 範圍由作業系統決定，例如 Linux 預設約 32768～60999，不一定是 49152～65535。這是我依記憶推測的，需要的話我可以上網查證。
