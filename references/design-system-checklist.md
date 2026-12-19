# 設計系統檢核表與 Anti-Slop 規範

## 1. Anti-AI-Slop（反 AI 粗糙感 / LLM UI Smells 8 大禁忌）
設計與撰寫 UI 時，主動避開以下常見 AI 模板通病（包含最新「新時代 AI 味」）：
- **1. 禁止等寬小眉標與無意義小膠囊**：不要在每個標題上方硬塞裝飾性英文小膠囊或等寬編號（如 `WORKSPACE`、`01 // SYSTEM OVERVIEW`），也不要在每個標題下都塞滿灰色解釋小字；**主動做視覺減法**。
- **2. 禁止假即時遙測（Fake Telemetry）**：靜態資料或裝飾卡片旁不要亂放發光綠點或 `LIVE / ACTIVE` 徽章。
- **3. 禁止上下文外洩（Prompt Bleed）**：不要把技術規格或提示詞指令（例如「100% 純前端運算」）寫進給一般終端用戶看的文案裡。
- **4. 禁止無腦紫藍漸層**：不要把所有 Hero 區塊或按鈕都做成 `#6366f1 → #a855f7` 的千篇一律漸層。
- **5. 禁止卡片套卡片（Card-in-Card Overuse）**：不要在大圓角卡片裡面再套一層小卡片；善用留白、細分隔線（`1px`）與字級對比來區分層次。
- **6. 禁止 Emoji 與 ✨ 過度裝飾**：統一使用單一套矢量圖示庫，不要在每個標題前塞入 Emoji。
- **7. 禁止假文案與整數佔位數據**：使用貼合領域的真實標籤與合理非整數數值（如 `24,891`、`96.4%`），避免「Feature 1 / 100% / 1,000」或浮誇詞（`Supercharge` / `Unleash`）。
- **8. 禁止照抄大廠付費字體**：改寫 `awesome-design-md` 範本時，務必將專有付費字體替換為 Google Fonts 免費中英字體（如 `Noto Sans TC` / `Noto Serif TC` + `Inter`），避免退回系統預設醜字體。

---

## 2. `DESIGN.md` 標準範本結構

建立專案時，可直接於專案根目錄生成 `DESIGN.md`：

```markdown
# Design System Specification

## 1. Aesthetic Direction
- Style: [e.g., Precision Bento / Warm Editorial / Obsidian Studio]
- Mood: [3 個形容詞，例如：克制、精準、高可讀性]

## 2. Color Tokens
- `--bg-canvas`: #F8FAFC (頁面底色)
- `--bg-surface`: #FFFFFF (卡片與面板底色)
- `--bg-subtle`: #F1F5F9 (次要區塊 / Hover 底色)
- `--text-primary`: #0F172A
- `--text-secondary`: #475569
- `--text-muted`: #94A3B8
- `--border-default`: #E2E8F0
- `--accent-primary`: #2563EB (全站唯一主視覺強調色)
- `--accent-hover`: #1D4ED8
- `--status-success`: #16A34A
- `--status-warning`: #D97706
- `--status-danger`: #DC2626

## 3. Typography
- Display / Heading: 'Plus Jakarta Sans', 'Noto Sans TC', sans-serif
- Body: 'Inter', 'Noto Sans TC', sans-serif
- Mono / Numbers: 'JetBrains Mono', monospace (`font-variant-numeric: tabular-nums`)
- Scale: H1 (32px/700), H2 (24px/600), H3 (18px/600), Body (15px/400, line-height 1.6), Caption (12px/500)

## 4. Spacing, Radius & Elevation
- Spacing Grid: 4px base (`4, 8, 12, 16, 24, 32, 48, 64px`)
- Radius: Small `6px` (input/badge), Medium `12px` (card), Large `16px` (modal), Pill `9999px` (tag/avatar)
- Elevation: 優先使用 `1px solid var(--border-default)` 搭配極輕微陰影 `0 1px 2px rgba(15, 23, 42, 0.05)`；僅在浮層（Popover/Modal）使用較深陰影。
```

---

## 3. 實用性元件狀態矩陣（Component State Matrix）

每個核心元件實作時必須覆蓋以下狀態：

