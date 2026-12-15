# 分場景排版推薦（簡中／繁中／拉丁）

用途：決定一個交付物在某個場合該用多大的字、多寬的行距、多少字距與段距。
政策：**中文與拉丁文字都用無襯線（sans-serif）**。襯線只在第 8 節列出的例外使用。

來源：Researchy 的研究稿 `字體排版推薦_research.md`（2026-12-15 15:45 首爾時間，即時網頁查核）。本檔保留每個數值的來源編號與等級。來源編號 E1–E37 對應第 9 節。

等級：
- **A**：一手官方來源，研究時已讀回。
- **B**：可信的二手來源，或由 A 級來源推導。研究稿標「衍生建議」的屬於這一級。
- **C**：未驗證。

標記：
- **建議值**：推導出來的推薦，不是任何規範的原文。
- **未驗證**：沒有可靠來源，或來源互相矛盾。
- **既有規定**：本技能已有的 token 或規範。它們優先於本檔的建議值。

## 1. 優先順序：先看既有規定

本檔是**推薦層**，不改 `assets/tokens/tokens.css`，也不取代 `references/cjk-typography.md`、`references/loop-editorial.md`、`references/office-derivations.md`。衝突時依下列順序：

1. `assets/tokens/tokens.css`（逐字保留）。
2. 各層既有規範：產品介面用 `tokens.css`；公開網站用 loop editorial 的 7 級階梯；Office 用 `office-derivations.md` 的換算；漢字字形、標點、lang 用 `cjk-typography.md`。
3. 本檔的建議值，只在上面沒有規定時使用，並在交付說明寫明「建議值」。

### 1.1 與既有規定的差異（記錄，不覆寫）

| 項目 | 既有規定 | 研究建議 | 處理 |
|---|---|---|---|
| 產品介面正文 | `--fs-body: 14px`，`--leading-body: 1.7`（tokens.css:72、74） | 介面型 14px／22px（1.57），Ant Design、TDesign（E12、E14，A） | 保留 14px／1.7。字級相同，行高不同；1.7 在 clreq 的 1.5–2.0 內（E16，A）。 |
| 手機長文 | `--fs-body-mobile: 15px`（tokens.css:76） | 閱讀型 16px／28px（1.75）（衍生，B） | 保留 15px。 |
| 次要文字 | `--fs-secondary: 13px` | 大廠階梯多為 12、14、16 | 保留 13px。不因外部階梯刪除。 |
| 標題 | `--fs-h3: 20px`、`--fs-h2: 28px` | H4 20/28、H2 28–30（衍生，B） | 數值相容，保留 token 名稱。 |
| 公開網站正文 | loop `--t-base` 16→17px；漢字正文行高 1.85（loop style.css:306） | 閱讀型 16px／1.75 | 字級相容。行高保留 1.85，它在 clreq 1.5–2.0 內。 |
| 公開網站標題字距 | 漢字標題字距 0（loop style.css:306） | 中文字距 0（E18，A） | 一致。 |
| 字體 token | `--font-sans: "Noto Sans SC Variable", "Noto Sans SC", system-ui, sans-serif`（tokens.css:69） | 簡中 SC、繁中 TC 分開 | token 不改。按語言選堆疊的規則在 `cjk-typography.md` 第 2 節與 loop-editorial.css 第 10 節。 |
| PPT 內文 | 由 14px 換算為 10.5pt，行距 1.7（office-derivations.md） | 內文 20–28pt，行高 1.3–1.5（衍生，B） | 保留 10.5pt。研究的 20–28pt 接近舊版 Office 範本的投影片內文預設（E29，B），適合投影距離較遠的簡報；本技能樣本是閱讀用文件式簡報。兩者差異記錄在此，由使用者決定是否另訂投影用尺寸。 |
| PPT 標題 | h2 級 21pt | 頁標題 28–36pt、封面 44–60pt（衍生，B） | 保留 21pt。 |
| Word 內文 | 10.5pt，倍數 1.7（office-derivations.md） | 簡中／繁中 11–12pt，1.5 倍（衍生，B）；Word 預設行距 1.15（E24，A） | 保留 10.5pt／1.7。 |
| Excel 儲存格 | 10.5pt | 11pt（Excel 預設，E28，B） | 保留 10.5pt。舊樣本與 cjk 樣本的預設樣式含 11pt，屬程式庫預設，不是指定值。 |
| 註腳 | caption 9pt（12px 換算） | PPT 註腳 12–14pt，不建議小於 12pt（衍生，B） | 保留 9pt 用於閱讀文件。投影用簡報若採用研究尺寸，註腳另議。 |

