# Web 編排層「loop editorial」

適用：公開網站、產品官網、說明頁、落地頁（例如 `ya-mic.github.io/ymzz-loop`、`ya-mic.github.io/ymzz`）。
不適用：稟冊這類高密度產品介面（仍用 `tokens.css` 的 14px 正文與 `product-playbook.md`）、Office 檔案。

檔案：

| 檔案 | 用途 |
|---|---|
| `assets/loop-editorial/loop-editorial.css` | 可直接載入的 token 與組件配方。先載 `assets/tokens/tokens.css`，再載這個。 |
| `assets/loop-editorial/loop-editorial.js` | 導覽膠囊、底部位置膠囊、收合、12 小時錶盤、進場與計數。無依賴、無網路、CSP 安全。 |
| `assets/loop-editorial/demo.html` | 驗收頁。打開就能看到全部配方，淺色、暗色、手機、桌面都能測。 |
| `assets/loop-editorial/screens/` | demo 截圖：1440 淺色首屏、390 暗色捲動後（導覽已收縮、膠囊指向當前區塊）。 |

## 1. 這套設計好在哪（白話）

1. **只用一種無襯線字**。中文、英文、數字都是同一種乾淨的字（Inter + 系統黑體）。眼睛不用在兩種字之間切換，所以整頁看起來安靜。
2. **字號少，而且會跟著螢幕長大**。整站只有 8 級字號，每一級都是「最小值到最大值」的連續縮放（`clamp`）。手機上不會擠，大螢幕上不會空。
3. **卡片浮在略深的米色底上**。底色 `#F1ECE0` 比卡片稍深一點，卡片不用粗陰影就能分層。邊線只有 7% 的墨色。
4. **頂部導覽會「收」**。第一屏時導覽和首屏卡片一樣寬；整個首屏滑過去以後，它在約 96px 的捲動距離內縮成內容欄寬，圓角變大，玻璃變霧。你知道自己已經離開首頁區了，但導覽一直在。
5. **底部有一顆「你在哪」的膠囊**。每個區塊一個點。當前區塊的點變大、變色、底色變亮；捲動越深，前面的點越「結霜」。手機上只剩點，不擠文字。
6. **長內容先收起來**。常見問題用 `details`，`+` 轉 45° 變 `×`；卡片用一個圓形箭頭按鈕收合，手機預設收起次要卡片。
7. **動作慢進快停**。大部分動效用同一條曲線 `cubic-bezier(.22,1,.36,1)`：起步快、收尾很輕，0.3–0.9 秒。開「減少動態」的人看到的是直接到位。
8. **真的會走的錶盤**。12 小時一圈 360°，只有一圈光環和一個光點，跟著裝置自己的時區走，每秒自我校正。

## 2. 原始碼來源（Ya-MiC/ymzz-loop，product@`ed40e7e`）

只記錄原始碼裡真的存在的值。`style.css` 是多年疊加的檔案，同一個變數會被後面的規則覆寫；表中列的是**最後生效**的那一行，並以 Chromium 計算值核對（1440 與 390 寬，淺／暗，雲箋／陶土）。

