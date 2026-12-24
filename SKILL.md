---
name: ui-design-architect
description: >-
  High-craft, Design-First UI/UX architecture and implementation skill inspired by the
  Google Stitch + Antigravity workflow. Use whenever the user asks to design, build,
  redesign, or polish a web app, mobile UI, dashboard, landing page, or component
  library—whether connected to Google Stitch MCP or working purely locally—to eliminate
  generic "AI slop" and deliver designer-grade, practical, responsive interfaces.
---

# UI Design Architect（頂級美感與實用導向 UI 設計技能）

本技能以「**Design-First（設計先行）**」為核心精神，結合 Google Stitch 與 Antigravity 的專業工作流，確保產出的每個 UI 介面兼具**頂級視覺美感**與**工程實用性**，徹底告別粗糙、千篇一律的「AI 味」介面。

---

## 核心原則（不可妥協的 5 條鐵律）

1. **先立規範，再寫程式（`DESIGN.md` First）**：動手寫任何前端元件前，必須先確立設計系統 Token（色彩、字體、間距、圓角、陰影、動效），避免風格漂移。
2. **拒絕 AI 味（Anti-AI-Slop）**：
   - 嚴禁無腦套用廉價紫藍漸層、過度霓虹發光、Emoji 充當圖示或 `Lorem ipsum` 假字。
   - **破除「新時代 AI 味（LLM UI Smells）」**：
     - 嚴禁在每個模組標題上方硬塞無意義英文小膠囊或等寬小眉標（如 `WORKSPACE`、`01 // SYSTEM OVERVIEW`）。
     - 嚴禁在靜態卡片旁放假即時遙測（如發光綠點或 `LIVE` 徽章），或將技術實作細節外洩到給一般用戶看的文案中（Prompt Bleed）。
     - 嚴禁標題下強加冗長解釋副標題、嚴禁「圓角卡片套圓角卡片（Nested Card-in-Card）」。
3. **實用性與狀態完備（Practicality & All States）**：每個介面都必須考慮 **Loading（骨架屏）、Empty（空狀態引導）、Error（錯誤提示）、Hover/Focus/Disabled** 與真實操作流，不能只有「靜態好看」。
4. **視覺減法與呼吸感（Visual Subtraction & Whitespace）**：寧少勿多，主動拿掉多餘邊框、分隔線與裝飾卡片；透過字重、字級對比與克制留白建立焦點，確保使用者 3 秒內看懂主操作（Primary CTA）。
5. **實機／無上下文視覺審查（Context-Free Visual Verification）**：產出後必須檢查 Desktop / Tablet / Mobile 三種斷點與對比度（WCAG AA ≥ 4.5:1），並以「首次見面的第三方視角」審視截圖，剔除任何模板感與冗餘文案。

---

## 執行工作流（五階段閉環）

