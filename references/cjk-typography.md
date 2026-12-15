# 漢字排版規範：簡體與繁體並列

簡體中文（zh-Hans）與繁體中文（zh-Hant）是**同等的一等公民**。兩者用同一套色、同一套字級、同一套間距；差別只在字形、字體堆疊、語言標記與標點習慣。不要把任何一種當成另一種的附註或備援。

適用：網頁、PPTX、DOCX、XLSX、Photoshop／Illustrator、影片字幕與封面。
不改變：`assets/tokens/tokens.css`（逐字保留，雜湊由 `scripts/validate_wenrun.py` 檢查）。

## 1. 語言標記（lang）

| 內容 | 建議 `lang` | 也會遇到 | 說明 |
|---|---|---|---|
| 簡體中文 | `zh-Hans` | `zh-CN`、`zh-SG` | ymzz-loop product@030f69b 的簡體選項值是 `zh-CN`（`site/index.html:228`，字典 `site/i18n/zh-CN.json` 的 `_lang` 也是 `zh-CN`）。CSS 同時匹配 `zh-Hans`、`zh-CN`、`zh-SG`。 |
| 繁體中文 | `zh-Hant` | `zh-TW`、`zh-HK`、`zh-MO` | loop 的繁體選項值是 `zh-Hant`（`site/index.html:228`）。CSS 同時匹配 `zh-Hant`、`zh-TW`、`zh-HK`、`zh-MO`。 |
| 英文 | `en` | | 拉丁字母用 Inter。 |

規則：

- 整頁的 `<html lang>` 寫頁面主要語言。頁內另一種文字的區塊，在該區塊元素上寫自己的 `lang`，例如繁體頁裡的一段簡體引文寫 `<blockquote lang="zh-Hans">`。
- 切換語言時要同時改 `<html lang>`，不只換文字。loop 在套用字典時設定 `h.lang = dict._lang || lang`（`site/app.js:320`、`site/chrome.js:49`）。demo 的做法見 `assets/loop-editorial/demo.js`。
- Office 檔案的語言標記見第 6 節：繁體樣本 `zh-TW`，簡體樣本 `zh-CN`。

## 2. 字體堆疊

拉丁字母與數字放在最前面用 Inter（loop 自託管的拉丁字，`site/style.css:2-4`），漢字再落到各自的漢字字體。兩套堆疊結構相同，只換地區字形。

```css
/* 簡體 */
:lang(zh-Hans), :lang(zh-CN), :lang(zh-SG) {
  font-family: "Inter", "Noto Sans SC", "Source Han Sans SC", "PingFang SC", "Microsoft YaHei",
               "Noto Sans TC", "Noto Sans KR", system-ui, sans-serif;
}
/* 繁體 */
:lang(zh-Hant), :lang(zh-TW), :lang(zh-HK), :lang(zh-MO) {
  font-family: "Inter", "Noto Sans TC", "Source Han Sans TC", "PingFang TC", "Microsoft JhengHei",
               "Noto Sans SC", "Noto Sans HK", system-ui, sans-serif;
}
```

實作位置：`assets/loop-editorial/loop-editorial.css` 第 10 節。那裡把堆疊寫進 `--le-f-body`，並在語言元素本身重新宣告 `font-family` 與 `--le-f-display`。原因是實測發現的兩個問題：

1. 祖先已經算好的 `font-family` 會直接繼承，後代區塊改 `--le-f-body` 不會改變已繼承的字體。
2. `--le-f-display: var(--le-f-body)` 在宣告處就解析，所以語言區塊要重新宣告 `--le-f-display`，標題才會跟著換字形。

在 `samples/cjk/wenrun-cjk-web.html`（`<html lang="zh-Hant">`，內含 `lang="zh-Hans"` 區塊）用 Chrome DevTools Protocol 讀計算值：修正後簡體區塊的段落與標題都是 SC 堆疊，繁體區塊都是 TC 堆疊；實際使用的字型分別是 Noto Sans CJK SC 與 Noto Sans CJK TC。程式碼仍用 `--le-f-code`（JetBrains Mono）。

系統字只是備援，不是指定字體：Windows 簡體 Microsoft YaHei、繁體 Microsoft JhengHei；macOS／iOS 簡體 PingFang SC、繁體 PingFang TC。這些系統字不是 OFL，不要隨檔散布。

襯線需求（長文、印刷感）時，同樣按地區分：簡體 Noto Serif SC／Source Han Serif SC，繁體 Noto Serif TC／Source Han Serif TC。loop editorial 網頁層本身是無襯線（見 `references/loop-editorial.md` 第 3 節），襯線只在交付物明確要求時使用。手寫感可用 LXGW WenKai（霞鹜文楷），同樣是 OFL。

## 3. 字體授權（已核對）

2026-12-15 讀取上游授權檔與本機字型的 name 表：