| 項目 | 值 | 來源 |
|---|---|---|
| 正文字體 | `"Inter","Noto Sans TC","Noto Sans SC","Noto Sans KR","PingFang TC","Apple SD Gothic Neo","Malgun Gothic","Microsoft YaHei",system-ui,sans-serif` | `site/style.css:1091` |
| 標題字體 | `"Fraunces","Noto Serif TC","Noto Serif SC","Noto Serif KR","Songti TC","Source Han Serif",ui-serif,Georgia,serif` | `site/style.css:1090`；`h1,h2` 用它（`:832`） |
| 程式碼字體 | `"JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace` | `site/style.css:1092` |
| 字型檔 | Inter、Fraunces、JetBrains Mono 自託管 woff2，`unicode-range` 只含拉丁；中日韓落到系統字 | `site/style.css:2-4` |
| 字號 8 級 | `--t-xs` … `--t-4xl`（另有 `5xl`、`6xl`） | `site/style.css:297-299` |
| 行高、字距 | `--lh-tight:1.08 --lh-snug:1.35 --lh-body:1.65 --tr-display:-.02em --tr-label:.08em` | `site/style.css:300` |
| 中日韓覆寫 | `--lh-tight:1.25 --lh-snug:1.5 --lh-body:1.85 --tr-display:0 --tr-label:.02em` | `site/style.css:306` |
| 間距 | `--s1 .25rem` … `--s8 4rem`（4px 網格） | `site/style.css:302` |
| 版心 | `--measure:62ch`；`--content-w:min(72rem, 100vw − 2×edge-x)` | `site/style.css:13`、`:2542` |
| 淺底／卡片 | `--ground:#F1ECE0`、`--paper:#F8F6EF`、`--panel:color-mix(#fff 70%, paper)` | `site/style.css:1103-1105` |
| 陶土淺 | `--ground:#E8E3CC`、`--paper:#F1ECDC`、`--panel:color-mix(#fff 62%, paper)` | `site/style.css:1113-1115` |
| 暗色雲箋 | `--ground:#2A241D`、`--panel:#352E25`、`--ink:#E6E1D5` | `site/style.css:1121-1123` |
| 暗色陶土 | `--ground:#2F2A22`、`--panel:#3A3329` | `site/style.css:1130-1131` |
| 標籤墨色 | 淺 `--ink-3:#7A7268`；暗 `#C2BBB0` | `site/style.css:2190`、`:2249` |
| 主按鈕紫 | 雲箋 `--cocoa:#8F78B8` | `site/style.css:1109` |
| 動效曲線 | `--e:cubic-bezier(.22,1,.36,1)`、`--ease:cubic-bezier(.2,.7,.2,1)`、`--d1 300ms --d2 600ms --d3 900ms` | `site/style.css:12`、`:214` |
| 頂部導覽 | sticky，`inset-block-start:var(--frame)`；寬度 `hero-w − nav-p × (hero-w − content-w)`；圓角 `1.1rem + nav-p × 4rem`；玻璃 `blur(8px + nav-p×10px)`；0.55s | `site/style.css:2974-3000`、`:3632-3680` |
| 導覽收縮時機 | 首屏底邊離開視窗後，捲動 96px 內 `--nav-p` 0→1；捲動時凍結首屏寬避免抖動 | `site/app.js:575-648` |
| 閱讀進度線 | 頂部 3px，`scaleX(--read-p)`，天藍→淡紫→荷粉漸層 | `site/style.css:1175-1192` |
| 底部位置膠囊 | 固定底部、安全區、`max-inline-size:min(42rem,96vw)`；當前項 `aria-current`；手機 ≤40rem 只剩點 | `site/style.css:2350-2422`、`:3686-3762`、`:4193-4204` |
| 位置判定 | IntersectionObserver，`rootMargin:"-28% 0px -45% 0px"`，取可見比例最大的區塊 | `site/app.js:651-715` |
| 收合 | `details` 的 `+` 轉 45°；卡片 `.fold-tog` 圓鈕 2.25rem、箭頭 45°↔225°；手機預設收起 | `site/style.css:188-191`、`:1367-1400`；`site/app.js:729-755` |
| 錶盤 | SVG `r=84` 光環（寬 15、透明 .16）＋環（寬 5、.62）＋髮絲線；光點 `r=4.2`；12h=360° | `site/style.css:2561-2592`；`site/app.js:31-84` |
| 計數 | 進入視窗後 900ms，ease-out quart | `site/app.js:209-215` |
| 斷點 | `68rem`（三欄→一欄）、`48rem`（手機）、`40rem`（膠囊只剩點）、`90rem` | `site/style.css:205-206`、`:1293`、`:2414` |
| 減少動態 | 全站動畫關閉；導覽直接用內容寬；錶盤每分鐘跳一次 | `site/style.css:207`、`:3660-3669`；`site/app.js:47` |

## 3. 字型立場：全部無襯線

使用者在 2026-11-29 明確說喜歡「文字沒有襯線」。ymzz-loop 的原始碼其實把 `h1`、`h2` 和錶盤時鐘交給 Fraunces（襯線拉丁）加襯線中文備援。在沒有安裝思源宋體、宋體的機器上，中文標題會落到黑體，看起來是無襯線；但英文字和數字（例如「在 Notion 寫」裡的 *Notion*、時鐘 `21:41`）仍是襯線。

因此本層：