### Phase 1：反問釐清與「先發散、再聚焦」（Discovery & Divergence）
1. **反問收集上下文**：面對模糊需求時，先釐清產品類型、核心使用者任務與不可更動區域，不直接盲猜生成。
2. **三方向發散對比（選用）**：若使用者尚未確定風格，可先生成 **2–3 個在版面骨架、字體與色彩完全不同** 的獨立 HTML 方案供同屏盲選，選定方向後再深入打磨（避免對著單一平庸草稿修修補補）。
3. **視覺與配圖準備**：高質感官網／展示頁必須搭配真實攝影或 AI 生成的高定主視覺圖（避免純靠 CSS 漸層空撐）。
4. 選定 **1 種明確的設計風格**（切勿混搭）：
   - **實用／產品導向（01–06）**：
     - `01` **極簡現代（Swiss / Linear）**：高對比、細邊框（`1px solid`）、微灰階層次、俐落無襯線字體。
     - `02` **精準便當格（Precision Bento Grid）**：模組化圓角卡片、等寬數字（`tabular-nums`）、克制狀態色。
     - `03` **溫潤社論（Warm Editorial）**：米白/暖灰底色、襯線標題搭無襯線內文、雜誌感排版。
     - `04` **暗黑工作室（Obsidian Dark Studio）**：深炭黑底（非純黑 `#000`）、半透明毛玻璃與精準高光邊緣。
     - `05` **柔和磨砂（Soft Frosted Glassmorphism）**：半透明毛玻璃、柔和環境光暈、膠囊控制項。
     - `06` **新粗獷主義（Neo-Brutalism）**：`2–3px` 粗黑框、硬邊位移陰影、高飽和撞色。
   - **藝術／設計師導向（07–12）**：
     - `07` **包浩斯幾何構成（Bauhaus Geometric）**：紅黃藍原色塊、嚴謹黑線網格、圓與方幾何張力。
     - `08` **日式和風侘寂極簡（Wabi-Sabi / Zen）**：和紙米白（`#F4F1EA`）、墨灰與苔蘚綠、直書錨點與大比例留白（間 `Ma`）。
     - `09` **液態極光光影（Iridescent Mesh / Aurora）**：深邃夜幕襯托多焦點極光光暈與極細亮白字體。
     - `10` **工業硬體／復古未來（Retro-Hardware / TE Style）**：霧面工業灰機殼、點陣等寬字體、實體旋鈕與亮橘高反差按鍵。
     - `11` **前衛字體實驗（Avant-Garde Typography）**：超大字級標題佔據主視覺、襯線斜體與國際橘撞色，Awwwards 工作室氣場。
     - `12` **有機植物新藝術（Organic Botanical）**：鼠尾草綠畫布、深森林綠文字、細緻鎏金框線與圓拱藝術構圖。
   - **大膽實驗／Pinterest 爆款導向（13–18）**：
     - `13` **酸性平面／液態鍍鉻（Acid Graphics / Y2K Chrome）**：極黑網格、酸性萊姆綠（`#CCFF00`）、液態金屬膠囊與球體。
     - `14` **拼貼剪報地下雜誌（Collage Zine）**：紙膠帶貼紙、微傾斜拍立得相框、螢光筆畫線與手作剪貼質感。
     - `15` **全息戰術 HUD（Cybernetic HUD）**：45 度切角邊框、準星雷達圖、電光青與警戒紅遙測介面。
     - `16` **高飽和海報撞色（Klein Blue Maximalist）**：克萊因藍（`#002FA7`）滿版場域 × 電光珊瑚紅撞色反轉卡片。
     - `17` **3D 黏土擬態（Claymorphism）**：澎潤立體雙向內外陰影、糖果粉嫩色系與大圓角觸感。
     - `18` **復古像素街機（Pixel Arcade）**：階梯像素粗框、螢光洋紅與電玩黃撞色、血條與 RPG 選項框。
   - **滿版電影／畫報敘事導向（19–24）**：
     - `19` **A24 院線電影海報（A24 Theatrical Poster）**：滿版聚光暗角、大字距襯線片名、底部演職員表銘牌。
     - `20` **時尚畫報雙頁跨版（Vogue Luxury Lookbook）**：滿版超大刊頭覆蓋攝影背景、半透明導覽卡與翻頁計數器。
     - `21` **2.39:1 寬銀幕信箱畫幅（Anamorphic Letterbox）**：上下純黑電影黑邊、電影片段時間碼與電影黃雙語字幕。
     - `22` **紀實攝影畫報（Documentary Photo-Essay）**：底部深色漸層遮罩、亮黃垂直錨點與地理經緯度座標。
     - `23` **動畫電影暮光氛圍（Anime Cinematic Sky）**：暮光晚霞漸層搭配高透光磨砂資訊卡，情感張力極強。
     - `24` **建築空間藝廊畫報（Architectural Monograph）**：滿版光影切分 4 欄極細透視格線與極細／極粗字重反差。
3. 選定 **1 種版面結構與構圖模式（L1–L8）**（詳見 [設計系統檢核表](./references/design-system-checklist.md)）：
   - `L1` **滿版英雄敘事（Full-Bleed Hero）**：100vh 全螢幕主視覺＋向下章節敘事。
   - `L2` **不對稱雙欄分割（Asymmetric Split 60/40）**：單側固定主圖＋另一側獨立捲動。
   - `L3` **便當格模組矩陣（Modular Bento Grid）**：`span 2` 與單格大小錯落。
   - `L4` **側邊欄＋主畫布工作台（App Shell）**：左側導覽＋中央畫布＋選用右側檢查器。
   - `L5` **雜誌破格柵欄（Broken Editorial Grid）**：大標題與圖片跨欄重疊，創造畫報張力。
   - `L6` **橫向畫廊卷軸（Horizontal Lookbook）**：左右膠捲式滾動搭配 `01/06` 計數進度。
   - `L7` **Z 字型交替敘事（Z-Pattern Alternating）**：左圖右文與左文右圖交替引導視線。
   - `L8` **滿版底圖＋四角懸浮 HUD（Floating HUD）**：100% 滿版視覺＋極簡角落與底部懸浮控制膠囊。
4. 決定執行軌道：
   - **軌道 A（已接入 Google Stitch MCP）**：參閱 [Stitch MCP 聯動指南](./references/stitch-mcp-workflow.md)，由 Stitch 生成高保真視覺再同步回程式碼。
   - **軌道 B（純本地設計開發）**：直接於專案根目錄建立 `DESIGN.md` 與 `SITE.md` 作為單一真理來源。

> **下指令黃金公式**：`[風格編號] + [構圖編號] + [產品類型] + [核心功能／受眾] + [質感與互動細節]`（例：「用 ui-design-architect，風格選 19 A24 電影 + 構圖選 L8 懸浮 HUD，製作 AI 攝影展官網」）。

