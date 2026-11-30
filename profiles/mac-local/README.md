# Mac 本機公司政策與共用工程流程

更新：2026-11-30（Asia/Taipei）。補充版本 **LOCAL-ENGINEERING-WORKFLOW-2**。這是經使用者授權採用的 Mac profile，與D0.7核心分開維護；固定D0.6環境亦可在有效授權內採用，不移動固定checkout或自動遷移在途工作。

## 有效規則

- `LOCAL-SOLO-BATCH-1`：平常單一Codex開發、自檢，成果待公司驗證；使用者明確休息／交給公司檢查，才驗當前明確批次。S／M／L決定範圍與交接後必要編制，不自動派工。
- `LOCAL-ENGINEERING-WORKFLOW-2`：新批次最多**3輪實質修正＋獨立複驗**，初審不計；持久計數、不因換名稱／聊天／模型重設。缺授權、契約衝突、必要能力不可用，或兩輪同類失敗且無新證據／可驗證方案時，提早保存並問使用者。第3輪仍失敗保留待決策、依賴受阻。普通已授權可解問題自行處理，提問一次附原因、已試方法、影響、選項及建議。詳見 [批次規則](ai-company/references/batch-verification.md) 與 [機器可讀預設](ai-company/policy.json)。
- `LOCAL-HERDR-LAYOUT-1`：同批沿用工作分頁，角色有立即任務才開；依管理歸屬、交付／釋放及真實程序證據復用／回收，不動在途、未知或使用者保留角色。詳見 [背景規則](ai-company/references/runtime-control.md)。
- 授權、正式契約、獨立驗收、單一寫入者、高風險決策及原有安全／機械關卡維持。舊7輪與第6輪通過保留當時版本歷史；明確遷移至3輪仍沿原計數，不再領3輪。

## 按任務讀取

公司任務先讀 [共用SKILL.md](ai-company/SKILL.md)，再選需要的參考，不一次載入全套：

| 情境 | 入口與採用程度 |
| --- | --- |
| 根因、行為測試、契約、重放恢復、效能、小步驗證 | [原六項方法](ai-company/references/engineering-methods.md)，保留並補充新流程 |
| bug／回歸、便宜局部測試 | [修錯與TDD](ai-company/references/bug-fix.md)，原版TDD／bug-fix playbook的公司適配 |
| 修改影響其他路徑或狀態 | [blast-radius](ai-company/references/blast-radius.md)，驗證關鍵假設與回歸 |
| 同類錯誤反覆發生 | [correct](ai-company/references/prevent-recurrence.md)，優先可執行防護，文件最後 |
| 已明確交接的獨立審查 | [interrogate](ai-company/references/adversarial-review.md)，找反例、實際證明、合併根因，由開發者修正 |
| 批次核對／封存／用量 | [效率與固定工具](ai-company/references/efficient-execution.md)，短摘要、完整證據及精確承接 |
| 缺專案驗證路徑、驗證地圖過期或重要狀態性質 | [按需驗證技能／形式驗證](ai-company/references/verification-skills.md)，任務符合且有授權才建立、維護及實跑 |

原版自動模型面板、委派、Cursor工具、無上限loop、自動PR／合併／改CI或服務均依公司原規則適配，不從外部技能取得新授權。按需程序已文件化，尚未替所有專案生成驗證技能、安裝形式工具或取得其驗收。

## Codex與Claude Code共用方式

兩端原生 `ai-company` 入口路由到同一份共用來源；使用者自然語言交辦，不需 `/tdd`、`/poteto-mode` 或額外選模式。附 [Codex AGENTS.md](entries/AGENTS.md) 與 [Claude CLAUDE.md](entries/CLAUDE.md) 範本。`~/`表示部署者家目錄，Work路徑是此profile慣例，須依實際部署核對。

Git套件保留共用技能、相對參考與腳本結構。採用前確認兩端原生連結、Python3（本版工具以Python3.9標準庫測試）、登入與權限；沒有自動安裝器。Git clone或靜態校驗不代表已安裝、模型已遵循或完成獨立驗收。

## 共用證據工具

[company_evidence.py](ai-company/scripts/company_evidence.py) 以Python標準庫提供policy、snapshot、verify、compare及metrics；不用外部套件，不操作Git、網路、程序、公司STATE或輪次。輸入／輸出限制於明確專案根，拒絕越界、symlink與覆寫證據；原子暫存位於同一已授權輸出目錄。模型仍負責範圍、例外、動態控制與驗收判斷。

從儲存庫根可查看預設及執行工具自檢：

```sh
python3 -B profiles/mac-local/ai-company/scripts/company_evidence.py policy
python3 -B -m unittest discover -s profiles/mac-local/tests -v
```

快照／核對範例以實際授權檔案集合及已建立的證據父目錄執行，詳見 [操作與用量口徑](ai-company/references/efficient-execution.md)。`verify`只證明列入檔案的bytes／mode／SHA符合；`compare`只比較快照；`metrics`只加總提供的正規化用量，不證明全機用量、帳單或行為驗收。私人原始證據留本機，發布只選規範、工具與如實摘要。

## 來源、驗證與更新

精選方法固定參考pstack **0.15.49**／commit `4d5593ed7f5d978ab643800443aad3d8c131d289`，各參考文件列原始路徑與公司適配。上游作者Lauren Tan，[MIT版權與授權聲明](UPSTREAM-PSTACK-LICENSE.txt)隨包保留；公司的原規範與授權範圍維持。

本版與前版結果分開見 [驗證摘要](VERIFICATION.md)。本版已完成兩端自然語言原生任務、第2輪修正後獨立複驗與20項必要門檻；共用工具12項獨立測試通過，未變結果依精確版本承接。原始失敗與缺漏輸出保留為歷史FAIL／UNKNOWN；本次不主張全域機械攔截、形式證明、普遍模型保證或效率省幅。既有7輪歷史與新3輪預設分開。更新或回復前確認備份、版本、實際內容與後續合法修改，只處理授權差異，不用舊整份metadata覆蓋新狀態，不自動恢復舊run或部署。