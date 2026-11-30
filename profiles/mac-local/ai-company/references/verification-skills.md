# 按任務建立與維護驗證能力

這是可按需啟用的公司適配程序，不代表每個專案已生成驗證技能、已安裝工具或取得實測。只有任務確實需要、已有產品／依賴／寫入範圍授權時採用；兩端仍讀共用 ai-company 入口。

## 實際使用路徑驗證

**建立**：專案缺可重跑的 UI／CLI／服務驗證時，先從程式、契約與既有測試找主要使用介面、啟動條件、操作方法、可觀察效果與隔離方式。優先沿用既有工具，不自動安裝框架或操作正式資料。

在該專案經授權的技能位置建立 `verify-<app>`，供其原生入口路由到同一來源；不固定寫入 Cursor 專用目錄。包含有效 frontmatter，以及真實的 Launch、Doctor（只讀健康／版本／歸屬核對）、Drive、Evidence、Cleanup 與已使用 helper命令。按正式功能建立地圖，先涵蓋主要3–5項；記錄實際覆蓋與缺口，不能把方便的一條路徑當完整驗收。

生成後實跑啟動、健康檢查、一個已映射功能、證據保存與清理，確認證據仍存在。這只驗證生成技能的可執行性，完整產品驗收仍涵蓋必要情境；替代環境未覆蓋的步驟保持待驗證。只清理本次建立且已確認可釋放的程序／資料，保留證據。

**維護**：程式變更觸及功能地圖或驗證 harness時，核對來源與實際使用路徑；全面稽核才涵蓋全部功能，普通修正聚焦影響範圍。結果分 clean／changed／blocked。只改驗證技能、地圖及其自有 harness；產品回歸交回開發者，不能改文件或預期來掩蓋。更動的 harness須實際重跑，封存仍留證據。不因維護自動派每功能一個 Agent、排程或開 PR。

## 形式驗證

按需情境：重要的競態、重試、互斥、解析邊界或狀態機，有明確性質且一般測試難以涵蓋。從真程式選一項有價值的性質，再依問題選現有可用的 model checker、SMT、proof assistant 或真程式生成輸入檢查。工具缺少時先報條件，不自動安裝或呼叫額外付費服務。

每個模型／性質對應實際程式與原子步驟，記錄固定工具版本、命令、覆蓋檔案、已同步候選、界限及假設。用隔離且已授權的錯誤變體證明能抓到違反，再移除變體並重跑；不能削弱性質讓檢查通過。反例以真程式的步驟與影響說明。通過只涵蓋指定性質與界限。

程式變動後，先跑原檢查，再從實際差異判斷模型過期或產品 bug，更新模型後重跑並確認仍能抓錯。結果分 in-sync／updated／bug／blocked；blocked不前移同步版本。正式承諾變更須有公司契約／使用者決策，不能靠新測試、註解或 commit訊息自行改承諾。模型維護與產品修正分開交付；不增新修正額度。

固定來源 pstack 0.15.49／MIT：
- [create-verification-skill](https://github.com/cursor/plugins/blob/4d5593ed7f5d978ab643800443aad3d8c131d289/pstack/skills/create-verification-skill/SKILL.md)
- [maintain-verification-skill](https://github.com/cursor/plugins/blob/4d5593ed7f5d978ab643800443aad3d8c131d289/pstack/skills/maintain-verification-skill/SKILL.md)
- [create-formal-verification-skill](https://github.com/cursor/plugins/blob/4d5593ed7f5d978ab643800443aad3d8c131d289/pstack/skills/create-formal-verification-skill/SKILL.md)
- [maintain-formal-verification-skill](https://github.com/cursor/plugins/blob/4d5593ed7f5d978ab643800443aad3d8c131d289/pstack/skills/maintain-formal-verification-skill/SKILL.md)
