# TOP 10 投資大師共識選股 (US Equities — Investment Gurus Consensus Picks) 市場研究綜述

> **免責聲明：本報告係基於公開的 13F 申報、基金公開資料、大師訪談與新聞報導彙整而成，僅涵蓋美股 (NYSE / NASDAQ / AMEX)，旨在提供資訊參考，不構成任何形式的投資建議、邀約或推薦。持倉資料通常有 45 天延遲，實際持倉可能已變動。投資者在做出決策前應進行獨立研究。**

---

## 0. 方法論說明 (Methodology)

### 0.1 資料範圍與截止基準
- **研究市場限定**：僅納入於美國證券交易所（NYSE / NASDAQ / AMEX）掛牌之普通股或美國存託憑證（ADR）。非美股掛牌標的（如韓國或歐洲本地掛牌股，以及無法確認美股掛牌屬性之標的如 Bending Spoons SpA）已依規則排除。
- **最新資料截止日**：截至 **2027 年 1 月 1 日**，美國 SEC 最新完整披露之季度機構持倉報告為 **2026 年第三季 (Q3 2026 Form 13F-HR)**（持倉基準日：2026 年 9 月 30 日；法定申報日：2026 年 11 月 13 日至 11 月 16 日）。2026 Q4 13F 申報預計於 2027 年 2 月 16 日前後截止，目前尚未公布。
- **資料來源交叉驗證**：以 SEC EDGAR 原始 13F 申報為準，並交叉比對 Dataroma（約 80 位超級投資人）、GuruFocus（83 位認證大師，總 13F 規模 2.23 兆美元）、SuperinvestorRadar（85 位超級投資人）、FollowTheFilings、QuantAbundance、TradeFilings、Data13F 及 FinancialTechWiz 等第三方數據平台。

### 0.2 核心追蹤大師名單與資料覆蓋揭露
本次共納入 **14 位具完整或核心可查證 2026 Q3 13F 異動之投資大師** 進行定量評分，並輔以 Dataroma / SuperinvestorRadar 廣域超級投資人買盤作為共識驗證：

| 投資派系 (Style) | 核心大師 / 機構 (2026 Q3 13F 狀態) | 基礎權重 (`W_guru`) | 資料完整度與備註 |
| :--- | :--- | :---: | :--- |
| **A. 價值投資派** | **Warren Buffett** (Berkshire Hathaway) | **1.5** | 完整 2026 Q3 13F ($304.20B, 30 檔) |
| | **Li Lu** (Himalaya Capital) | **1.3** | 完整 2026 Q3 13F ($3.78B, 8 檔美股部位) |
| | **Seth Klarman** (Baupost Group) | **1.3** | 完整 2026 Q3 13F ($5.05B, 21 檔) |
| | **Mohnish Pabrai** (Dalal Street) | **1.1** | 完整 2026 Q3 13F ($362.06M, 4 檔；高度集中能源/煤炭，未與主流共識重疊) |
| **B. 成長 / 品質派** | **Terry Smith** (Fundsmith) | **1.3** | 完整 2026 Q3 13F ($12.92B, 42 檔) |
| | **Chuck Akre** (Akre Capital) | **1.2** | 完整 2026 Q3 13F ($4.42B, 21 檔) |
| | **Bill Ackman** (Pershing Square) | **1.2** | 完整 2026 Q3 13F ($30.80B；含 $10.3B 自家股份，$20.5B 營運持股) |
| | **Ron Baron** (Baron Capital) | **1.0** | 部分揭露：確認 2026 Q3 買進/加碼 INTC；全倉表未於本次快照完整取得 |
| **C. 宏觀 / 趨勢派** | **Stanley Druckenmiller** (Duquesne) | **1.2** | 完整 2026 Q3 13F ($4.15B, 57+ 檔) |
| | **David Tepper** (Appaloosa LP) | **1.1** | 完整 2026 Q3 13F ($7.60B, 24 檔) |
| | **Ray Dalio** (Bridgewater Associates) | **1.1** | 部分揭露：確認 2026 Q3 買進/加碼 INTC；全倉表未於本次快照完整取得 |
| **D. 對沖 / 特殊情境** | **Daniel Loeb** (Third Point) | **1.0** | 完整 2026 Q3 13F ($4.59B, 39 檔) |
| **E. 科技 / 創新派** | **Philippe Laffont** (Coatue Management) | **0.9** | 完整 2026 Q3 13F ($54.50B, 263 申報行 / 73 核心股) |
| | **Chase Coleman** (Tiger Global) | **0.8** | 完整關鍵異動 ($20.17B, 45 檔；含 INTC 買進與前三大新建倉) |

> **未納入定量矩陣或已撤銷註冊之大師揭露**：
> - **Michael Burry (Scion Asset Management)**：**暫不納入 / 已無最新 13F**。根據 SEC 紀錄與 YieldTerminal Pro 追蹤，Scion Asset Management 之 SEC 投資顧問註冊已於 **2025 年 11 月 10 日**生效終止，最後一份 13F 僅涵蓋 2025 Q3，無 2026 Q3 申報資料。
> - **Joel Greenblatt (Gotham)**、**Bruce Berkowitz (Fairholme)**、**Carl Icahn (Icahn Enterprises)**、**Cathie Wood (ARK Invest)**：本次公開搜尋快照未取得其完整 2026 Q3 13F 明細表，秉持「不推斷未查證持倉」原則，暫不納入定量評分矩陣。

### 0.3 加權共識排序演算法與參數調整揭露
本報告採用預設加權共識公式：
$$\text{Consensus Score} = \left[ \sum \left( W_{\text{guru}} \times S_{\text{signal}} \times D_{\text{freshness}} \times C_{\text{conviction}} \right) \right] \times (1 + \text{Bonus})$$

- **訊號類型 (`S_signal`)**：新建倉 (`1.0`)、加碼 (`0.8`)、維持/核心持股 (`0.6`)、減碼 (`-0.5`)、清倉 (`-1.0`)。
  - *實務微調揭露*：針對機構現金流或再平衡導致之 **股數變動 < 1%**（如 Bill Ackman 對 AMZN 減持 `-0.7%`、對 UBER 減持 `-0.2%`），實務上屬被動再平衡而非看空減碼，本模型歸類為 `維持 (0.6)`；凡股數減少 `>= 1%` 者皆嚴格計為 `減碼 (-0.5)`。
  - *保守推定原則*：針對僅確認「買進（新建倉或加碼）」且未揭露單檔確切佔比之部位（如 Dalio、Baron、Coleman、Laffont 買進 INTC，及 Loeb 加碼 SPCX），一律採保守參數 `S_signal = 0.8` 與 `C_conviction = 0.7 (<2%)` 計算，避免高估分數。