- `--le-f-display` 預設等於 `--le-f-body`（無襯線）。
- loop 的襯線堆疊只保留為 `--le-f-display-serif-latin`，預設不用。要用時，只能用在 `--t-xl` 以上的拉丁字標題，不能用在數字、正文、按鈕或中文。
- 中文繁、簡、韓備援順序沿用 loop：Noto Sans TC → SC → KR → PingFang TC → Apple SD Gothic Neo → Malgun Gothic → Microsoft YaHei → system-ui。Windows 繁中若想要更貼近的字形，可在 YaHei 前加 `"Microsoft JhengHei"`；這是建議，不是 loop 原值。

## 4. 統一尺寸：字號與數字

### 4.1 為什麼 loop 的阿拉伯數字看起來亂（白話）

在 ymzz-loop 首頁（1440 寬）我們把每一段含數字的文字都量了一次，共 83 處，出現 **9 種字號**、**3 種字體**、**2 種數字寬度**：

- 首屏三個「大數字」三個樣子：日期 `29` 是 45.6px 粗 600，時鐘 `21:41` 是 34.4px 襯線，統計 `$0 / 600 / 4` 是 40px 粗 500。它們並排在第一屏，眼睛會覺得「誰都不是主角」。
- 同樣是序號 `01 02 03`，有五種寫法：12.96px 粗 500（快速上手、資料流、好處卡）、12.96px 粗 600 而且比例寬（`01 —`）、17px 粗 400（今日頁）、12.48px（日曆）。
- 倒數 `18h 50m`、`07:00 UTC`、日期 `11/28` 用等寬程式字 JetBrains Mono；隔壁的數字用 Inter。一個是打字機味，一個是書本味。
- 有些數字是等寬（`tabular-nums`），有些被規則改回比例寬，同一欄上下對不齊。

所以不是「數字太大或太小」，而是**同一種角色的數字沒有同一個樣子**。

### 4.2 規則

1. **字號只從 7 級階梯取（`--t-xs` … `--t-4xl`），相鄰兩級在 360px 和 1440px 都至少差 4px，並取整數 px**：

   | Token | 360px | 1440px | 角色 |
   |---|---|---|---|
   | `--t-xs` | 12 | 13 | 標籤、序號、圖說、程式區塊 |
   | `--t-base` | 16 | 17 | 正文、表格、次要說明（原 15px 的 `--t-sm` 併入這級） |
   | `--t-lg` | 20 | 21 | 卡片標題 h3 |
   | `--t-xl` | 24 | 28 | 小節標題 |
   | `--t-2xl` | 28 | 40 | 區塊 h2（窄頁）、首屏大數字 |
   | `--t-3xl` | 36 | 64 | 區塊 h2（寬頁）、子頁 h1 |
   | `--t-4xl` | 44 | 88 | 首頁 h1、頁尾大字 |

   中間寬度線性插值（`clamp()`，以 360→1440 為兩端），支援 `round()` 的瀏覽器取整數 px。**每頁上限：長頁面（官網、產品頁、說明頁）最多 6 種字號，取代 Ludi 的 4 種（按用戶 2026-11-30 決定）；工具型單屏介面（App、後台、面板）仍最多 4 種。** 頁尾大字、載入字等裝飾字也算在內，要併進階梯上已用到的一級，不另開一級。**一頁實際用到的級數要盡量少**：同一頁先問能不能用字重、灰階或間距表達，不加新的一級。新需求不得在兩級之間另設字號。
2. **數字只有四種角色，一個角色一個樣子**：

| 角色 | Token | 例子 |
|---|---|---|
| 首屏大數字 | `--num-hero`（= `--t-2xl`，28→40px，粗 500，暗色 400） | 時鐘、日期、`$0` `600` `4` |
| 序號 | `--num-index`（= `--t-xs`，12→13px，粗 600，暗色 500） | `01` `02` `03`、日曆日數 |
| 句中數字 | `.num-inline`：跟著所在那行，不另設字號 | 「連續 128 天」、`46%` |
| 程式與檔名 | `--le-f-code` | `1128_0700_utc.md`、`npm i` |