### Phase 2：建立設計藍圖（`DESIGN.md` & `SITE.md`）
在開始寫元件前，先產出或更新設計規範（細節見 [設計系統檢核表](./references/design-system-checklist.md)）：
- **「50 行極簡客製 `DESIGN.md` 法則」**：參考 `awesome-design-md` 等大廠規範時，**切忌直接整份貼入 600–700 行原始檔**（容易造成業務語意污染與付費字體找不到而退回醜預設字體）。請濃縮為 **~50 行雙層結構**：
  1. **上半部（規格表）**：只鎖定 3 個核心色票（底色／主文字／1 個強調色）、**免費 Google Fonts 繁中＋英字體**（如 `Noto Serif TC` / `Noto Sans TC` + `Inter`）、間距尺規（4px/8px 倍數）與圓角階層。
  2. **下半部（設計說明 ＋ `Do's and Don'ts`）**：簡述畫面氣氛與明確的去 AI 味禁忌清單（禁止漸層、禁止等寬小眉標、禁止假綠點、禁止巢狀卡片）。
- **`SITE.md`**（多頁應用必備）：條列頁面路由、導覽架構、共用 Layout 與每頁核心 CTA。

### Phase 3：元件化與極致旗艦工藝實作（Crafted Implementation）
1. **佈局與響應式**：優先使用 CSS Grid / Flexbox 與 Mobile-First 斷點，避免寫死寬高造成溢位（確保 390px 手機端零水平捲軸）。
2. **微互動與極致質感升級（Million-Dollar Craft）**：
   - **真實高定視覺主體**：優先使用本機 ComfyUI（如 `z_image_turbo`）或實拍照片結合漸層遮罩（Scrim），絕不用純 CSS 漸層硬撐旗艦首頁。
   - **膠片顆粒與多層光影**：疊加 `3%–5%` SVG Film Grain 消除數位塑膠感；卡片使用「接觸陰影 + 環境漫射 + 頂部 `1px` 內高光（`inset 0 1px 0 rgba(255,255,255,0.12)`）」。
   - **磁性游標與動態編排**：桌面端旗艦展示頁可加入平滑跟隨游標（`data-cursor`）、聲學／視覺開局 Preloader、捲動進度條與交錯浮現（Scroll Reveal）。
   - **互動熱點與感官體驗**：產品展示圖可加入可點擊的結構解剖熱點（Hotspots），影音／創意類專案可整合即時 Canvas 波形與 Web Audio 空間音場試聽。
   - **物理級轉場與焦點**：按鈕與卡片需有 `150ms–250ms cubic-bezier(0.16, 1, 0.3, 1)` 過渡與明確的 `:focus-visible` 鍵盤焦點環。
3. **圖示與視覺素材**：統一使用單一套圖示庫（如 `lucide-react` 或一致筆觸的 SVG），禁止混用不同風格的 Emoji 與線條圖示。
4. **資料與表格實用性**：長文字加上 `truncate` 或合理換行、數字使用 `tabular-nums` 對齊、表單具備即時驗證與清楚的錯誤文案。

### Phase 4：多頁迭代與自動化（可選 Stitch Loop / Remotion）
- 若為多頁網站，採用 `stitch-loop` 思維：**逐頁建置 ➔ 同步共享 Header/Sidebar/Token ➔ 更新進度紀錄**，確保跨頁體驗 100% 一致。
- 若使用者需要產品展示影片，可搭配 **Remotion** 將實作好的 UI 畫面轉為 60FPS 動態展示短片。

### Phase 5：品質稽核與驗收（Self-Audit & Delivery）
交付前先執行確定性檢核腳本檢查精簡 `DESIGN.md` 與反 AI 味禁忌：
```bash
python "<skill_dir>/scripts/verify_ui.py" --design-md "DESIGN.md" --target "<專案或HTML路徑>"
```
再逐項核對以下 6 項（若有任一項未過，立即修正後再交付）：
1. [ ] 色彩與字體是否嚴格遵守 `DESIGN.md`，無任意寫死的雜亂色碼？
2. [ ] 主操作（Primary CTA）是否在視覺上最突出，層級清晰？
3. [ ] 是否包含 Loading / Empty / Error / Hover / Focus 等完整互動狀態？
4. [ ] 手機（375px）與桌面（1440px）寬度下是否皆無水平捲軸或元件遮擋？
5. [ ] 文字與背景對比度是否清晰易讀？
6. [ ] 所有按鈕與連結是否皆有實際行為或清楚的回饋，無無效死按鈕？

---

## 參考資料（按需載入）
- [設計系統檢核表與 Anti-Slop 規範](./references/design-system-checklist.md)
- [Google Stitch MCP 與 Stitch Skills 聯動指南](./references/stitch-mcp-workflow.md)
