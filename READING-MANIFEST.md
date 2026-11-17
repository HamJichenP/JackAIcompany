# 角色與階段必讀清單

版本：D0.6。入口：[AGENTS.md](AGENTS.md)、[00-START-HERE.md](00-START-HERE.md)、[VERSION.md](VERSION.md)。

這是必讀路由，不是全部文件自動載入的宣稱。先確定角色及階段，再實際閱讀。重要資訊缺失或版本衝突時停止受影響執行。產品專案以其固定基準為準。

## 角色

| 角色 | 必讀規範 | 角色入口 |
| --- | --- | --- |
| Mac 桌面主 Codex 首次接手 | [公司](standards/01-company.md)、[流程](standards/02-workflow.md)、[通訊](standards/03-communication.md)、[契約](standards/04-contracts.md)、[驗收](standards/05-acceptance.md)、[恢復](standards/06-memory-recovery.md)、[能力](standards/07-capabilities.md) | [director](roles/director.md) |
| herdr 控制者 | 公司、流程、通訊、契約、驗收、恢復、能力（同上連結） | [coordinator](roles/coordinator.md) |
| 架構提案者 | 公司、流程、契約、能力；相關專案現況與決策 | [architect](roles/architect.md) |
| 前端／後端開發者 | 公司、流程、契約、驗收、能力；任務、依據與適用恢復規則 | [frontend](roles/frontend.md)、[backend](roles/backend.md) |
| 資料庫專項 | 公司、契約、驗收、恢復、能力；任務、現有資料與遷移 | [database](roles/database.md) |
| 審查者 | 公司、契約、驗收、能力；需求、CR、任務及候選版本 | [reviewer](roles/reviewer.md) |
| UI 驗證者 | 公司、契約、驗收、能力；操作情境與測試環境 | [ui-verifier](roles/ui-verifier.md) |

## 階段追加

| 階段 | 必讀／核對 |
| --- | --- |
| 公司規範維護與資源選擇 | [來源](sources/GITHUB-SOURCES.md)、[適配](sources/ADAPTATIONS.md)、[skills 設計](skills/README.md)；本次修改的規則及使用者授權 |
| Mac 首次交接 | [載入步驟](setup/MAC-BOOTSTRAP.md)、[提示](setup/MAC-PROMPT.md)、[驗證](setup/VERIFICATION.md) |
| 新正式專案 | 固定基準、專案簡報、能力／授權、契約；按需讀[範本](templates/PROJECT.md) |
| 接新任務 | 任務、依賴、相關契約、起始版本與驗收 |
| 契約變更 | 通訊及契約規範、新 CR、凍結結果、新版包與驗收 |
| 審查／整合／發布 | 驗收規範、實際候選版本、證據、授權及相容／回復安排 |
| 中斷或上下文接續 | 恢復規範、最新狀態／交接／未讀事件／控制者與實際成果 |

## 載入驗收

使用[載入回報範本](templates/LOAD-RECEIPT.md)，記錄實讀路徑、版本、角色、模式、授權、缺項與下一步；完成[理解情境](setup/VERIFICATION.md)。校驗依 [CHECKSUMS.md](CHECKSUMS.md)，其結果不等於理解或 Runtime 通過。

[完整閱讀版](DRAFT-D0.6.md)用於人工全覽；分章是維護來源。按角色逐步讀取，避免把整個長文預先注入每個 Agent。