- **資料新鮮度 (`D_freshness`)**：全數為最新 2026 Q3 13F 數據，統一設定為 `1.0`。
- **信念強度 (`C_conviction`)**：持倉佔比 `>10%` (`1.5`)、`5%~10%` (`1.2`)、`2%~5%` (`1.0`)、`<2% 或未揭露` (`0.7`)。
- **跨風格共識加分 (`Bonus`)**：若同一檔股票獲 `>= 2` 種不同投資風格之核心大師正向持有或買進，總分額外 `+15%`。
- **過濾與分歧處理**：原先在 Dataroma 買進榜名列前茅之 **META**、**MSFT**、**V**、**MA** 與 **TSM**，因於本核心大師樣本中出現多位高權重大師集體減碼，導致其核心淨共識分數轉負（詳見第 6 節警示），故依演算法規則**排除於 Top 10 之外**，移入「分歧警示」進行深度解析；而 **BRK.B** 與 **NVDA** 雖在核心樣本中僅各有 1 位大師揭露高信念部位（Li Lu 佔比 14.59%、Tepper 佔比 6.0% 且加碼 31%），但同時獲 Dataroma 全市場 **9 至 13 位超級投資人**於 2026 Q3 集體買進，符合高信念與廣域共識門檻，故納入 Top 10 排序。

---

## 1. 大師持倉共識總覽表格

| 排名 | 代碼 | 公司名稱 | 產業 | 核心持有大師數 (廣域 Dataroma 買家) | 跨風格覆蓋 | 淨買入訊號 (核心 / 廣域) | Consensus Score | 平均持倉權重 (%) | 研究共識評級 |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :---: | :---: | :--- |
| **1** | **INTC** | Intel Corp. | 半導體 | 4 (+4 知名對沖基金) | 宏觀 / 成長 / 科技 (3) | 4 買 0 賣 (100% 淨買入) | **2.45** | 未揭露 (<2% 估) | 跨派系強力共識買進 |
| **2** | **QSR** | Restaurant Brands Intl. | 非必需消費 / 餐飲 | 2 | 價值 / 成長品質 (2) | 2 維持 0 賣 (100% 淨持有) | **2.07** | **7.30%** | 高信念雙大師核心持有 |
| **3** | **AAPL** | Apple Inc. | 科技硬體 / 消費電子 | 2 (Dataroma Top 10) | 價值 (1) | 2 維持 0 賣 (100% 淨持有) | **1.90** | **12.93%** | 價值派壓艙石共識 |
| **4** | **SPCX** | SpaceX | 航太國防 / 衛星通訊 | 2 | 宏觀 / 對沖事件 (2) | 2 大幅加碼 0 賣 (100% 淨買入) | **1.86** | **7.40%** *(Appaloosa)* | 逆勢重倉共識買進 |
| **5** | **SE** | Sea Limited | 網際網路 / 電商金融 | 2 | 宏觀 / 科技 (2) | 2 買 0 賣 (100% 淨買入) | **1.83** | **1.87%** | 跨風格新興成長買進 |
| **6** | **ICE** | Intercontinental Exchange | 金融交易所 / 數據 | 2 | 成長品質 / 科技 (2) | 2 新建倉 0 賣 (100% 淨買入) | **1.69** | **1.80%** *(Coatue)* | 雙派系同步新建倉 |
| **7** | **BRK.B** | Berkshire Hathaway (CL B) | 綜合金融 / 保險實業 | 1 (9 廣域買進) | 價值 + 廣域共識 | 1 維持 / 9 廣域買進 | **1.17** | **14.59%** *(Himalaya)* | 高信念防禦性共識 |
| **8** | **AMZN** | Amazon.com, Inc. | 雲端運算 / 電商零售 | 4 持 + 1 清 (15 廣域買進) | 價值 / 宏觀 / 成長 (3) | 分歧淨正 (38 檔持有) | **1.11** | **11.17%** | 核心高權重但多空分歧 |
| **9** | **NVDA** | NVIDIA Corp. | 半導體 / AI 算力 | 1 (13 廣域買進 vs 8 賣) | 宏觀 + 廣域共識 | 1 加碼 / 13 買 vs 8 賣 | **1.06** | **6.00%** *(Appaloosa)* | AI 算力核心買盤回流 |
| **10** | **GOOGL/G** | Alphabet Inc. | 數位廣告 / 雲端 / AI | 5 (11 廣域買進 vs 16 賣) | 價值派主導買盤 | 2 買/持 vs 3 減碼 (35 檔持有) | **0.37** | **13.43%** *(4 檔均值)* | 價值巨頭進場 vs 宏觀獲利 |

*(註：平均持倉權重係就本報告已查證確切權重之核心大師計算平均值；部分僅揭露異動方向而未見完整權重之標的已於括號內標明基準。)*

---

## 2. 大師持倉矩陣 (Ownership Matrix)

符號說明：`◎` 新建倉 ｜ `▲` 加碼 ｜ `●` 維持（含 <1% 微幅再平衡）｜ `▽` 減碼 ｜ `✕` 清倉 ｜ `—` 無持倉或 2026 Q3 公開摘要未揭露

| 代碼 \ 大師 | Buffett<br>(價值) | Li Lu<br>(價值) | Klarman<br>(價值) | Terry Smith<br>(品質) | Ackman<br>(品質) | Druckenmiller<br>(宏觀) | Tepper<br>(宏觀) | Dalio<br>(宏觀) | Loeb<br>(對沖) | Laffont<br>(科技) | Coleman<br>(科技) | Baron<br>(成長) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. INTC** | — | — | — | — | — | — | — | ▲/◎ | — | ▲/◎ | ▲/◎ | ▲/◎ |
| **2. QSR** | — | — | ● | — | ● | — | — | — | — | — | — | — |
| **3. AAPL** | ● | ● | — | — | — | — | — | — | — | — | — | — |
| **4. SPCX** | — | — | — | — | — | — | ▲ | — | ▲ | — | — | — |
| **5. SE** | — | — | — | — | — | ▲ | — | — | — | ◎ | — | — |
| **6. ICE** | — | — | — | — | ◎ | — | — | — | — | ◎ | — | — |
| **7. BRK.B** | N/A | ● | — | — | — | — | — | — | — | — | — | — |
| **8. AMZN** | — | — | ● | — | ●* | ▲ | ▽ | — | ✕ | — | — | — |
| **9. NVDA** | — | — | — | — | — | — | ▲ | — | — | — | — | — |
| **10. GOOGL/G** | ◎ | ● | ▽ | ▽ | — | — | ▽ | — | — | — | — | — |
| *警示: META* | — | — | — | ▽ | ▽ | — | ▽ | — | ◎ | — | — | — |
| *警示: TSM* | — | — | — | — | — | ▽ | ▽ | — | — | — | — | — |

*\*註：Bill Ackman 於 2026 Q3 僅減持 AMZN 股數 0.7%，模型歸類為維持核心部位 (`●`)；另有 Chuck Akre 於 2026 Q3 減持 MA (-12%) 與 V (-16%)，與 Philippe Laffont (Coatue) 同步新建倉 V ($926M) 與 MA ($883M) 形成對照，詳見第 6 節。*

