# 多渠道美學規範（channels）

把同一套溫潤色與字級帶到網頁以外的工具：Photoshop／Illustrator、Figma、Blender、Sculta 3D、影片與動態、社群封面，以及 Office。

原則：

- 每一個色值都來自 `assets/tokens/tokens.css` 或 ymzz-loop product@030f69b 的 `site/style.css`。不新增色相。
- 換算由 `scripts/build_channel_assets.py` 計算。`python3 scripts/build_channel_assets.py --check` 確認已提交的檔案與重新產生的結果一致。
- 漢字排版（簡體與繁體同等）見 `references/cjk-typography.md`。
- 網頁層見 `references/loop-editorial.md`。Office 的尺寸與實色推導見 `references/office-derivations.md`。

## 1. 檔案

| 檔案 | 用途 |
|---|---|
| `assets/channels/palette.json` | 31 色，含 RGB、sRGB 0–1、線性 RGB、公式 CMYK、HSL 與來源行號 |
| `assets/channels/palette-table.md` | 同一張表，供閱讀 |
| `assets/channels/wenrun-palette.ase` | Adobe Swatch Exchange，Photoshop／Illustrator 可載入 |
| `assets/channels/wenrun-palette-v1.aco`、`wenrun-palette-v2.aco` | Photoshop 色票；v2 帶名稱 |
| `assets/channels/figma-variables.json` | W3C design tokens 格式，依色系分組 |
| `assets/channels/blender_wenrun_palette.py` | 在 Blender 建立每個顏色一個 Principled 材質 |
| `assets/channels/sculta_wenrun_palette.sculta` | Sculta 色票板 |

頁尾八個色點的順序（loop `site/index.html:708`）：`#B9DDF1 #F4DDE7 #F8F6EF #CDBFE0 #B7C8A8 #E8E3CC #CBBF9E #A38E7A`。

## 2. 換算

| 目標 | 用哪個值 | 注意 |
|---|---|---|
| 網頁、Figma、Photoshop RGB 模式 | Hex 或 RGB 0–255 | 直接用 |
| Sculta `mat()` | sRGB 0–1 | 匯出 .glb 時轉成線性 |
| Blender Base Color | 線性 RGB | 檢視轉換用 Standard 才能對回 Hex |
| 印刷 CMYK | 公式 CMYK | 無 ICC，只作參考；印刷前用印廠 ICC 重新分色 |

## 3. Photoshop／Illustrator

- 色票：載入 `.ase`（建議，含群組）或 `.aco`。
- 色彩模式：螢幕交付用 RGB（sRGB）。印刷才轉 CMYK，並標明是公式換算。
- 畫板尺寸：見第 7 節社群尺寸。
- 文字：依 `references/cjk-typography.md` 第 7 節，簡體用 SC 字體，繁體用 TC 字體。
- 匯出：網頁與社群用 PNG 或 sRGB JPEG；保留可編輯原檔。
- 本機沒有 Photoshop／Illustrator。色票檔只驗證了格式可解析（檔頭、色數、名稱、完整讀完），沒有在 Adobe 軟體裡實際載入。

## 4. Figma

- `figma-variables.json` 以 `wenrun` 為根，依色系分組（雲箋、陶土、暮靄、暮林、中性、提案）。每個變數的 `$description` 寫來源行號。
- 匯入需要支援 W3C design tokens 格式的外掛或功能；本機沒有 Figma，未實際匯入。
- 文字樣式：字級取 loop 階梯；漢字行高 1.85，標題字距 0。Figma 的字型清單若沒有 Noto Sans SC／TC，退到對應系統字並在交付說明寫明。

## 5. Blender

- 材質 Base Color 用 `palette.json` 的 `linear` 值。
- 執行：`blender --background --python assets/channels/blender_wenrun_palette.py`。
- 本機用 Blender 4.2.3 無頭執行：建立 31 個材質；把線性值換回 sRGB 後與 Hex 全部相符；檢視轉換 Standard。
- 燈光與算圖：要保留品牌色時，避免會改變色相的檢視轉換（例如 AgX、Filmic 會改變顯示色）。若使用，交付說明要寫明顏色經過色調映射。這是一般性注意事項，未逐一量測各轉換的偏差。

## 6. Sculta 3D

- `assets/channels/sculta_wenrun_palette.sculta`：每個顏色一片色票。
- Sculta 0.4.6 語法：註解用 `#`；命名部件用 `name = box(...)`；放置用 `move(x,y,z)`。
- `--out` 重複時只保留最後一個，所以 .glb 與 .3mf 分開匯出。
- 本機驗證：.glb 的 31 個材質顏色（線性 baseColorFactor）與換算值相符。.3mf 在 0.4.6 **不帶顏色**，需要顏色時交付 .glb。

## 7. 影片、動態與社群尺寸

動效沿用 loop：`--e: cubic-bezier(.22,1,.36,1)`、`--ease: cubic-bezier(.2,.7,.2,1)`，時長 300／600／900ms（`site/style.css:12`、`:214`）。After Effects／CapCut 用同一組貝茲值。開啟減少動態時不做過場。

| 用途 | 尺寸 | 來源等級 |
|---|---|---|
| 簡報 16:9 | 13.333 × 7.5 in | Office 推導，見 office-derivations |
| YouTube 頻道橫幅 | 至少 2560 × 1440 | YouTube 官方說明 |
| YouTube 縮圖 | 建議 3840 × 2160，最小寬 640 | YouTube 官方說明 |
| 小紅書封面 3:4 | 1242 × 1660 或 900 × 1200 | 二手指南，**未取得官方來源** |
| X 頁首 | 1500 × 500 | 二手來源，**未取得官方來源** |

標成二手的尺寸，交付前要再向平台官方說明確認。

## 8. Office

PPTX／DOCX／XLSX 的色、字級、實色見 `references/office-derivations.md`；簡體與繁體的東亞字型與語言標記見 `references/cjk-typography.md` 第 6 節。樣本在 `samples/cjk/`。

## 9. 仍未驗證

- Adobe Photoshop／Illustrator、Figma 實際匯入色票。
- 小紅書與 X 的官方尺寸。
- 印刷 CMYK 實測。
