# Google Stitch MCP 與 Stitch Skills 聯動指南

本指南整理自「**Google Stitch + Antigravity + Stitch Skills**」的頂級 UI 設計工作流，適合在需要**先視覺化設計、再自動化生成前端程式碼與產品展示影片**時使用。

---

## 1. 核心架構與角色分工
- **Google Stitch (`stitch.withgoogle.com`)**：負責高保真 UI 視覺生成與迭代（取代傳統從零手繪線框稿），支援自然語言描述、參考圖或網站風格提取。
- **Stitch MCP Server**：作為橋樑，讓 Antigravity 直接讀取 Stitch 專案中的 Screen、資產與設計規格，免去手動匯出 HTML/ZIP。
- **Stitch Skills (`google-labs-code/stitch-skills`)**：官方開源技能庫，提供標準化指令讓 AI 代理學會設計規範同步與多頁迴圈建置。
- **Antigravity**：負責將設計精準轉譯為可維護的前端程式碼（React / Tailwind / shadcn/ui），並進行瀏覽器實機測試。

---

## 2. 環境安裝與接通步驟

### Step 1：取得 Google Stitch API Key
前往 `stitch.withgoogle.com/settings` 產生並複製你的 Stitch API Key。

### Step 2：設定 Stitch MCP Server
在 Antigravity 的 MCP 設定檔（`mcp_config.json`）中加入 Stitch MCP Server 並填入 API Key，確認工具可列出 Stitch 專案與畫面（Screens）。

### Step 3：安裝官方 Stitch Skills
在終端機執行以下命令安裝官方技能集：
```bash
npx skills add google-labs-code/stitch-skills --global
```
核心常用技能包含：
- `enhance-prompt`：將模糊的 UI 想法優化為具備版面、風格、元件細節的專業設計提示詞。
- `stitch-design`：在 Stitch 中建立與調整高保真設計畫面。
- `design-md`：雙向讀取或產生專案的 `DESIGN.md` 設計系統規範檔（亦可反掃描現有程式碼萃取出設計規範）。
- `react-components` / `shadcn-ui`：將 Stitch 畫面拆解為模組化、可維護的 React 與 shadcn/ui 元件。
- `stitch-loop`：搭配 `SITE.md` 與 `next-prompt.md`，讓 AI 代理自動一頁接一頁完成整個多頁網站的建置與串接。
- `remotion`：讀取設計畫面與元件，透過 Remotion 自動生成 60FPS 流暢運鏡的產品展示與教學影片。

---

## 3. 標準實戰工作流（SOP）
1. **構思與增強 Prompt**：用自然語言描述產品目標，透過 `enhance-prompt` 補齊配色、排版與使用者流程細節。
2. **Stitch 視覺定稿**：在 Google Stitch 生成並微調首頁與關鍵畫面，確認視覺滿意後鎖定風格。
3. **萃取 `DESIGN.md`**：讓代理透過 Stitch MCP 讀取專案並產出 `DESIGN.md`（色票、字體、圓角、間距）。
4. **建立 `SITE.md` 並執行 `stitch-loop`**：規劃全站頁面清單，讓 Antigravity 逐頁將設計轉為前端元件並驗證響應式與互動。
5. **瀏覽器驗收與影片輸出**：實際開啟預覽確認互動無誤；若有宣傳需求，呼叫 `remotion` 產出產品 Demo 動畫。