| 字體 | 授權 | 保留字型名稱 | 來源 |
|---|---|---|---|
| Noto Sans CJK SC／TC（即 Noto Sans SC／TC 的地區版本） | SIL OFL 1.1 | 本機版本 name 表未列 RFN；上游 Adobe 版本的 RFN 是 `Source` | https://raw.githubusercontent.com/notofonts/noto-cjk/main/Sans/LICENSE ；本機 `/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc`：© 2014-2021 Adobe |
| Noto Serif CJK SC／TC | SIL OFL 1.1 | 同上 | https://raw.githubusercontent.com/notofonts/noto-cjk/main/Serif/LICENSE ；本機 `NotoSerifCJK-Regular.ttc`：© 2017-2024 Adobe |
| Source Han Sans | SIL OFL 1.1 | `Source` | https://raw.githubusercontent.com/adobe-fonts/source-han-sans/release/LICENSE.txt |
| Source Han Serif | SIL OFL 1.1 | `Source` | https://raw.githubusercontent.com/adobe-fonts/source-han-serif/release/LICENSE.txt |
| LXGW WenKai 霞鹜文楷 | SIL OFL 1.1 | `霞鹜`、`霞鶩`、`落霞孤鹜`、`落霞孤鶩`、`LXGW`，另有附加許可（子集化或轉 WOFF/WOFF2 供網頁使用時可保留名稱） | https://raw.githubusercontent.com/lxgw/LxgwWenKai/main/OFL.txt |
| Inter | SIL OFL 1.1 | 無 | https://raw.githubusercontent.com/rsms/inter/master/LICENSE.txt |

OFL 允許商業使用、嵌入與再散布，但不得單獨出售字型檔；修改版不得使用保留字型名稱。本技能包**不附字型檔**。若交付物要嵌入字型，必須連同該字型的 OFL 文字一起交付。

## 4. 字級、行高、字距

沿用 loop 的中日韓覆寫（`site/style.css:306`），簡繁相同：

| 項目 | 拉丁預設 | 漢字（簡繁相同） |
|---|---|---|
| `--lh-tight` | 1.08 | 1.25 |
| `--lh-snug` | 1.35 | 1.5 |
| `--lh-body` | 1.65 | 1.85 |
| `--tr-display` | -.02em | 0 |
| `--tr-label` | .08em | .02em |

- 字級只用 loop editorial 的字級階梯（`--t-xs` … `--t-4xl`）。長頁最多 6 級，單屏工具最多 4 級。
- 漢字正文不要加字距。標題字距為 0。
- 產品介面仍用 `tokens.css` 的 14px 正文；行高若是漢字內文，採用 1.7 以上，loop 層用 1.85。
- Office 換算：1px = 0.75pt，正文 14px = 10.5pt（`references/office-derivations.md`）。行高 1.85 寫成倍數行距 1.85。

## 5. 標點、避頭尾、混排

### 5.1 全形標點

漢字句子用全形標點：，。、；：？！（）。不要在漢字句子裡用半形 `,` `.` `;`。

引號習慣不同，兩種都正確，依內容語言選：

| 文字 | 第一層引號 | 第二層引號 | 樣本 |
|---|---|---|---|
| 簡體（中國大陸通行） | “ ” | ‘ ’ | “求史实，明逻辑，见真相。” |
| 繁體（臺灣通行） | 「 」 | 『 』 | 「求史實，明邏輯，見真相。」 |

### 5.2 標點位置：簡體靠左下，繁體置中

這是字形差異，由字體的地區版本決定，不是 CSS 可以改的。2026-12-15 量測本機 Noto Sans CJK 2.004 的字形外框（單位 1/1000 em，字寬 1000）：

| 字元 | SC 墨跡中心 x | SC 墨跡中心 y（相對字身） | TC 墨跡中心 x | TC 墨跡中心 y |
|---|---|---|---|---|
| ， U+FF0C | 0.23 | 0.24 | 0.49 | 0.45 |
| 。 U+3002 | 0.19 | 0.26 | 0.50 | 0.46 |
| 、 U+3001 | 0.20 | 0.26 | 0.50 | 0.46 |
| ： U+FF1A | 0.25 | 0.42 | 0.50 | 0.46 |

結論：SC 版本的逗號、句號、頓號落在字框左下；TC 版本置中。所以簡體內容要用 SC 字體，繁體內容要用 TC 字體；用錯地區版本，標點位置就會不符合讀者習慣。「」、括號在兩個版本中位置相近。圖：報告資料夾 `cjk/punct-glyphs.png`。其他字體（PingFang、微軟雅黑、正黑體）未量測。

### 5.3 避頭尾

- 網頁：漢字語言區塊設 `line-break: strict`（已在 loop-editorial.css 第 10 節）。
- Word：設定 `w:kinsoku` 與 `w:overflowPunct`（樣本已明確寫入）。
- 不要讓 ，。、；：？！）」』” 出現在行首，也不要讓 （「『“ 出現在行尾。
- 檢查方法：把段落放進窄欄，看換行處。樣本 `wenrun-cjk-web.html` 有 15em 窄欄測試段。

