# GitHub 資源、skills 與適配清單

版本：D0.6。此清單是研究候選，**未安裝、未複製上游程式、未固定執行版本、未驗證 Mac 相容性**。採用前依[適配規範](ADAPTATIONS.md)記錄版本、依賴、授權與驗證結果。

## skills

| 來源 | 候選內容 | 分類／角色 | 公司適配 |
| --- | --- | --- | --- |
| [mattpocock/skills](https://github.com/mattpocock/skills) | grill-with-docs、to-tickets | 共用專項；主 Codex／架構 | 聚焦關鍵缺口；接公司任務依賴、來源與輸出，不重問已知授權 |
| 同上 | code-review | 共用專項；審查 | 規格／程式標準雙面向；原本自派子代理改由公司控制者／herdr 安排 |
| 同上 | handoff | 共用專項；各角色 | 原版暫存輸出改為專案可追溯紀錄，引用既有成果 |
| [obra/superpowers](https://github.com/obra/superpowers) | systematic-debugging | 共用專項；開發／除錯 | 根因、修正及回歸，接公司重試、任務與資源界線 |
| 同上 | verification-before-completion | 共用驗收方法 | 有證據再聲明，依風險決定適用檢查；不強迫所有變更採同一測試流程 |
| [anthropics/skills](https://github.com/anthropics/skills) | frontend-design | UI 專案；前端 | 依已確認設計及契約，需求改變走 CR |
| 同上 | webapp-testing | 網站專案；驗證者 | 原版 Python Playwright；適配服務啟動、依賴及專案既有測試框架 |
| 同上 | skill-creator | 公司標準維護時 | 使用公司案例評估；模型、CLI 及腳本依環境確認 |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | web-design-guidelines | 網站共用專項 | 區分通用建議及正式驗收，固定規則來源版本 |
| 同上 | react-best-practices | React／Next.js 專案 | 僅用於相符技術棧及實際問題 |
| [wshobson/agents](https://github.com/wshobson/agents) | api-design-principles 等單項 | 有 API 工作的專案 | 接公司 UI—API—資料庫契約及變更；可依適配選單項或支援的包裝 |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | ui-ux-pro-max | 設計系統需求時 | 確認 Python、資源、用戶端對應路徑；約定主要設計方法 |
| [herdrdev/herdr](https://github.com/herdrdev/herdr) | [herdr skill](https://github.com/herdrdev/herdr/blob/master/skills/herdr/SKILL.md) | 共用執行能力；控制者 | 符合 pane 執行前提；加公司派工、去重、回收與恢復 |

前端初始以 frontend-design 為主要候選，UI UX Pro Max 按需補充。共用不代表每次全載入，也不代表所有專案都需要所有技能。

## 其他專案

| 來源 | 定位與適配 |
| --- | --- |
| [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | 規格、提案、設計、情境、任務與變更方法；CLI 按需評估，補公司契約與審查版本 |
| [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | 計畫、發現、進度與恢復方法；自動注入及恢復依實際 hooks 支援驗證 |
| [microsoft/playwright](https://github.com/microsoft/playwright) | 可重現的瀏覽器操作與證據；按專案選 Test／Library／CLI／適合連接方式 |
| [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | Agent 互動操作網站的能力候選，依需要與既有測試工具取捨 |
| [OpenAPITools/openapi-generator](https://github.com/OpenAPITools/openapi-generator) | OpenAPI 專案型別、客戶端／骨架生成；確認執行依賴，生成物不替代行為驗證 |
| [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) | 架構、前端、後端、審查與 UX 角色參考；改寫責任、權限及交付 |
| [github/spec-kit](https://github.com/github/spec-kit) | 計畫、任務與關卡設計參考；不與主流程維護兩份衝突的正式規格 |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 完整框架候選；評估 skills、規則、記憶及 hooks，明確啟用範圍與用戶端差異 |

## 評選及採用

來源優先參考原作者／官方儲存庫及前次高星候選研究。本包不保存會過時的星數排名，也不把星數當成適配或安全證明。

MCP、Plugin、CLI、API 或獨立 skills 均可採用。先確認需求、穩定配置方式、費用、權限、依賴、版本與重疊。候選來源不自動取得公司決策或派工權。

每項目前狀態：**candidate / version-not-pinned / not-installed / not-runtime-verified**。來源網址是定位入口，實作時固定 tag 或 commit，並保存必要資源與授權資訊；本包沒有偷偷啟用遠端程式。