3. **全站數字等寬、齊線**：`font-variant-numeric: tabular-nums lining-nums`。表格、計時、計數、價格必須等寬，數字跳動時才不會左右抖。
4. **時間、日期、百分比不是程式碼**，用正文無襯線，不用等寬程式字。
5. **單位與數字**：句中數字和單位同字號。首屏大數字旁的單位（天、h、m、%）用 `.unit`，取正文那一級（`--t-base`）、粗 500、ink-2，緊貼數字（不另設 0.62em 這種階梯外的字號）；貨幣符號 `$` 與數字同字號。
6. **中西混排基線**：數字與中文同一行時共用一條基線（`align-items: baseline`），不要用 `vertical-align: middle` 把數字往上推。行內圖示下移 0.125em。
7. **RTL**：版本號、時間、金額、指標數字用 `<bdi dir="ltr">` 或 `.num-ltr`，在阿拉伯語介面也保持左到右。
8. **最小字號 12px**（`--t-xs` 的下限）。表單控制項繼承頁面字號，不用瀏覽器預設的 13.33px。
9. **間距 4px 網格**：所有 padding、margin、gap 落在 4 的倍數。流體值（`clamp()`、`em`）用 `round(nearest, 值, 4px)` 取整；`scripts/ludigrid.py style.css` 會在樣式表尾端生成一層 `@supports` 取整規則（選擇器與順序不變，所以層疊不變；不支援 `round()` 的瀏覽器保留原值）。

### 4.3 這些規則參考了哪些公開原則

只吸收原則，用自己的話寫；沒有複製程式碼或段落。

| 原則 | 倉庫與檔案 | 授權 |
|---|---|---|
| 字號階梯收斂（≤4 種），12px 最小；層級先靠字重、灰階、間距 | Ludi-Herry/desktop-agent-ui `SKILL.md`（第 6 條）、`references/components-motion.md` | MIT |
| 「大數字 → 標題 → 正文 → 輔助」四檔，消滅只差 1–2px 的層級 | Ludi-Herry/b-end-design-system-skill `references/01-design-tokens-and-foundations.md` | MIT |
| 動態數字、金額、倒計時一律 `tabular-nums` | 同上 `01-design-tokens…`；Ludi-Herry/mobile-design-system-skill `references/01-mobile-foundations-and-viewport.md` | MIT |
| 數字帶千分位與單位；指標數字與版本號在 RTL 保持 LTR | Ludi-Herry/desktop-agent-ui `SKILL.md`（第 10 條）、`references/desktop-pitfalls.md` | MIT |
| 4px 間距網格、同心圓角 `R內 = R外 − 內距` | mobile-design-system-skill `references/01-…`；desktop-agent-ui `SKILL.md`（第 4 條） | MIT |
| 暗色模式字重降一檔 | b-end-design-system-skill `references/01-…`；本倉庫 `tokens.css` 也有 `--wght-shift:-40` | MIT |
| `tabular-nums lining-nums` 用於計數器 | Ludi-Herry/inkra `packages/inkra/src/number-ticker/styles.css` | MIT |
| 驗收中西混排、數字與單位時要用真實內容與真實已載入字體 | Ludi-Herry/ludi-kit `kit/rules/visual-alignment.md` | **無開源授權（保留所有權利）**：只引用觀點，不複製 |

與 Ludi「≤4 檔」的差距：Ludi 的 ≤4 檔是針對一屏的工具介面。本層的階梯是 7 級，但**每一頁實際用到的級數**實測為 4–7 級（見各 PR 的對照表），而且沒有只差 1–2px 的相鄰級。用戶 2026-11-30 決定：長頁面上限 6 種，工具型單屏介面維持 Ludi 的 4 種。

## 5. 與 `tokens.css` 的映射與取捨

`tokens.css` 是逐字節鎖定的原始檔，本層不修改它，只在後面疊加。