## 2. 共通原則

1. 無襯線。中文：簡中 Noto Sans SC／Source Han Sans SC；繁中 Noto Sans TC／Source Han Sans TC。拉丁：Inter。備援見 `cjk-typography.md`。
2. 簡中與繁中用**相同的字級、行高、字距、段距**（B，推論：大廠沒有為繁簡分別發布數值；clreq 指出差異主要在地區）。差別只在字形、字體地區版本、引號與標點位置，見 `cjk-typography.md`。
3. 中文字距預設 0。漢字原則上密排（E18，A）。
4. 拉丁字距可沿用設計系統的小幅 tracking，例如 M3 body-large +0.5px、body-medium +0.25px，Carbon 14px +0.16px、12px +0.32px（E6、E9，A）。漢字段落中的拉丁字距不另定值（建議值）。
5. 中文內文行高 1.5–2.0（E16，A）。本技能既有的 1.7 與 1.85 都在此範圍內。
6. 漢字與拉丁字母或數字之間可留最多 1/4 em，行首行尾不留（E19，A）。同一份交付物內保持一致。
7. 數字用等寬數字 `tabular-nums`（tokens 的數字鐵律；Ant Design、TDesign 對表格數字的建議，A）。
8. 段距：Arco 寫段距至少為字號的 1.5 倍（E15，A）。它把這條歸給 WCAG AAA，但研究稿認為 WCAG 1.4.12 是使用者可調整間距的要求（B，未回頭核對原文）。因此 1.5 倍只作建議值。

## 3. Web

單位 px。行高寫 px 與倍數。

| 角色 | 字級 | 行高 | 字距 簡中 | 字距 繁中 | 字距 拉丁 | 段距 | 等級 |
|---|---|---|---|---|---|---|---|
| 內文（閱讀型） | 16 | 28（1.75） | 0 | 0 | 0～+0.5 | 16–24 | 建議值（B）；字級來源 E6、E9（A） |
| 內文（介面型） | 14 | 22（1.57） | 0 | 0 | +0.16～+0.25 | 8–21 | 建議值（B）；14/22 來源 E12、E14（A） |
| H1 | 36–38 | 44–46 | 0 | 0 | 0 | 上 0／下約 16 | 建議值（B）；來源 E13、E14、E6（A） |
| H2 | 28–30 | 36–38 | 0 | 0 | 0 | 上 32／下約 12 | 建議值（B）；來源 E13、E14、E6、E9（A） |
| H3 | 24 | 32 | 0 | 0 | 0 | 上 24／下約 8 | 建議值（B）；來源 E13、E14、E6（A） |
| H4 | 20 | 28 | 0 | 0 | 0 | 上 20／下約 8 | 建議值（B）；來源 E13、E14、E9（A） |
| 圖說 | 12 | 20 | 0 | 0 | +0.32～+0.4 | — | 建議值（B）；12px 最小來源 E14、E15（A） |

本技能的套用：
- 產品介面：正文 14px／1.7（既有規定）。
- 公開網站：只用 loop 7 級階梯。上表的 H1 36–38 對應 `--t-3xl`（36→64），H2 28–30 對應 `--t-2xl`（28→40）。不要在階梯之間新增字級。
- 字重：多數情況 400 與 500，英文加粗可用 600（E12，A）。TDesign 只用 400 與 600（E14，A）。中文標題建議 600（建議值，B）。
- 行長：書籍正文多為 17–40 字，橫排不宜超過 48 字（E17，A）。

## 4. PPT（16:9，單位 pt）

Microsoft 沒有發布建議字級。下表是建議值（B）。

| 角色 | 字級 | 行高 | 字距 簡中／繁中 | 字距 拉丁 | 段距 | 等級 |
|---|---|---|---|---|---|---|
| 封面標題 | 44–60 | 1.1–1.2 | 0 | 0 | — | 建議值（B）；舊範本標題 44pt（E29，B） |
| 頁標題 | 28–36 | 1.2 | 0 | 0 | 下 12–16pt | 建議值（B） |
| 內文 | 20–28 | 1.3–1.5 | 0 | 0 | 項目間約 0.2–0.5 倍字級 | 建議值（B）；舊範本內文 32/28/24pt（E29，B） |
| 註腳／來源 | 12–14 | 1.3 | 0 | 0 | — | 建議值（B） |

本技能的套用：閱讀用簡報沿用 `office-derivations.md`：標題 21pt、內文 10.5pt、行距倍數在漢字樣本為 1.85。研究尺寸只在「投影用簡報」且使用者同意時考慮，並記錄差異。現行 Aptos 版 PowerPoint 預設字級未驗證（C）。