---

## 3. 大師選股邏輯與市場共識解析

### 3.1 2026 Q3 整體市場資金流向與共識結構
根據 SuperinvestorRadar 對 85 家頂級機構 2026 Q3 13F 的統計，本季整體交易呈現**溫和偏多（Buy-heavy）**格局：**48% 的操作屬於買進（新建倉或加碼）**，高於過去 11 季平均的 45% [SuperinvestorRadar]。然而，若從不同投資派系的行為細拆，市場共識並非單純追逐高估值科技股，而是呈現明顯的**「槓鈴式輪動（Barbell Rotation）」**：

1. **跨派系共識訊號（Consensus Signals）**：
   - **落後補漲與晶圓製造逆向佈局（INTC）**：過去由科技成長派獨占的半導體焦點，在 2026 Q3 罕見出現「宏觀派（Dalio）+ 成長派（Baron）+ 科技派（Coleman、Laffont）」聯手買進 **Intel (INTC)**，且同期還包含 Soros、Ken Griffin、Steve Cohen 與 Stephen Mandel，顯示機構資金正押注美國本土半導體製造與深度轉機價值。
   - **現金流護城河與基礎設施（QSR、ICE、AAPL、BRK.B）**：無論價值派（Buffett、Li Lu、Klarman）或品質積極派（Ackman），乃至科技派（Laffont），皆在 2026 Q3 展現對「高定價能力＋低資本消耗」特許經營模式（如餐飲特許 QSR、金融交易所與清算基礎設施 ICE）的高信念配置，反映機構對高利率環境與波動風險的防禦準備。
   - **AI 實體基建與新興前沿資產（SPCX、NVDA）**：David Tepper 維持與加碼 NVDA (+31%) 及 Micron (MU 佔比高達 17.6%) 的同時，與 Daniel Loeb 雙雙於 2026 Q3 大舉抄底上市後回檔的 **SpaceX (NASDAQ: SPCX)**，折射出頂級對沖基金正將「AI 算力—電力—低軌衛星通訊與太空基建」視為下一階段長週期主線 [Yahoo Finance / Data13F]。

2. **派系分歧訊號（Divergence Signals）的市場意涵**：
   - **價值巨人進場 vs. 動能與品質派獲利了結（GOOGL/GOOG）**：2026 Q3 最具指標性的異動是 Warren Buffett 領軍的 Berkshire Hathaway 斥資約 43 至 44 億美元新建倉 Alphabet Class C (~1,785–1,790 萬股)，將其直接推入前十大持股；同屬 Munger 學派的 Li Lu 更以高達 45.23% 的美股 13F 權重堅定持有。然而，Klarman (-31%)、Terry Smith 與 Tepper (-46%) 卻在同季減碼 Alphabet。這代表**極度長線的價值資本正在承接科技投資人獲利了結的籌碼**，市場對 Alphabet AI 變現與資本支出的定價進入換手期。
   - **科技巨頭的擁擠度降溫（META、MSFT）**：雖然 Dataroma 統計整體 80 餘位投資人中 META 仍以 16 筆買進居首，但從核心高權重大師來看，Ackman (-11.4%)、Tepper (-22%) 與 Terry Smith (-42%) 同步減持 META，Ackman 更大幅削減 MSFT 34.5%，僅 Loeb 逆勢新建倉 META (10.5%)。這顯示大型科技七巨頭（Mag-7）內部已出現顯著的倉位再平衡與估值紀律考量。

---

## 4. 個股詳細分析 (Top 10)

### 1. [INTC] Intel Corp. — 跨派系（宏觀、成長、科技）集體押注本土晶圓與轉機題材
- **持有大師名單**：
  - **Ray Dalio** (Bridgewater Associates)：2026 Q3 新建倉或加碼買進（佔比未揭露）[FinancialTechWiz]。
  - **Ron Baron** (Baron Capital)：2026 Q3 新建倉或加碼買進（佔比未揭露）[FinancialTechWiz]。
  - **Philippe Laffont** (Coatue Management)：2026 Q3 新建倉或加碼買進（佔比未揭露）[FinancialTechWiz]。
  - **Chase Coleman** (Tiger Global)：2026 Q3 新建倉或加碼買進（佔比未揭露）[FinancialTechWiz]。
  - *延伸共識*：同期買進清單亦包含 George Soros、Ken Griffin、Stephen Mandel 與 Steve Cohen，在可查證樣本中零賣出記錄。
- **共識邏輯彙整**：八大頂級機構（涵蓋宏觀全天候、長線成長與 Tiger 科技系）於同一季度買進 Intel，屬於罕見的**多派系共振轉機訊號**。核心邏輯在於地緣政治與美國政府「本土先進製程回流」的戰略不可替代性、晶圓代工業務分拆或獨立估值重塑空間，以及相較於高估值 AI 晶片同業的極低資產重置折價。
- **關鍵財務指標與持倉估值數據**：
  - 本次公開 13F 彙整資料主要來自 SEC 申報異動統計（FinancialTechWiz）；即時 Forward P/E、ROE、營收成長與自由現金流殖利率未包含於本次檢索摘要中，需另行調閱 Intel 最新 10-Q 財報與市場報價終端驗證。
- **催化劑 (Catalysts)**：先進製程節點良率突破、外部大型無廠晶片設計客戶（Fabless）代工訂單落地、潛在企業結構重組或資產剝離。
- **反向觀點 / 風險 (Cons)**：晶圓代工業務持續燒錢導致自由現金流承壓、x86 伺服器與 PC 市佔率遭 AMD 與 ARM 架構侵蝕、資本支出回報週期長且執行風險極高。
- **大師目標價 / 內在價值估計**：本次買進大師並未公開具體目標價；從多位對沖與科技基金同步建立部位研判，機構多將其視為高風險報酬比的深度轉機/戰略資產選擇權。
- **建議關注區間**：鑑於各基金具體 13F 均價與單檔權重未於公開摘要揭露，研究上建議以 **2026 Q3（7–9 月）區間成交量加權均價** 作為機構初始建倉參考錨點，並緊盯 2027 年 2 月 16 日公布之 **2026 Q4 13F**，觀察上述四位大師是否進一步加碼至 >2% 核心權重。

---

### 2. [QSR] Restaurant Brands International Inc. — 價值與品質積極派雙重重倉的特許經營現金牛
- **持有大師名單**：
  - **Seth Klarman** (Baupost Group)：持倉 **$480M**，佔投資組合 **9.51%**（第三大重倉股），2026 Q3 **維持不變** [QuantAbundance]。
  - **Bill Ackman** (Pershing Square)：持有 **22,007,079 股**，市值 **$1.56B**，佔總 13F 權重 **5.08%**（若扣除自持 Pershing Square 公司股份，佔其營運股票組合約 **7.6%**），2026 Q3 **維持不變** [SEC EDGAR / FollowTheFilings]。