| 主題 | tokens.css | loop 實際 | 本層決定 |
|---|---|---|---|
| 正文字體 | `"Noto Sans SC Variable","Noto Sans SC",system-ui` | Inter + 繁簡韓黑體 | 網站用 loop 堆疊（`--le-f-body`）；產品介面仍用 tokens.css |
| 正文字號 | 14px（手機 15px） | 16→17px | 網站 16→17px；產品介面 14px 不變 |
| 行高 | 1.7 | 1.65，中日韓 1.85 | 網站用 loop 值 |
| 淺底 | `--bg-0:#F8F6EF` | `#F1ECE0`（卡片 `#FDFCFA`） | `--le-ground:#F1ECE0`，標為中性色，不算四色之一 |
| 暗底 | `--bg-0:#1F1B16` | `#2A241D`（＝tokens `--bg-1`） | `--le-ground:var(--bg-1)`，卡片 `var(--bg-2)` |
| 標籤墨色 | `#9C948A` 只作佔位 | `#7A7268`（在 `#F1ECE0` 上 4.02:1，小字不到 4.5） | `--le-label-ink:var(--ink-2)`（4.73:1） |
| 主按鈕 | 無定義 | 雲箋用 `#8F78B8`（不在八色內） | **不採用**；主按鈕用墨色底或 `--accent-warm` 底配墨字 |
| 毛玻璃 | `blur(6px)` 鐵律 | 導覽 8→18px、膠囊 0.55→1.2rem | 導覽與位置膠囊用 loop 值；其他表面維持 6px |
| 曲線 | `--ease-ink:(.16,1,.3,1)` | `(.22,1,.36,1)` 為主 | 導覽、膠囊、收合用 `--le-ease`；按壓、浮層仍用 `--ease-ink` |
| 熱區 | 48px | 導覽連結、膠囊項 44px（`pointer:coarse`） | 觸控 ≥44px；能做到 48 時用 48 |

## 6. 組件配方摘要

完整碼在 `assets/loop-editorial/`。HTML 骨架：

```html
<div class="le-readbar" role="progressbar" aria-label="閱讀進度" aria-valuemin="0" aria-valuemax="100"><i></i></div>
<header class="le-nav"><a class="brand" href="#top">…</a><nav class="links" aria-label="主要">…</nav></header>
<main>
  <section id="top" data-le-hero>…</section>
  <section id="faq" data-spy="FAQ" data-spy-from=".label"><p class="label">常見問題</p>…</section>
</main>
<nav class="le-spy" aria-label="頁面位置"><ol></ol></nav>
<script src="loop-editorial.js"></script>
<script>/* 放在外部檔，CSP 不允許 inline */ wenrunLoop.navCapsule(); wenrunLoop.sectionSpy();</script>
```

- **位置膠囊的文字**從區塊內既有的標籤讀（`data-spy-from`），不新增文案。換語言後呼叫 `relabel()`。
- **收合**：`.foldable.is-open` + `button.fold-tog[aria-expanded]` + `.fold-body`。
- **錶盤**：`<div class="le-dial"><svg aria-hidden="true"></svg><bdi class="clock num-hero num-ltr">00:00</bdi></div>`，呼叫 `dial12()`。只用裝置時區；若要 IP 核對，必須先改隱私說明並預設關閉。

## 7. 用與不用

用：

- 一頁一個首屏 `data-le-hero`，導覽才知道何時收縮。
- 位置膠囊 4–9 項。少於 4 項不需要；多於 9 項改用側欄目錄。
- 卡片之間用 `--frame` 的縫，不用粗邊框。

不用：

- 不把 Fraunces 或任何襯線字用在數字、正文、按鈕、中文。
- 不為單一區塊發明新字號或新顏色。
- 不在位置膠囊顯示百分比數字（loop 刻意移除，`style.css:3684`）。
- 不讓導覽在手機上換成三行；連結改成一行可橫滑。
- 不用 inline `style=""` 屬性生成元素（嚴格 CSP 會擋）；用 `element.style.setProperty`。

## 8. 無障礙與多設備

- 對比：正文墨色在 `#F1ECE0` 上 9.83:1；次要 4.73:1；標籤改用 ink-2。暗色正文 11.76:1。
- 鍵盤：導覽、膠囊、收合都是原生 `a` / `button` / `details`；`:focus-visible` 有 2px 環。
- 螢幕閱讀器：膠囊是 `nav[aria-label]`，當前項 `aria-current="true"`；進度線 `role=progressbar` 並更新 `aria-valuenow`；錶盤 SVG `aria-hidden`，時間文字可讀。
- 觸控：`pointer:coarse` 時膠囊項 ≥44px；底部安全區 `env(safe-area-inset-bottom)`。
- 減少動態：導覽直接用內容寬、無過渡；進場直接顯示；錶盤每分鐘更新。
- 減少透明：導覽與膠囊改實色卡片底。
- 驗收寬度：360、390、768、1024、1280、1440、1920；Chromium、WebKit、Firefox；淺色與暗色。

## 9. 仍是缺口

- 沒有在 Windows、macOS、iOS、Android 實機確認中文標題的實際字形。
- `#F1ECE0`、`#F1ECDC`、`#2F2A22`、`#3A3329` 是 loop 用的中性色，不在原始白皮書內；它們沒有被升級成鎖定色。
- 錶盤沒有秒針、沒有刻度數字，這是設計選擇，不是遺漏。

