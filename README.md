# JackAIcompany

以 Mac 桌面 Codex 為主要入口、herdr 內 Codex 為執行控制者，協調 Claude Code 與 Codex 的技術／產品專案作業規範。

- **版本：D0.6**
- **狀態：規範草案已文件化；尚未在 Mac 配置或驗證。**
- 本儲存庫是規範與範本，不是安裝器、連接器或已運行的 AI 公司。
- 發布本文件包不等於授權安裝工具、啟動 Agents、開發產品或變更正式環境。

## 閱讀入口

| 讀者／目的 | 入口 |
| --- | --- |
| AI 首次接手 | [AGENTS.md](AGENTS.md) → [00-START-HERE.md](00-START-HERE.md) → [必讀清單](READING-MANIFEST.md) |
| 人工閱讀完整草案 | [DRAFT-D0.6.md](DRAFT-D0.6.md)（依分章來源組合的閱讀版） |
| Mac 首次交接 | [Mac 載入步驟](setup/MAC-BOOTSTRAP.md)、[可貼給 Mac Codex 的提示](setup/MAC-PROMPT.md) |
| Agent 職責及位置 | [角色索引](roles/README.md) |
| 桌面與 herdr 通訊 | [通訊協定](standards/03-communication.md) |
| GitHub 專案與 skills | [來源與採用清單](sources/GITHUB-SOURCES.md)、[自訂 skills 設計](skills/README.md) |
| 規範及 Harness 驗證 | [驗證規範](setup/VERIFICATION.md) |
| 新產品專案 | [專案入口範本](templates/PROJECT-AGENTS.md)、[專案簡報](templates/PROJECT.md) |

## 第一版分工

- 主 Codex：Mac 桌面入口；需求、正式規格、授權、產品取捨與交付。
- 執行控制者：herdr 內的獨立 Codex；派工、總狀態、成果回收、整合與檢查。
- Claude Code：優先負責架構提案與前端。
- Codex：優先負責後端、複雜除錯。
- 資料庫：按實際資料、工具與任務選擇執行者。
- 審查：新的獨立工作階段，優先交叉審查；依證據判定。

工具、模型、推理設定與任務角色分開記錄。分工是可調整的初始偏好，不是永久能力排名。

## 文件及實作狀態

| 項目 | 現況 |
| --- | --- |
| 共用規範、角色、通訊設計、範本與 Mac 交接提示 | 已文件化 |
| 必讀清單與 [檔案校驗清單](CHECKSUMS.md) | 本文件包的靜態檢查資料 |
| 自訂 skills | 設計已列出；未建立或安裝原生 skills |
| 外部 skills／MCP／Plugin | 候選來源；未固定執行版本、未安裝 |
| 桌面到 herdr 的連接器、持久佇列及自動通知 | 尚未實作或驗證 |
| 自動版本關卡、權限攔截、CI 與中斷接管 | 尚未配置或驗證 |
| 正式產品專案、資料庫及部署 | 尚未建立 |

文件校驗不能證明模型理解；模型聲稱已讀也不能證明完整執行。使用情境測試與實際關卡補強，見[驗證規範](setup/VERIFICATION.md)。

## 維護方式

分章文件是維護來源。修改規則時同步檢查引用、必讀清單及版本；重新產生完整閱讀版與校驗清單。保留草案／定案狀態及實際驗證結果，不將提案誤記為已部署能力。

Mac 取得此私人儲存庫後，先完成唯讀載入驗收。後續安裝與執行須依使用者另外給定的指示與授權進行。
