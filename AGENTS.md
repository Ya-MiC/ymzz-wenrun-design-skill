# AGENTS.md — 代理快速開始

這個目錄就是技能 `ymzz-wenrun-design`。先讀 [SKILL.md](SKILL.md)，再依交付物讀下表的檔案。

## 安裝

- Cursor：專案內 `.cursor/skills/ymzz-wenrun-design` 指向本目錄。
- 其他代理：把本儲存庫放到代理的技能目錄，目錄名 `ymzz-wenrun-design`。

## 交付物對照

| 要做的東西 | 先讀 | 再用 |
|---|---|---|
| 公開網站、落地頁、產品官網 | `references/loop-editorial.md`（含第 10 節 v2） | `assets/tokens/tokens.css` 然後 `assets/loop-editorial/loop-editorial.css`、`loop-editorial.js`；對照 `demo.html` |
| 產品介面（稟冊類） | `references/product-playbook.md`、`references/product-recipes.md` | `assets/tokens/tokens.css` |
| 前端行為、狀態、無障礙 | `references/frontend.md`、`references/interaction-and-states.md` | |
| 後端契約 | `references/backend-contracts.md` | |
| 中文排版（簡體與繁體） | `references/cjk-typography.md` | `samples/cjk/` |
| 分場景排版推薦（字級、行高、字距、段距；授權） | `references/typography-recommendations.md` | 既有 token 與規範優先 |
| Word、PowerPoint、Excel | `references/office-derivations.md` 與 `references/cjk-typography.md` 第 6 節 | `scripts/build_cjk_office_samples.py`、`samples/cjk/` |
| Photoshop、Illustrator、Figma、Blender、Sculta、影片、社群封面 | `references/channels.md` | `assets/channels/` |
| 顏色與對比 | `references/color-and-contrast.md`、`references/contrast-check.md` | `assets/channels/palette-table.md` |

## 簡體與繁體

兩者同等。先確定交付物的語言，再選：

- 簡體：`lang="zh-Hans"` 或 `zh-CN`；Noto Sans SC／Source Han Sans SC，備援 PingFang SC、Microsoft YaHei；Office 東亞字型 Noto Sans SC，語言 zh-CN。
- 繁體：`lang="zh-Hant"` 或 `zh-TW`；Noto Sans TC／Source Han Sans TC，備援 PingFang TC、Microsoft JhengHei；Office 東亞字型 Noto Sans TC，語言 zh-TW。

## 檢查

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m unittest discover -s tests -v
python3 scripts/build_channel_assets.py --check
node --check assets/loop-editorial/loop-editorial.js
```

## 界線

不改 `assets/tokens/tokens.css`。不新增色相。不推送到 main，不合併，不發布，除非擁有者明確同意。