| 元件 | 必備狀態 | 實用性細節 |
| :--- | :--- | :--- |
| **Button** | Default / Hover / Active / Disabled / Loading | Loading 時顯示 spinner 並鎖定重複點擊，保持按鈕寬度不跳動 |
| **Input / Form** | Default / Focus / Error / Success / Disabled | Error 時顯示明確修正建議（紅框 + 下方提示文字），支援鍵盤操作 |
| **Table / List** | Data / Empty / Loading (Skeleton) / Filtered-Empty | 欄位對齊（文字靠左、數字靠右）、固定表頭、空白狀態提供行動引導按鈕 |
| **Modal / Drawer** | Open / Close / Scrollable Body | 支援 `Esc` 關閉、背景點擊關閉、焦點鎖定（Focus Trap） |
| **Toast / Feedback** | Info / Success / Error | 自動消失但不遮擋主操作按鈕，重要操作提供「復原（Undo）」或明確確認 |

---

## 4. 八大版面結構與構圖模式（Layout & Composition Patterns）

選定視覺風格（01–24）後，搭配以下任一種結構構圖（L1–L8）：

- **L1 滿版英雄敘事（Full-Bleed Hero + Scrollytelling）**：100vh 全螢幕視覺＋置中或下三分之一主標，適合電影／畫報風官網。
- **L2 不對稱雙欄分割（Asymmetric Split 60/40）**：單側固定（Sticky）主圖，另一側獨立捲動文字或表單。
- **L3 便當格模組矩陣（Modular Bento Grid）**：跨欄（`span 2`）與單格大小錯落，適合數據與多維度展示。
- **L4 側邊欄＋主畫布工作台（App Shell）**：左側導覽＋中央畫布＋選用右側檢查器，適合 SaaS 與專業工具。
- **L5 雜誌破格柵欄（Broken Editorial Grid）**：12 欄網格中刻意讓大標題與圖片跨欄重疊，創造時尚畫報張力。
- **L6 橫向畫廊卷軸（Horizontal Lookbook）**：橫向膠捲式滾動搭配 `01 / 06` 計數器與進度條。
- **L7 Z 字型交替敘事（Z-Pattern Alternating）**：左圖右文與左文右圖交替引導視線，適合產品介紹頁。
- **L8 滿版底圖＋四角懸浮 HUD（Floating HUD）**：100% 滿版底圖或 3D/影片，僅在角落與底部放置極簡懸浮膠囊控制列。

---

## 5. 從「好看範本」進化到「價值千萬級旗艦」的 6 個工藝關鍵

1. **禁止「教學標籤感」**：移除「風格展示、示範卡片」字樣，所有文案、數據、導覽列與品牌識別必須 100% 擬真。
2. **字體決定 60% 的身價**：避免系統預設黑體直接裸奔；中文搭配 `Noto Serif TC` / `Noto Sans TC`（調整 `letter-spacing` 與行高），英文標題使用緊湊字距（`-0.03em ~ -0.05em`）搭配專業字體（`Instrument Serif` / `Inter` / `Syne`）。
3. **多層次光影與漸層邊框（Multi-Layered Depth）**：
   - 捨棄單層死板陰影，改用「接觸陰影 + 環境漫射陰影 + 頂部 1px 內高光（`inset 0 1px 0 rgba(255,255,255,0.15)`）」。
   - 使用漸層邊框（Border Gradient）模擬真實金屬或玻璃切面。
4. **膠片顆粒與材質肌理（Micro-Texture / Film Grain）**：在深色或滿版背景疊加極低透明度（`3%–5%`）的 SVG Noise 顆粒，消除數位塑膠感，呈現電影底片或高定紙張的觸感。
5. **真實高定視覺主體（Hero Visual Asset）**：純 CSS 漸層只能做氣氛，無法撐起千萬級質感；旗艦頁必須搭配高解析度 **實景攝影、3D 產品渲染圖或即時 WebGL/Canvas 互動粒子**。
6. **物理級動態編排（Spring & Scroll Choreography）**：靜態圖只有 50% 靈魂；真正的旗艦體驗來自捲動視差、滑鼠跟隨聚光燈、交錯進場（Staggered Reveal）與絲滑的彈簧物理回饋。