### 5.4 漢字與拉丁字母、數字混排

- 拉丁字母與數字用 Inter；數字加 `tabular-nums lining-nums`。
- 漢字與拉丁字母、數字之間是否加空格：本規範不強制。同一份交付物內保持一致即可。樣本在數字與漢字之間留了一個空格。
- 不要用斜體表示漢字強調；用字重。

### 5.5 直排

只有交付物明確要求（例如直式封面、書名）才用 `writing-mode: vertical-rl`。直排時標點會換成直排形式（字體的 `vert`／`vrt2` 功能）。樣本頁有直排示例，但沒有逐字檢查直排標點位置。

## 6. Office：PPTX、DOCX、XLSX 的東亞字型設定

產生器：`scripts/build_cjk_office_samples.py`。輸出：`samples/cjk/`。

| 格式 | 設定位置 | 簡體 zh-Hans | 繁體 zh-Hant |
|---|---|---|---|
| PPTX | 每個 run 的 `a:latin` / `a:ea`，`a:rPr lang` | `a:ea` = Noto Sans SC，`lang="zh-CN"` | `a:ea` = Noto Sans TC，`lang="zh-TW"` |
| PPTX 主題 | `a:majorFont`／`a:minorFont` 的 `a:ea`，以及 `a:font script="Hans"` 或 `script="Hant"` | Noto Sans SC，Hans | Noto Sans TC，Hant |
| DOCX | `w:rFonts` 的 `w:eastAsia`，`w:lang w:eastAsia`，文件屬性 language | eastAsia = Noto Sans SC，zh-CN | eastAsia = Noto Sans TC，zh-TW |
| DOCX | `w:ascii`／`w:hAnsi` | Inter | Inter |
| XLSX | 儲存格字型 `<name>` | Noto Sans SC | Noto Sans TC |

兩者的 `a:latin` 都是 Inter。

已知限制：

- Excel 一個儲存格樣式只有一個字型名稱，沒有分開的東亞字型欄位。XLSX 因此整格使用該文字的漢字字型，拉丁字母與數字會用該漢字字型自帶的拉丁字形，不是 Inter。
- XLSX 的主題仍含 Calibri（openpyxl 預設主題），但儲存格字型已指定漢字字型。
- 舊樣本 `samples/yunjian-brief.*` 內容是繁體，但東亞字型全部是 Noto Sans SC（DOCX 有 21 處 `w:eastAsia="Noto Sans SC"`）。這不符合本規範的繁體設定。舊樣本沒有改，以免動到既有驗收；新的繁體交付物請照 `samples/cjk/*zh-Hant*`。
- 沒有嵌入字型。對方電腦沒有 Noto 時會換成系統字。

驗證（2026-12-15，LibreOffice 轉 PDF，`pdffonts`）：六個樣本的漢字都嵌入 Noto Sans CJK SC 或 Noto Sans CJK TC，DOCX 與 PPTX 的拉丁字母嵌入 Inter。渲染圖在報告資料夾 `office/`。這是 Linux 上 LibreOffice 的結果，不是 Microsoft Office 實機結果。

## 7. Photoshop、Illustrator、影片

- 文字圖層的字元樣式：簡體選 Noto Sans SC（或 Source Han Sans SC），繁體選 Noto Sans TC（或 Source Han Sans TC）。不要用 SC 字體排繁體內容，反之亦然。
- 行距：漢字內文用字級 × 1.85。字距 0。
- Photoshop 的「东亚语言」排版引擎提供避頭尾規則；交付前檢查行首行尾。此項未在本機實測，因為本機沒有 Photoshop。
- 影片字幕與封面：同一套字體與地區規則。字幕行高至少 1.5。封面字級從字級階梯取。
- 匯出前確認字形：簡體「骨、直、门」與繁體「骨、直、門」的字形不同，用錯字體時部分字會顯示成另一地區的寫法。

## 8. 樣本

| 檔案 | 文字 |
|---|---|
| `samples/cjk/wenrun-cjk-web.html` | 左繁右簡，同一頁並列 |
| `samples/cjk/wenrun-cjk-zh-Hans.{pptx,docx,xlsx}` | 簡體 |
| `samples/cjk/wenrun-cjk-zh-Hant.{pptx,docx,xlsx}` | 繁體 |

重新產生 Office 樣本：`python3 scripts/build_cjk_office_samples.py`。

## 9. 仍未驗證

- Windows、macOS、iOS、Android 實機上的字形與備援字。
- Microsoft Office（Windows／Mac）開啟樣本時的字型替換與避頭尾。
- PingFang、Microsoft YaHei、Microsoft JhengHei 的標點位置（本機沒有這些字型）。

## 10. 分場景尺寸

各場合的字級、行高、字距、段距建議，以及素材授權表，見 `references/typography-recommendations.md`。本檔的字形、字體堆疊、標點與 Office 東亞字型規則優先。
