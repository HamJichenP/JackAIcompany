# 自訂 skills 的設計與來源

版本：D0.7。**此目錄目前是能力設計，不含原生 SKILL.md、安裝器或已啟用技能。** 使用者本次要求文件打包；建立／安裝可執行技能是後續另行授權的工作。

公司入口先路由到 [任務分級](../standards/08-task-tiers.md)，只讀任務相關資料與啟動必要角色；背景控制細節按需載入，不重複存成另一套分級規則。先以一個公司統籌入口配合按需參考文件設計，避免一開始拆成大量互相呼叫的技能。下表是邏輯能力，不代表每項都要做成獨立 skill。

| 邏輯能力 | 範圍 | 依據 |
| --- | --- | --- |
| company-orchestrator | 共用；主 Codex | [公司規則](../standards/01-company.md)、[工作流程](../standards/02-workflow.md)、[主角色](../roles/director.md) |
| herdr-coordination | 共用；控制者 | [通訊](../standards/03-communication.md)、[控制者](../roles/coordinator.md)與官方 herdr skill |
| task-routing | 共用 | [分工](../roles/README.md)、實際模型／能力／成本紀錄 |
| contract-change | 介面／資料變更時 | [契約變更](../standards/04-contracts.md) |
| acceptance-gate | 共用 | [驗收](../standards/05-acceptance.md) |
| session-handoff-recovery | 共用 | [記憶與恢復](../standards/06-memory-recovery.md) |
| harness-verification | 配置與維護時 | [驗證](../setup/VERIFICATION.md) |

外部 skills 及調整見[候選清單](../sources/GITHUB-SOURCES.md)與[適配規範](../sources/ADAPTATIONS.md)。

未來原生 skill 應定義名稱、適用情境、必要輸入、工作方法、輸出、驗收與停止條件；附真正需要的參考、範本與腳本。先確認載入與行為，再記錄可用。寫成 skill 不會永久訓練模型，也不會自行取得工具權限。