## 10. v2：對齊 ymzz-loop product@030f69b（2026-12-15）

第 2 節記錄的是 v1 來源 `ed40e7e`（2026-11-29）。v2 把網頁層更新到 `product@030f69b`，新增的樣式在 `loop-editorial.css` 的「v2 additions」段，行為在 `loop-editorial.js` 的 v2 段。`tokens.css` 沒有改，也沒有新增色相。

### 10.1 頂部控制

- 語言、配色（雲箋／陶土）、明暗三個控制，樣式 `.le-tools`、`.le-chip`。手機寬度 ≤48rem 時控制列換到下一行靠右（loop `site/style.css:1270`）。
- 偏好存在 localStorage，鍵名與 loop 相同：`ymzz:lang`、`ymzz:palette`、`ymzz:theme`（loop `site/chrome.js:8-9`）。
- 切換明暗時，若瀏覽器支援且未要求減少動態，使用 View Transition（loop `site/app.js:350`、`site/chrome.js:74`）。
- 切換語言時要同時更新 `<html lang>`，簡體與繁體的字體堆疊才會跟著換。見 `references/cjk-typography.md`。

### 10.2 配色

| 狀態 | 底色 ground | 紙面／面板 | 來源 |
|---|---|---|---|
| 淺色 雲箋 | `#F1ECE0` | `#F8F6EF` | loop `site/style.css:1103` |
| 淺色 陶土 | `#E8E3CC` | `#F1ECDC` | loop `site/style.css:1114` |
| 暗色 雲箋（暮靄） | `#2A241D` | `#352E25` | loop `site/style.css:1121` |
| 暗色 陶土（暮林） | `#2F2A22` | `#3A3329` | loop `site/style.css:1130` |

loop 雲箋主按鈕用 `#8F78B8`（`site/style.css:1109`）。本層**不採用**這個紫，維持原本的墨色主按鈕。

### 10.3 番茄鐘

來源：loop `site/index.html:239-270`、`site/app.js:85-290`、`site/style.css:5427-5507`。

- 錶盤上顯示 `25:00`，字級 `--t-4xl`，等寬數字；外圈是進度弧（`site/style.css:5451`）。
- 預設 25 分鐘專注、5 分鐘短休息、15 分鐘長休息，每 4 個專注後長休息；可在設定裡調整。
- 專注模式：按 P、開啟 `#focus`、或點錶盤上的展開鈕；Esc 離開。Space 開始／暫停，R 重設（loop `site/index.html:205`）。
- 狀態只存在瀏覽器 localStorage。本層用 `wenrun:pomo`、`wenrun:pomoCfg`。
- 本層是簡化移植：沒有提示音與通知；一段結束後不會自動開始下一段。
- 以實際結束時間計算，分頁在背景時仍準確。

### 10.4 頁尾

來源：loop `site/index.html:706-716`、`site/style.css:196-199`、`786`、`2814`、`4990`。

- 圓角面板，置中。
- 大字標 `--t-3xl`（loop 最後生效的規則是 `site/style.css:4990`，把 `.huge` 設為 `--t-3xl`）。
- 八個色點，順序見 `references/channels.md` 第 1 節。
- 一行連結，連結高度至少 44px。

### 10.5 觸控尺寸

決定：**觸控目標最小 44px，主要動作最小 48px。** `--le-hit-min: 2.75rem`，`--le-hit-primary: 3rem`。

已知偏差：loop 的番茄鐘展開鈕、設定摘要、數字輸入、勾選列是 `min-block-size: 2.5rem`（40px）（`site/style.css:5429`、`5444`、`5446`、`5447`）。本層把它們提到 44px，主要按鈕（開始）48px。這是本層與 loop 的差異，不是 loop 的規則。

demo 在 390px 寬的量測：語言等控制片 44px，開始 48px，跳過／重設 48px，設定摘要 44px，專注鈕 44px。

### 10.6 390px 導覽換行

在 390px 寬觀察到 loop 的頂部導覽控制會換行。這是觀察到的現象，不是設計規則。新頁面在窄螢幕要檢查導覽是否擁擠。

### 10.7 漢字

簡體與繁體各自的字體堆疊、`lang`、標點與避頭尾，見 `references/cjk-typography.md`。