字體：簡中 Noto Sans SC，繁中 Noto Sans TC，拉丁 Inter（`cjk-typography.md` 第 6 節）。

## 5. Excel

| 角色 | 字級 | 行高 | 字距 簡中／繁中 | 字距 拉丁 | 等級 |
|---|---|---|---|---|---|
| 表頭 | 11–12，600 字重 | 列高約字級 1.5–1.8 倍 | 0 | 0 | 建議值（B） |
| 儲存格 | 11（Excel 預設） | 預設列高 | 0 | 0 | 預設 11：二手（E28，B），未找到 Microsoft 官方頁 |
| 註記 | 9–10 | 約 1.3 倍 | 0 | 0 | 建議值（B） |

本技能的套用：儲存格 10.5pt（既有規定）。數字欄靠右並用等寬數字。Excel 一格只有一個字型，漢字檔用該文字的 Noto Sans SC 或 TC（`cjk-typography.md` 第 6 節）。

## 6. Word

| 角色 | 字級 | 行距 | 字距 簡中／繁中 | 字距 拉丁 | 段距 | 等級 |
|---|---|---|---|---|---|---|
| 內文（拉丁） | 11 或 12 | 1.15 | — | 0 | 段後 8pt | 1.15：E24（A）；11pt 與段後 8pt：E26、E30（B）；12pt：E27（B）。現行預設字級未驗證（C） |
| 內文（簡中／繁中） | 11–12 | 1.5 | 0 | — | 段後 0.5–1 行 | 建議值（B） |
| 標題 1 | 20 | 1.2 | 0 | 0 | 標題前留白 | E27（B） |
| 標題 2 | 16 | 1.2–1.3 | 0 | 0 | 同上 | E27（B） |
| 標題 3 | 14 | 1.3 | 0 | 0 | 同上 | E27（B） |
| 標題 4 | 12 | 1.3 | 0 | 0 | 同上 | E27（B），來源自己註明可能有誤，未驗證（C） |

本技能的套用：內文 10.5pt，漢字樣本行距 1.85（既有規定）。Word 預設的中文東亞字型在舊範本是宋體與新細明體（B，現行未驗證）。品牌要無襯線，須改為 Noto Sans SC 或 Noto Sans TC。

## 7. 社群封面

平台沒有發布封面字級。下表字級全部是建議值（B）。推導方法：主標題約為畫布寬度的 7%–10%，副標約 3.5%–5%，小字不小於寬度的 2.5%。

| 平台／尺寸 | 角色 | 字級 px | 行高 | 字距 簡中／繁中 | 字距 拉丁 | 尺寸等級 |
|---|---|---|---|---|---|---|
| 小紅書 3:4，1080×1440 | 主標題 | 96–120 | 1.15–1.25 | 0 | 0 | 尺寸二手（E32，B） |
| | 副標 | 44–56 | 1.3 | 0 | 0 | |
| | 小字／帳號 | 28–32 | 1.3 | 0 | 0 | |
| 抖音 9:16，1080×1920，重點在中央 1080×1080 | 主標題 | 96–128 | 1.15–1.25 | 0 | 0 | 尺寸二手（E33，B） |
| | 副標 | 48–60 | 1.3 | 0 | 0 | |
| 微信公眾號 2.35:1（常用 900×383） | 主標題 | 48–64（以 900 寬計） | 1.2 | 0 | 0 | 比例 2.35:1 與 1:1：E34（A）；900×383：E35（B） |
| 微信公眾號 1:1 | 短標題或不放字 | — | — | 0 | 0 | 二手（B） |
| X 頁首 1500×500 | 主標語 | 64–96 | 1.2 | 0 | 0 | 官方頁存檔（E36，A−） |
| LinkedIn 封面 1584×396 | 主標語 | 56–80 | 1.2 | 0 | 0 | E37（A） |
| X／LinkedIn 貼文圖 | 主標題 | 約寬度 6%–8% | 1.2 | 0 | 0 | 尺寸未查證（C） |

注意：`references/channels.md` 記錄的小紅書尺寸是 1242×1660 或 900×1200（另一個二手來源），研究稿是 1080×1440。兩者都是 3:4，但像素不同，都不是官方來源。交付前向平台確認。字級按實際畫布寬度的比例換算。

定稿前做 2–3 張樣稿，在手機縮圖下檢查可讀性。

## 8. 襯線例外

預設無襯線。以下情況可以考慮襯線，都屬例外，使用時在交付說明標明「襯線：例外用途」：