- **共識邏輯彙整**：QSR 旗下擁有 Burger King、Tim Hortons、Popeyes 與 Firehouse Subs 等全球餐飲品牌，兼具 Klarman 看重的「高自由現金流安全邊際與抗通膨特許權（Franchise Royalties）」，以及 Ackman 青睞的「資本輕量化、北美門市翻新改革與國際展店複利能力」。兩位不同派系大師合計持有逾 20 億美元且雙雙維持高佔比，展現極高共識度。
- **關鍵財務指標與持倉估值數據**：
  - **2026 Q3 申報隱含價格**：約 **$71.08**（SEC 13F 市值 $1,564.26M ÷ 22.007M 股），近期追蹤報價約 **$79.68** [QuantAbundance]。
  - *註：即時 Forward P/E、ROE 與 FCF 殖利率未見於本次檢索摘要，建議參考 QSR 最新財報。*
- **催化劑 (Catalysts)**：Burger King「Reclaim the Flame」美國區門市改造帶動同店銷售（SSS）增長、Tim Hortons 國際擴張與冷飲品類滲透率提升、負債比去槓桿後的庫藏股回購加速。
- **反向觀點 / 風險 (Cons)**：中低收入消費族群對速食漲價的敏感度上升（促銷戰壓縮加盟商利潤率）、高槓桿資產負債表對利率維持高檔的利息負擔。
- **大師目標價 / 內在價值估計**：Ackman 長期將 QSR 視為其「核心永久複利資產」之一，未設短期賣出目標價；Klarman 則以其佔 Baupost 近一成倉位隱含對其內在價值安全邊際的肯定。
- **建議關注區間**：以兩位大師於 2026 Q3 申報基準價 **$71.00** 附近至近期報價 **$79.68** 區間作為機構長線持倉成本帶之觀察基準。

---

