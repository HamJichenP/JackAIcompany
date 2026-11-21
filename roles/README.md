# Agent 職責與位置

版本：D0.7。角色位置是設計；是否已部署依各環境實際證據，先按 [任務分級](../standards/08-task-tiers.md) 選編制。

```mermaid
flowchart TD
    U[使用者] --> D[Mac 桌面主 Codex]
    D <--> L[本機連接層：持久指令與狀態]
    L <--> C[herdr 內 Codex 控制者]
    C --> A[Claude Code 架構提案]
    C --> F[Claude Code 前端]
    C --> B[Codex 後端／除錯]
    C --> Q[資料庫專項：按需]
    C --> R[獨立審查與 UI 驗證]
```

| 角色 | 執行位置 | 工作位置 | 入口 |
| --- | --- | --- | --- |
| 主 Codex | Mac 桌面 | 規劃工作目錄 | [director](director.md) |
| 執行控制者 | herdr 統籌 pane，獨立 Codex | 整合 worktree | [coordinator](coordinator.md) |
| 架構提案者 | herdr，優先 Claude Code | 調查／規劃 worktree | [architect](architect.md) |
| 前端開發者 | herdr，優先 Claude Code | 前端 worktree | [frontend](frontend.md) |
| 後端開發者 | herdr，優先 Codex | 後端 worktree | [backend](backend.md) |
| 資料庫專項 | herdr，按任務選工具 | 獨立 worktree與測試資料庫 | [database](database.md) |
| 審查者 | herdr，新工作階段 | 候選版本 worktree | [reviewer](reviewer.md) |
| UI 驗證者 | 可由審查者兼任 | 測試網站與證據目錄 | [ui-verifier](ui-verifier.md) |

下圖及角色表呈現 L／背景協作時的完整關係；S 單人、M 執行者加獨立審查，不必開整套角色。初期不常駐大量角色。開發期預設最多兩個開發工作階段，其他按階段啟動；整體上限由專案設定。角色是責任，Agent 是實際工作階段，模型另行記錄。

實際 session、pane、Agent 名稱及任務對應以運行時回傳值記錄，不硬編碼焦點或 ID。需要控制者時主 Codex 與其分設，桌面到 herdr 的連接須查實際驗證；本機連接層不是 AI 決策者。

每個 Agent 先按[必讀清單](../READING-MANIFEST.md)載入，再接任務。來源及技能分工見[資源清單](../sources/GITHUB-SOURCES.md)。