1. 長篇閱讀、書籍式排版。clreq 說宋體是中文印刷最常用的字體（E21，A）。
2. 正式文件、公文。clreq 說楷體常用於公文與教科書（E21，A）。
3. 引文、對話、參考資料，需要與正文區分時（E21，A）。
4. 拉丁襯線：只有在交付物明確要求襯線風格時。Apple 的 New York 是其自家襯線家族（Apple HIG，A），不是本技能的指定字體。

例外時的字體：中文 Noto Serif SC／TC 或 Source Han Serif SC／TC（OFL）。拉丁襯線字體本技能沒有指定，需要時先查授權。
LXGW WenKai 是楷體，授權是 OFL，但不屬無襯線，只在第 2、3 種例外考慮。

## 9. 來源表

| # | 內容 | URL | 等級 |
|---|---|---|---|
| E1–E5 | Apple HIG 字級、行距、tracking | https://developer.apple.com/design/human-interface-guidelines/typography | A（tracking 對應平台 C） |
| E6–E8 | Material 3 字級 token | https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-sys-typescale.scss | A |
| E9 | Carbon 字級 | https://carbondesignsystem.com/elements/typography/type-sets/ | A |
| E10–E11 | Fluent 2 字級與對比 | https://fluent2.microsoft.design/typography | A |
| E12–E13 | Ant Design 字級 | https://ant.design/docs/spec/font | A |
| E14 | TDesign 字級 | https://tdesign.tencent.com/design/fonts | A |
| E15 | Arco Design 規範 | https://arco.design/docs/spec/style-guideline | A |
| E16–E23 | W3C clreq | https://www.w3.org/TR/clreq/ | A |
| E24 | Word 預設行距 1.15 | https://support.microsoft.com/en-us/word/change-the-default-line-spacing-in-word | A |
| E25 | Aptos 為 Office 預設字型 | https://support.microsoft.com/en-us/office/foundations-experiences/new-office-theme | A |
| E26 | Word 段後 8pt | https://learn.microsoft.com/en-us/answers/questions/5182086/add-remove-space-after-paragraph-turn-it-off | B |
| E27 | Word 預設樣式字級 | https://office-watch.com/2023/new-default-styles-word-powerpoint-outlook/ | B |
| E28 | Excel 預設 Aptos Narrow 11 | https://office-watch.com/2023/excel-365-new-default-styles/ | B |
| E29 | PowerPoint 舊範本字級 | python-pptx 1.0.2 內附範本（本機檢查） | B |
| E30 | Word 舊範本預設 | python-docx 1.2.0 內附範本（本機檢查） | B |
| E31 | 中文文案排版指北 | https://github.com/sparanoid/chinese-copywriting-guidelines | B |
| E32 | 小紅書 1080×1440 | https://linkbloom.ai/zh/resources/xiaohongshu-image-size-guide | B |
| E33 | 抖音 1080×1920 | https://www.databrush.com/article/1294.html | B |
| E34 | 微信封面比例 | https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_add.html | A |
| E35 | 微信 900×383 | https://jiandan.link/wechat-cover-size.html | B |
| E36 | X 頁首 1500×500 | https://help.x.com/en/managing-your-account/common-issues-when-uploading-profile-photo | A− |
| E37 | LinkedIn 封面 1584×396 | https://www.linkedin.com/help/linkedin/answer/a568217 | A |

## 10. 可用素材與授權

可以放心使用：**OFL-1.1、Apache-2.0、MIT、ISC**。ISC 與 MIT 條件相近，同樣要求保留版權與授權聲明。
其他授權不是自動禁止，但要逐項讀授權條款，並在交付說明寫明。

