# Mac 打包交接、載入與配置順序

版本：D0.6。此文件是操作設計，不是已執行紀錄。

## 1. 取得規範包

Mac 以使用者授權帳號取得私人儲存庫 HamJichenP/JackAIcompany，建議放 `~/Work/ai-company/`。實際位置由使用者決定並記錄，不含 Windows 本機路徑。

用 Mac 桌面 Codex 開啟該儲存庫。根目錄 AGENTS.md 提供入口，再由必讀清單按角色讀取分章。完整閱讀版供人工或全局檢視，避免每回合將整庫自動匯入。

## 2. 唯讀載入驗收

貼入 [MAC-PROMPT.md](MAC-PROMPT.md) 的提示。讀取入口、版本、必讀清單及相關內容，核對校驗清單，再完成[理解情境](VERIFICATION.md)。回報路徑、版本、模式、授權、缺項及下一步。

檔案校驗只證明對應內容；理解回報也非執行保證。兩者都要記錄，行為可靠性另用隔離專案實測。

## 3. 設定可重複找到規範的入口

此步需使用者另外要求配置後才進行。

- Mac Codex 可使用短全域導引，在適用的公司專案找到公司庫；以實際 CODEX_HOME、指引覆寫及載入結果確認，不只猜預設路徑。
- 產品根目錄入口指向該產品固定版本與狀態，而不是永遠跟隨公司浮動 main。
- Claude Code 依版本／設定使用共同指引或 CLAUDE.md 的相容引用，驗證真正載入且沒有兩套規則。
- skills 原始來源、原生載入位置、Plugin 啟用及各工具設定分開管理；存在於 Git 不等於已載入。

不要將規範包整個搬進個人全域指引。保持入口短，必要文件按角色及階段讀取。每個用戶端與設定檔分別驗證。

## 4. 提出具體配置計畫

列出工具版本、來源、必要依賴、安裝／啟用範圍、角色、權限、費用、更新與停用方式。MCP／Plugin 均可採用，但明確處理派工、記憶及 hooks 衝突。

指定桌面到 herdr 的本機控制方式。herdr pane 內的控制者使用符合官方前提的 skill；桌面端透過明確目標的連接層。持久佇列、接單、去重、通知及喚醒需實作或選現成能力，不能假設文件已提供。

## 5. 依授權配置與隔離測試

授權範圍內配置後，執行 [Harness 測試](VERIFICATION.md)。通過的能力才標可用，未完成維持未配置／未驗證。再建立正式產品專案與固定基準。

## 建議目錄

```text
~/Work/
  ai-company/                 公司標準來源
  projects/<project>/         正式產品與 .ai-company 紀錄
  worktrees/<project>/        planning、integration、frontend、backend、review
  runtime/<project>/<run>/    本機指令、事件、狀態與恢復資料
```

runtime 不等於 Git 訊息匯流排；重要摘要與證據按授權整理到產品庫。不同角色的工作目錄與正式紀錄寫入者分開指定。

## 搬移及升級

Git 保存規範與重要專案資料，不自動搬移憑證、工具、原始會話或正在運行的程序。新機器或新設定檔重新載入驗收。公司與外部來源升級先評估進行中專案，不能靜默替換其基準。

官方參考：[Codex 指引載入](https://learn.chatgpt.com/docs/agent-configuration/agents-md)、[Codex 自訂能力](https://learn.chatgpt.com/docs/customization/overview)、[Claude Code 指引](https://code.claude.com/docs/en/memory)、[herdr 操作 skill](https://herdr.dev/tui/docs/agent-skill/)。