### 3. [AAPL] Apple Inc. — 股神與 Munger 門徒堅守的生態系複利基石
- **持有大師名單**：
  - **Warren Buffett** (Berkshire Hathaway)：持有 **227,917,808 股**，市值 **$75.90B**，佔投資組合 **24.95%（第一大重倉）**，2026 Q3 **股數維持不變** [SEC EDGAR / 13F.ai / FollowTheFilings]。
  - **Li Lu** (Himalaya Capital)：位列其僅 8 檔極度集中美股 13F 組合之列（約 **0.9%** 權重），2026 Q3 持續持有 [FrenzyCap / Ezra's Notes]。
  - *廣域共識*：名列 Dataroma「最多超級投資人持有 Top 10」名單 [Dataroma]。
- **共識邏輯彙整**：經歷 2024–2025 年階段性稅務與倉位再平衡減持後，Buffett 在 2026 Q3 停止減碼，將 Apple 穩定維持在近四分之一的投組核心。其邏輯在於無可取代的硬體安裝基數、高毛利服務營收（Services）的經常性現金流，以及長期強勁的自由現金流與股票回購對每股盈餘（EPS）的支撐。
- **關鍵財務指標與持倉估值數據**：
  - **2026 Q3 申報基準價格**：**$333.02**（$75,901.19M ÷ 227.92M 股）[FollowTheFilings]。
  - *註：即時 Forward P/E、ROE 與營收成長率未包含於本次檢索摘要。*
- **催化劑 (Catalysts)**：Apple Intelligence 邊緣端 AI 裝置換機週期延續、服務業務營收佔比與毛利率再創新高、印度與新興市場出貨擴張。
- **反向觀點 / 風險 (Cons)**：中國高階智慧型手機市場競爭加劇、歐美反壟斷監管針對 App Store 抽成與 Google 搜尋預設分潤協議的潛在衝擊、硬體估值倍數高於歷史均值。
- **大師目標價 / 內在價值估計**：Buffett 多次強調 Apple 是比其多數全資子公司更優質的企業；在 2026 Q3 停止減持並保留 $75.9B 部位，明確傳遞「核心資產長抱」訊號。
- **建議關注區間**：以 2026 Q3 Berkshire 申報估值水位 **$333** 上下作為長期機構持倉錨點，觀察市場回檔時的估值修復空間。

---

### 4. [SPCX] SpaceX — 宏觀與事件驅動巨頭逆勢狂買的太空與衛星基建龍頭
- **持有大師名單**：
  - **David Tepper** (Appaloosa LP)：2026 Q3 由 22.5 萬股暴增至 **3,883,329 股（暴增 17.3 倍 / +1,626%）**，躍升為第四大重倉股，佔比 **7.4%** [Data13F / Yahoo Finance]。
  - **Daniel Loeb** (Third Point)：2026 Q3 將持股規模擴大至原本的 **5 倍** [Yahoo Finance]。
- **共識邏輯彙整**：SpaceX (NASDAQ: SPCX) 在 2026 年 6 月後經歷約 **21%** 的股價回檔，反而吸引 Tepper 與 Loeb 兩大嗅覺敏銳的宏觀與事件驅動大師在 Q3 逆勢重押 [Yahoo Finance]。投資邏輯核心在於將 SpaceX 視為「低軌衛星寬頻（Starlink）全球壟斷現金流 + 商業太空發射霸權 + AI 數據與邊緣通訊基礎設施」的唯一公開上市載體。
- **關鍵財務指標與持倉估值數據**：
  - **2026 Q3 估計隱含價格**：以 Appaloosa 約 $7.6B 組合的 7.4%（約 $562M）除以 3.883M 股推算，Q3 末隱含參考價約 **$144–$145**，較 2026 年 6 月收盤價回跌約 21% [Data13F / Yahoo Finance]。
  - *註：即時 Forward P/E 與營運財務比率未見於本次檢索摘要。*
- **催化劑 (Catalysts)**：Starlink 用戶數與企業/航空/海事 ARPU 加速放量、Starship 商業化發射頻率提升與單位入軌成本驟降、潛在太空邊緣運算與直連手機業務變現。
- **反向觀點 / 風險 (Cons)**：新上市股票高波動與估值消化壓力、資本支出極為龐大、Starship 發射與法規監管延誤風險、主權衛星網路競爭。
- **大師目標價 / 內在價值估計**：Tepper 將其買進至高於 NVIDIA (6.0%) 的 7.4% 權重，顯示其認為 21% 的回調已提供極具吸引力的風險報酬比。
- **建議關注區間**：以 2026 Q3 Tepper 與 Loeb 大舉加碼之回檔後估值區間（2026 年 6 月高點回落約 20% 以上之位置，即 Q3 末約 **$145** 附近）作為重點追蹤區間。

---

### 5. [SE] Sea Limited — 宏觀與科技雙派系聯手看好的東南亞數位平台復甦標的
- **持有大師名單**：
  - **Stanley Druckenmiller** (Duquesne Family Office)：2026 Q3 **加碼 +45%**，佔投資組合 **3.7%** [Data13F]。
  - **Philippe Laffont** (Coatue Management)：2026 Q3 **新建倉**，市值 **$15.10M**（佔 13F 總額約 0.03%）[TradeFilings]。
- **共識邏輯彙整**：Druckenmiller 連續強化對東南亞與拉美電商/金融龍頭 Sea Limited 的佈局並加碼 45%，同時科技巨頭 Coatue 重新建立觀察倉。其核心邏輯在於 Shopee 在東南亞電商格局趨穩後的貨幣化率（Take Rate）提升、Garena 遊戲業務現金流回穩，以及數位金融（SeaMoney）的高成長與獲利槓桿釋放。
- **關鍵財務指標與持倉估值數據**：
  - Duquesne 組合 $4.15B 中佔比 3.7%（約 $153.6M），為其前十大中段核心成長持股之一 [Data13F]。
  - *註：即時 Forward P/E、GMV 成長率與 ROE 未包含於本次檢索摘要。*
- **催化劑 (Catalysts)**：電商業務 EBITDA 利潤率持續擴張、巴西與東南亞數位銀行放款規模穩健增長且信用成本受控、Garena 新遊戲上線帶動流水回升。
- **反向觀點 / 風險 (Cons)**：TikTok Shop、Temu 與 Lazada 在東南亞的價格與補貼競爭重燃、新興市場匯率波動、消費金融壞帳週期風險。
- **大師目標價 / 內在價值估計**：未公開目標價；Druckenmiller 將其配置於 3.7%（僅次於 NTRA、STX、AMZN 等前排重倉），顯示高度中期趨勢信心。
- **建議關注區間**：建議對照 2026 Q3（7–9 月）SE 股價交易區間與 2026 Q4 13F 是否見 Coatue 進一步放大倉位，作為動能確認訊號。

---

### 6. [ICE] Intercontinental Exchange, Inc. — 品質積極派與科技巨頭同步新建倉的金融數據基建
- **持有大師名單**：
  - **Bill Ackman** (Pershing Square)：2026 Q3 **新建倉**（與 Pershing Square、Alcon 並列 Q3 三大新建倉）[QuantAbundance]。
  - **Philippe Laffont** (Coatue Management)：2026 Q3 **新建倉**，市值 **$996.83M**，佔投資組合 **1.8%**（為 Coatue Q3 第四大新建倉）[TradeFilings]。
- **共識邏輯彙整**：ICE 擁有紐約證交所（NYSE）、全球能源與利率衍生品期貨交易所及龐大固定收益數據與房貸科技平台（含 Black Knight 整合）。Ackman 與 Laffont 在 2026 Q3 不約而同新建倉，看重的是交易所「雙邊網路效應＋高轉換成本＋利率與大宗商品波動受惠」的類壟斷收費商業模式，以及房貸科技數位化的週期底部反轉潛力。
- **關鍵財務指標與持倉估值數據**：
  - Coatue 單季即投入近 **$10 億美元 ($996.83M)** 建立 1.8% 部位，展現高度機構流動性與買盤決心 [TradeFilings]。
  - *註：即時 Forward P/E、營業利益率與債務槓桿比未包含於本次檢索摘要。*
- **催化劑 (Catalysts)**：聯準會利率路徑預期調整推升利率與能源期貨交易量、房貸利率若緩步下行帶動房貸發放與再融資軟體營收反彈、固定收益數據訂閱穩健成長。
- **反向觀點 / 風險 (Cons)**：高利率若持續壓抑美國房地產與房貸發放活動，將拖累房貸科技部門復甦斜率；併購整合後去槓桿進度與監管對交易所費用限制。
- **大師目標價 / 內在價值估計**：Ackman 一向偏好可預測性極高的特許基礎設施（類似其過往成功案例與目前持有的 SPGI）；兩大基金同步於 Q3 建倉，隱含當前估值具備中長期複利吸引力。
- **建議關注區間**：以 2026 Q3 兩位大師建倉季之市場均價作為機構成本基準帶；投資者可將 2026 Q4 13F 觀察 Ackman 是否續加碼作為確認指標。

---

### 7. [BRK.B] Berkshire Hathaway Inc. (Class B) — 價值核心與全市場超級投資人防禦共識
- **持有大師名單**：
  - **Li Lu** (Himalaya Capital)：持有 **1,108,318 股**，市值 **$551.9M**，佔其美股 13F 組合 **14.59%**（第四大重倉），2026 Q3 **維持持有** [FrenzyCap]。
  - **廣域超級投資人共識 (Dataroma)**：2026 Q3 共有 **9 位追蹤大師買進/加碼 BRK.B**，並列 Dataroma「最常持有 Top 10」與「最高組合權重 Top 10」榜單 [Dataroma / Vestr]。
- **共識邏輯彙整**：在股市估值偏高與地緣政治不確定性背景下，Berkshire 憑藉龐大的美國國債現金儲備、保險浮存金（Float）收益、鐵路與能源實業，成為頂級機構的「防禦型複合配置」。Li Lu 長年將近 15% 美股資金停泊於此，且 Q3 吸引 9 位 Dataroma 大師淨買入，體現市場對抗波動資產配置的需求。
- **關鍵財務指標與持倉估值數據**：
  - **2026 Q3 申報隱含價格**：約 **$497.96**（$551.9M ÷ 1.1083M 股）[FrenzyCap]。
  - *註：即時 P/B（股價淨值比）、現金儲備總額與營業利益數據未見於本次檢索摘要，建議參考 Berkshire 季度財報。*
- **催化劑 (Catalysts)**：龐大現金儲備在市場劇烈修正時進行大型併購或庫藏股回購之「看跌期權」價值、保險承保利潤與短期美債利息收入維持高檔。
- **反向觀點 / 風險 (Cons)**：後巴菲特時代管理層交接與資本配置紀律的長期檢驗、短期利率大幅下降將壓縮現金部位利息收益、美國消費與工業放緩對 BNSF 鐵路及實業之影響。
- **大師目標價 / 內在價值估計**：Li Lu 以 14.59% 重倉表明對 Berkshire 內在價值穩健複合增長的長期信任，視其為等同現金替代品的優質複合資產。
- **建議關注區間**：參考 2026 Q3 大師集中買進及持倉估值水位 **$495–$500** 附近，並追蹤公司實施庫藏股回購之 P/B 估值區間。

---

### 8. [AMZN] Amazon.com, Inc. — 全市場持有度第一、核心派系重倉但對沖基金出現分歧
- **持有大師名單**：
  - **Seth Klarman** (Baupost Group)：市值 **$933M**，佔比 **18.49%（第一大重倉）**，2026 Q3 **維持持有** [QuantAbundance]。
  - **Stanley Druckenmiller** (Duquesne)：佔比 **4.6%**，2026 Q3 **大幅加碼 +43%** [Data13F]。
  - **Bill Ackman** (Pershing Square)：持有 **8,505,779 股**，市值 **$2.12B**，佔總 13F **6.88%**（營運組合約 10.3%），Q3 僅微調 **-0.7%** [FollowTheFilings]。
  - **David Tepper** (Appaloosa)：佔比 **14.7%（第二大重倉）**，Q3 **小幅減碼 -11%** [Data13F]。
  - **Daniel Loeb** (Third Point)：Q3 **清倉退出**（賣出約 $417.1M）[WallStPal]。
  - *廣域共識*：Dataroma 統計 **37–38 位大師持有（並列全市場第一）**，Q3 獲 **15 位大師買進/加碼（全市場第二多）**；但 SuperinvestorRadar 顯示 16 買 vs 18 賣，整體呈高位換手 [Dataroma / Bizwire / SuperinvestorRadar]。
- **共識邏輯彙整**：AMZN 是少數同時獲得價值派大師（Klarman 第一大重倉近兩成）與宏觀成長派（Druckenmiller 加碼 43%）高度認同的巨頭。核心邏輯在於 AWS 雲端與 AI 工作負載的商業化護城河、零售物流區域化（Regionalization）帶來的北美營業利潤率結構性躍升，以及高毛利 Prime 廣告業務的持續變現。
- **關鍵財務指標與持倉估值數據**：
  - **2026 Q3 持倉基準價**：**$249.15**；近期追蹤價約 **$269.30–$270.02**；52 週區間 **$196.00 – $287.20** [Dataroma / QuantAbundance]。
  - *註：即時 Forward P/E、AWS 營收年增率與 FCF 殖利率未包含於本次檢索摘要。*
- **催化劑 (Catalysts)**：AWS 生成式 AI 算力與自研晶片（Trainium/Inferentia）需求釋放、零售與廣告利潤率超預期、自由現金流轉化率攀升。
- **反向觀點 / 風險 (Cons)**：AI 基礎設施巨額資本支出（CapEx）短期壓抑折舊與自由現金流（這也是 Loeb 清倉與 Tepper 微減 11% 的潛在考量之一）、跨境低價電商競爭與消費支出降溫。
- **大師目標價 / 內在價值估計**：Klarman 將近 1/5 股票部位押注 AMZN 且於 $249 附近紋絲不動，顯示其對長期現金流折現內在價值的強烈信心。
- **建議關注區間**：觀察 2026 Q3 大師加碼與持有基準價 **$249** 一帶（52 週中段支撐）至近期高檔 **$270–$287** 區間之籌碼換手情況。

---

### 9. [NVDA] NVIDIA Corp. — AI 算力買盤重新回流、多空比顯著翻正
- **持有大師名單**：
  - **David Tepper** (Appaloosa LP)：佔比 **6.0%**，2026 Q3 **加碼 +31%** [Data13F]。
  - **廣域超級投資人共識**：Dataroma 統計 Q3 獲 **13 位超級投資人買進/加碼（並列第三多）**；SuperinvestorRadar 亦顯示 **13 位買家對僅 8 位賣家（淨買入比 62%）**，共 21–22 位大師持有，是科技巨頭中極少數在 Q3 呈現明確「買家大於賣家」的標的 [Dataroma / SuperinvestorRadar / Bizwire]。
- **共識邏輯彙整**：經歷劇烈波動後，部分對沖基金逢低回補 AI 算力核心龍頭。Tepper 在重倉 Micron (17.6%) 的同時加碼 NVDA 31%，並搭配新建倉 Oracle (2.3%) 與半導體設備（LRCX +63%、AMAT 新建倉、ASML +30%），建構完整的「全棧式 AI 算力產業鏈」多頭部位。
- **關鍵財務指標與持倉估值數據**：
  - **2026 Q3 持倉基準價**：**$228.38**；近期追蹤價 **$144.10**；52 週區間 **$118.25 – $242.98** [Dataroma]。*(註：股價於 Q3 至年底間呈現大幅度區間波動；即時 Forward P/E 與毛利率未見於本次檢索摘要。)*
- **催化劑 (Catalysts)**：新世代 AI 晶片平台於超大規模雲端業者（Hyperscalers）與主權 AI 客戶的持續部署、企業軟體生態（CUDA / NIM）軟體訂閱營收放量。
- **反向觀點 / 風險 (Cons)**：52 週高低價差極大（$118–$242），反映市場對 AI 資本支出見頂與雲端巨頭自研 ASIC 替代效應的高度敏感；出口管制與地緣政治限制。
- **大師目標價 / 內在價值估計**：Dataroma 13 位買家於 $228 附近基準積極承接或加碼，而後續股價回落至 $144 左右（接近 52 週下緣區間）更使多空估值張力成為 2026 Q4 13F 最大看點。
- **建議關注區間**：52 週下緣 **$118–$145** 區間遠低於 2026 Q3 大師加碼基準價 **$228**，投資者需密切留意 2027 年 2 月公布之 Q4 13F 是否出現機構趁低大舉加碼或止損訊號。

---

### 10. [GOOGL / GOOG] Alphabet Inc. — 股神罕見斥資 43 億美元重磅建倉，價值與成長派上演大換手
- **持有大師名單**：
  - **Warren Buffett** (Berkshire Hathaway)：2026 Q3 **重磅新建倉** 約 **1,785–1,790 萬股**（Class C），市值 **$4.3B–$4.4B**，直接躍居 Berkshire 前十大持股（佔比約 **1.4%**）[Yahoo Finance]。
  - **Li Lu** (Himalaya Capital)：合計持有近 **500 萬股**（GOOGL 2,543,300 股 $875.1M，佔 **23.14%** ＋ GOOG 2,451,300 股 $835.3M，佔 **22.09%**），合計佔其美股 13F **高達 45.23%**，**維持核心持股** [FrenzyCap]。
  - **減碼派**：**Seth Klarman** (-31%)、**Terry Smith** (-$277.2M，降至 2.6%)、**David Tepper** (-46%，降至 4.5%) [QuantAbundance / WallStPal / Data13F]。
  - *廣域共識*：35 位超級投資人持有，Q3 有 11 位買進/加碼（Dataroma 第五多），但整體為 11 買 vs 16 賣 [Dataroma / SuperinvestorRadar]。
- **共識邏輯彙整**：Buffett 在 2026 Q3 打破過往錯失 Google 的遺憾，做出自 2016 年買進 Apple 以來最具指標性的科技巨頭建倉，與 Li Lu 高達 45% 的持倉形成「極致價值護城河派」的強烈共鳴。其看重搜尋與 YouTube 雙壟斷的自由現金流製造能力、Google Cloud 獲利起飛、DeepMind 與 Waymo 的隱藏選擇權，以及相較其他科技巨頭更具安全邊際的估值倍數。
- **關鍵財務指標與持倉估值數據**：
  - **2026 Q3 持倉基準價**：**$340.74**（Li Lu 申報隱含價約 **$344.08**）；近期追蹤價 **$289.59**；52 週區間 **$255.83 – $403.65** [Dataroma / FrenzyCap]。
  - *註：即時 Forward P/E、ROE 與搜尋營收成長率未包含於本次檢索摘要。*
- **催化劑 (Catalysts)**：Berkshire 新建倉效應帶動價值型機構資金再評價（Re-rating）、AI Overviews 帶動商業化搜尋轉換率提升、Google Cloud 營業利潤率擴張與 Waymo 商業化估值釋放。
- **反向觀點 / 風險 (Cons)**：這正是 Klarman、Smith 與 Tepper 在 Q3 減碼的原因——AI 搜尋代理競爭威脅長期搜尋份額、美國司法部（DOJ）反壟斷補救措施不確定性、資本支出高企壓抑短期自由現金流。
- **大師目標價 / 內在價值估計**：Buffett 與團隊選擇在 Q3（$340 上下）大舉投入逾 43 億美元，隱含 Berkshire 評估其風險調整後長期內在回報率已優於保留現金或同業替代品。
- **建議關注區間**：近期價格 **$289.59** 已低於 2026 Q3 Berkshire 建倉基準帶（約 **$340**，亦接近 **$255–$290** 的 52 週下半區間），具備機構安全邊際觀察參考價值。

---

## 5. 板塊 / 主題分布分析

### 5.1 Top 10 產業板塊分布（圓餅圖結構解析）
在本次入選的 Top 10 大師共識個股中，產業分布呈現「**硬體算力＋平台科技為軸，金融與消費護城河為輔**」的均衡配置：
- **科技與半導體 (40%, 4 檔)**：`INTC`、`AAPL`、`NVDA`、`SE` *(含網際網路平台)*
- **通訊服務 / 航太基建 (20%, 2 檔)**：`GOOGL/GOOG`、`SPCX`
- **金融服務與基礎設施 (20%, 2 檔)**：`ICE`、`BRK.B`
- **非必需消費與零售雲端 (20%, 2 檔)**：`QSR`、`AMZN`

```
[Top 10 板塊佔比示意]
  科技 / 半導體 / 數位平台  ████████████████  40% (INTC, AAPL, NVDA, SE)
  金融與交易所基礎設施      ████████          20% (ICE, BRK.B)
  通訊 / 搜尋 / 航太衛星    ████████          20% (GOOGL, SPCX)
  非必需消費 / 餐飲 / 零售  ████████          20% (QSR, AMZN)
```

### 5.2 2026 Q3 大師共識三大投資主題與市場循環定位
1. **主題一：AI 產業鏈的「估值紀律與分化輪動」**
   大師不再無差別買進所有 AI 概念股，而是出現精準分化：Tepper 重倉記憶體與設備（MU、LRCX、ASML）並回補 NVDA，同時多派系聯手抄底晶圓落後股 INTC、Buffett 進場估值相對溫和的 GOOGL；反之對高估值或資本開支爭議較大的軟體/平台（MSFT、META、TSM）則出現明顯減碼獲利。
2. **主題二：跨派系對「實體基建與類壟斷收費橋（Tollbooths）」的青睞**
   從金融交易所（ICE）、太空通訊與發射壟斷（SPCX）、全球特許餐飲（QSR）到蘋果與波克夏生態系，頂級資金正強化「抗通膨、定價權強、現金流可預測」的底層基礎設施配置。
3. **市場循環位置判讀**：
   綜合 SuperinvestorRadar 48% 買進比例（略高於歷史均值）與大型科技股高位換手、防禦金融股（BRK.B 9 買家、ICE 雙新建倉）及轉機股（INTC 8 機構買進）崛起研判，當前美股極可能處於**「中後週期擴張伴隨高估值再平衡（Late-Cycle Selectivity & Rotation）」**階段——機構並未全面看空退場，但明顯透過分散至低估值價值股與實質基礎設施來對沖動能回撤風險。

---

## 6. 大師持倉異動警示 (Divergence Alerts)

本節聚焦於 **核心大師之間出現劇烈多空分歧**，以及 **雖然廣域買家數多、但核心大戶集體減碼** 之高警示個股：

| 警示代碼 | 公司名稱 | 分歧雙方與最新 Q3 異動 | 分歧背後的深層觀點差異 |
| :--- | :--- | :--- | :--- |
| **META** | Meta Platforms | **多方**：Loeb (Third Point) **新建倉 10.5% ($475M)**；Dataroma **16 買進**（全市場第一）。<br>**空方**：Terry Smith **-42%**、Tepper **-22%**、Ackman **-11.4%**；SuperinvestorRadar 呈現 **16 買 vs 16 賣**。 | 雖然整體機構仍在抄底（Q3 基準價 $725），但核心品質與宏觀大師對 META 龐大 AI 與元宇宙資本支出（CapEx）的回報週期轉趨謹慎，選擇高位大幅降倉；Loeb 則以事件驅動視角押注財報回檔後的強勁廣告變現韌性。 |
| **TSM** | 台積電 (ADR) | **多方**：Dataroma **9 筆買進/加碼**（Top 10 最常持有）。<br>**空方**：Druckenmiller **暴砍 -94.5%**（單季削減 6.1% 組合權重，為其 Q3 最大賣出）；Tepper 小幅減碼 **-4.5%**（維持 9.5% 重倉）。 | 宏觀大師高度敏感地緣政治風險與晶圓代工週期波動，Druckenmiller 幾乎清倉式獲利了結，將資金轉向存儲設備（STX +180%）與本土製造等題材；而長線結構多頭仍看重先進製程不可替代性。 |
| **V / MA** | Visa & Mastercard | **多方**：Laffont (Coatue) **同步新建倉 V ($926M, 1.7%) 與 MA ($883M, 1.6%)**。<br>**空方**：品質派鼻祖 Chuck Akre 同步減碼 **V (-16%) 與 MA (-12%)**（仍分別為其 7.6% 與 22% 重倉）。 | Akre 屬長期極高集中持股（MA 佔比逾兩成）的獲利再平衡與估值紀律調整；Coatue 則將雙寡頭支付網路視為穩健的 Fintech 現金流避風港，形成典型的「老牌品質減倉、科技對沖接棒」格局。 |
| **MSFT** | Microsoft | **多方**：Dataroma **13 買進/加碼**、38 家機構持有。<br>**空方**：Ackman **大砍 -34.5%**（減持 $1.1B）；Terry Smith 減碼 **$414M**；SuperinvestorRadar 呈現 **14 買 vs 19 賣（淨賣出）**。 | 反映高權重品質投資人對 Microsoft 巨額 AI 資料中心資本投入與 Copilot 企業端營收加速斜率落差的擔憂，引發從品質成長派撤出的「共識度降溫」警訊。 |
| **AMR** | Alpha Metallurgical | **Pabrai 減碼 -67.0%**（佔比從 26.11% 驟降至 7.9%），同步加碼 HCC (+7.1%) 與 RIG (+39.6%)。 | 深度價值大師內部的煤炭與能源週期輪動，反映對特定焦煤生產商成本與價格彈性預期的調整。 |

---

## 7. 結論與投資者行動框架

### 7.1 本季（2026 Q3）大師共識核心結論
1. **估值安全邊際回歸主流**：從 Warren Buffett 斥資 43 億美元進場 Alphabet、Klarman 重倉 Amazon 與 QSR，到 Li Lu 堅守 Alphabet 與 Berkshire，頂級價值資本在 2026 Q3 展現出高度耐心的逆勢配置紀律。
2. **科技股不再單邊齊漲，轉向「選擇性轉機＋實體基建」**：大資金從單純追逐 Mag-7（如 MSFT、META 遭多位核心大師減持）分流至具轉機潛力的 **Intel (INTC)**、太空衛星基建 **SpaceX (SPCX)**、金融交易所 **ICE** 以及具定價權的 **Amazon / NVIDIA**。

### 7.2 風險提示與「盲目跟單陷阱 (Copycat Trap)」防範
- **45 天申報延遲風險**：13F 僅反映 **2026 年 9 月 30 日** 之美股多頭部位，截至 2027 年 1 月 1 日已相隔一個完整季度。期間如 NVDA（由 Q3 基準 $228 波動至 $144）或 GOOG（由 $340 波動至 $289）皆經歷劇烈價格變化，大師可能已於 2026 Q4 進行反向操作。
- **缺口盲區**：13F **不揭露放空部位、期貨避險、現金比例與非美股海外持股**（例如 Li Lu、Terry Smith、Pabrai 皆有大量亞洲或歐洲市場部位未顯示於美股 13F 中）。
- **投資性格錯配**：如 Druckenmiller（單季開 16 倉、清 42 倉）與 Tepper 屬高周轉宏觀交易者，若散戶僅憑 13F 延遲資訊追價，極易遭遇大師已高檔獲利了結的流動性風險。

### 7.3 建議觀察節奏
- **短期關鍵時點（2027 年 2 月 16 日前後）**：美國 SEC 2026 Q4 Form 13F 法定截止日。建議重點追蹤：(1) **INTC** 是否從四位大師的小幅建倉升級為核心重倉；(2) **Berkshire Hathaway** 是否在 GOOG 回檔至 $290 區間時進一步加碼；(3) **NVDA** 在跌破 $150 區間後究竟獲得更多大師抄底還是遭止損減持。
- **季度檢視紀律**：將大師共識清單作為**「機構級股票池初篩（Idea Generation）」**，待每季 13F 更新後，搭配公司最新 10-Q/10-K 財務報表之自由現金流與估值倍數獨立評估，切忌單純依賴單季持倉符號進行決策。

---

## 參考資料清單 (References)
1. **SEC EDGAR Original 13F-HR Filings (Q3 2026, Period Ending 2026-09-30)**:
   - Berkshire Hathaway Inc. (CIK 0001067983): https://www.sec.gov/Archives/edgar/data/1067983/000119312526463399/xslForm13F_X02/primary_doc.xml
   - Pershing Square Inc. (CIK 0002026053): https://www.sec.gov/Archives/edgar/data/2026053/000117266126005427/0001172661-26-005427.txt
   - Baupost Group LLC (CIK 0001061768): https://www.sec.gov/Archives/edgar/data/1681622/000106176826000015/0001061768-26-000015-index.htm
   - Coatue Management LLC (CIK 0001135730): https://www.sec.gov/Archives/edgar/data/1135730/000091957426007862/0000919574-26-007862.txt
2. **Aggregated Super-Investor Consensus Databases**:
   - Dataroma Superinvestors Q3 2026 Top Buys & Most Owned: https://www.dataroma.com/m/g/portfolio_b.php?L=1&o=c&q=q & https://dataroma.com/m/home.php/1000
   - SuperinvestorRadar Q3 2026 Analysis (85 Superinvestors): https://superinvestorradar.de/en/analysis/q3-2026/
   - GuruFocus Q3 2026 Guru 13F Report (83 Premium Gurus): https://www.gurufocus.com/news/9206073/gurufocus-guru-13f-report-what-top-investors-bought-in-q3-2026
   - Vestr Q3 2026 Convergence Report: https://vestr.fr/en/articles/article-convergence-report-q4
   - Bizwire India Q3 2026 Superinvestor Ownership Summary: https://www.bizwire.in/news/finance/what-did-super-investors-buy-on-wall-street-last-quarter
   - FinancialTechWiz Q3 2026 13F Filings Summary (INTC, Tiger Global, Coatue): https://www.financialtechwiz.com/13f/2026-q3/
3. **Individual Guru Q3 2026 Portfolio Trackers & News Verification**:
   - Berkshire Hathaway Q3 2026 (FollowTheFilings / 13F.ai / Yahoo Finance / StockAnalysis / CrowdfundedWealth): https://followthefilings.com/manager/0001067983-berkshire-hathaway-inc , https://13f.ai/fund/1067983/holdings , https://finance.yahoo.com/news/warren-buffett-berkshire-snaps-major-212300418.html , https://stockanalysis.com/news/berkshire-q3-2026-13f-delta-bank-of-america/
   - Li Lu / Himalaya Capital Q3 2026: https://www.frenzycap.com/hedge-funds/1709323 , https://holdings.ezrasnotes.com/m/li-lu/2026-q3.html
   - Mohnish Pabrai / Dalal Street Q3 2026: https://tradefilings.com/filing/0001549575-26-000023 , https://stockslash.com/investors/portfolio/dalal_street_mohnish_pabrai/holdings
   - Seth Klarman / Baupost Group Q3 2026: https://quantabundance.com/portfolios/baupost-group , https://seekingalpha.com/article/4971242-seth-klarman-baupost-group-holdings-q3-2026-update
   - Bill Ackman / Pershing Square Q3 2026: https://followthefilings.com/manager/0002026053-pershing-square-inc , https://quantabundance.com/portfolios/pershing-square
   - David Tepper / Appaloosa Q3 2026: https://data13f.com/m/appaloosa , https://finance.yahoo.com/markets/stocks/articles/spacex-slumped-since-june-3-150350747.html
   - Stanley Druckenmiller / Duquesne Q3 2026: https://data13f.com/m/duquesne-family-office
   - Terry Smith (Fundsmith), Chuck Akre (Akre Capital), Daniel Loeb (Third Point) Q3 2026: https://9to5investing.com/famous-investors , https://wallstpal.com/reports/13f/ , https://econglance.com/13f
   - Philippe Laffont / Coatue Management Q3 2026: https://tradefilings.com/filing/0000919574-26-007862
   - Scion Asset Management (Michael Burry) Deregistration Verification: https://yieldterminalpro.com/articles/q3-2026-13f-filings-tracker