| 名稱 | 類型 | 授權 | 來源 | 判斷 |
|---|---|---|---|---|
| Noto Sans CJK SC／TC | 中文無襯線 | OFL-1.1 | https://github.com/notofonts/noto-cjk | 可用 |
| Source Han Sans SC／TC | 中文無襯線 | OFL-1.1，保留名稱 Source | https://github.com/adobe-fonts/source-han-sans | 可用 |
| Noto Serif CJK／Source Han Serif | 中文襯線 | OFL-1.1 | https://github.com/notofonts/noto-cjk ；https://github.com/adobe-fonts/source-han-serif | 可用，僅襯線例外 |
| Inter | 拉丁無襯線 | OFL-1.1 | https://github.com/rsms/inter | 可用 |
| IBM Plex Sans | 拉丁無襯線 | OFL-1.1，保留名稱 Plex | https://github.com/IBM/plex | 可用 |
| Source Sans 3 | 拉丁無襯線 | OFL-1.1，保留名稱 Source | https://github.com/adobe-fonts/source-sans | 可用 |
| Noto Sans（拉丁） | 拉丁無襯線 | OFL-1.1 | https://github.com/notofonts/noto-fonts | 可用 |
| Roboto | 拉丁無襯線 | Apache-2.0 | https://github.com/googlefonts/roboto-2 | 可用 |
| LXGW WenKai 霞鶩文楷 | 中文楷體 | OFL-1.1 | https://github.com/lxgw/LxgwWenKai | 授權可用，但不是無襯線 |
| 得意黑 Smiley Sans | 展示用無襯線 | OFL-1.1 | https://github.com/atelier-anchor/smiley-sans | 授權可用，只作展示 |
| JetBrains Mono | 等寬 | OFL-1.1（見 THIRD-PARTY.md） | — | 可用，只給程式碼 |
| Tabler Icons | 圖示 | MIT | https://github.com/tabler/tabler-icons | 可用 |
| Heroicons | 圖示 | MIT | https://github.com/tailwindlabs/heroicons | 可用 |
| Phosphor | 圖示 | MIT | https://github.com/Phosphor-icons/core | 可用 |
| Lucide | 圖示 | ISC | https://github.com/lucide-icons/lucide | 可用 |
| Material Symbols | 圖示 | Apache-2.0 | https://github.com/google/material-design-icons | 可用 |
| IconPark | 圖示 | Apache-2.0 | https://github.com/bytedance/iconpark | 可用 |
| HarmonyOS Sans | 中文無襯線 | 自訂授權，非 OFL | https://github.com/openharmony/global_system_resources/blob/master/LICENSE_Fonts | ⚠️ 需先讀條款：不可修改、不可單獨散布字型、須顯著註明、授權可撤銷 |
| MiSans | 中文無襯線 | 自訂授權，非 OFL | https://hyperos.mi.com/font-download/MiSans%E5%AD%97%E4%BD%93%E7%9F%A5%E8%AF%86%E4%BA%A7%E6%9D%83%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.pdf | ⚠️ 需先讀條款：不可改編、不可單獨散布、須註明、授權可撤銷 |
| 霞鶩新晰黑 LXGW Neo XiHei | 中文無襯線 | IPA Font License 1.0 | https://github.com/lxgw/LxgwNeoXiHei | ⚠️ 非 OFL；嵌入用途須自行評估 |
| Remix Icon | 圖示 | Remix Icon License v1.0（2026 年 1 月起自訂） | https://github.com/Remix-Design/RemixIcon | ⚠️ 不再是 MIT；禁止單獨販售、禁止做競品圖示庫、禁止作 logo |
| unDraw | 插畫 | 自訂授權 | https://undraw.co/license | ⚠️ 可商用免署名，但禁止打包再散布、禁止做競品服務、禁止 AI/ML 訓練 |
| Open Peeps | 插畫 | CC0 | https://www.openpeeps.com/ | ⚠️ CC0 不在上述四種授權內；屬公共領域貢獻，限制最少，仍記錄來源 |
| Open Doodles | 插畫 | CC0 | https://opendoodles.com/about | ⚠️ 同上 |

系統字 Microsoft YaHei、Microsoft JhengHei、PingFang SC／TC 是作業系統附帶字型，只作備援，不隨交付物散布。

### 10.1 署名與致謝

- OFL：散布字型檔時附上 OFL 文字與版權聲明；修改版不得使用保留字型名稱。只在文件中使用字型排版，不需要署名，但可以在致謝中列出。
- MIT、ISC：複製或散布軟體或圖示檔時，保留版權聲明與授權全文。
- Apache-2.0：散布時附授權全文，保留 NOTICE 檔內容（如有），並標示修改。
- 自訂授權：逐條遵守，通常要求在產品中註明使用。
- CC0：不要求署名，建議仍記錄來源網址。
- 本技能包不附字型、圖示或插畫檔。新增任何第三方素材時，更新根目錄的 `THIRD-PARTY.md`。

## 11. 仍未驗證

- Word 現行預設內文字級（11 或 12pt）與段後距離。
- Excel 預設字型與字級（只有二手來源）。
- PowerPoint 現行預設字級。
- 社群封面字級全部是建議值；小紅書、抖音、微信 900×383 的尺寸只有二手來源；X／LinkedIn 貼文圖尺寸未查證。
- Arco 引用的 WCAG AAA 段距說法未回頭核對 WCAG 原文。
- 本檔建議值沒有做成樣本並實際渲染檢查。
