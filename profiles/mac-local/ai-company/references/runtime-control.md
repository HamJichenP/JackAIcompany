# 本機背景通道與恢復

背景委託、控制、恢復或部署維護時讀取。新公司驗證必須有使用者明確交接；既有任務的查詢、安全暫停／取消及已授權維護仍可按原授權執行，一般開發不因分級自啟公司。policy_id=`LOCAL-SOLO-BATCH-1`，取代 LOCAL-TIERING-1 的啟動時機，保留 S／M／L 與本文件安全機制。每次背景委託在既有 instructions／任務單附 policy_id、phase=company_verification、tier、理由、技能絕對路徑、使用者交接指令與批次紀錄路徑，以及 max_repair_rounds=3、repair_round、round_phase、stop_on_high_risk=true；不新增或刪減 Bridge 必填欄位。新批次採 LOCAL-ENGINEERING-WORKFLOW-2／3輪，既有批次只依明確版本交接遷移且不清計數。控制者接新委託先讀目前共用技能與 references/batch-verification.md，核對候選、授權、獨立審查、持久輪次及停止條件。卡住提早詢問；高風險需新決策或第3輪仍失敗的項目保存待使用者；跳過及依賴受阻不是完成。既有 run 不自動改政策、清輪次或恢復；在途工作先到安全點保存與確認再採新政策。

## Herdr 窗格配置與收尾（LOCAL-HERDR-LAYOUT-1）

2026-11-29 使用者要求後續任務避免無用分頁和空框累積。本規則由桌面與控制者在新委託的開窗、續接及收尾時執行，不新增常駐清理服務、排程或 hooks；保留 LOCAL-SOLO-BATCH-1、既有審查與安全 gate。這次規則設定不啟動公司驗證，也不切換在途任務或關閉使用者目前要求保留的角色。

- **開窗前核對。** 保持既有控制者與其固定窗格；每個實際在途批次原則上只有一個工作分頁。同批新 command、修正輪及續接先核對既有 tab／pane／terminal／native 映射，沿用原分頁與仍適用的角色，不重開整組。復用終端或空分頁前，須有可追溯的公司管理歸屬及前項工作交付／明確釋放證據，確認未被使用者或既有必要用途保留、也未被其他批次佔用；逐次核對當下 session／tab／pane／terminal／native 映射、實際前景與相關背景／懸停程序，確實只有可用空 shell 才可復用。無法確認釋放、保留、身分或程序時保留並記錄原因；空 shell、idle 或 done 本身不構成復用許可。新增分頁仍須符合原委託的拓撲授權，不能動 default session 或使用者其他終端。
- **角色按需開啟。** 沒有立即可做的已指派工作就不預開窗格；確認缺失、確實需要修正者時才啟動修正角色，不預開整排待命、日誌或展示窗格。必要編制沿用主技能 S／M／L；不得為減窗而省略必要審查。新批次的獨立審查使用新的獨立原生工作階段，可復用已釋放的空終端，但不能沿用實作者或另一批的審查對話冒充新審查。
- **保存管理歸屬。** 在既有批次紀錄中記下本批管理的 session、tab／pane／terminal ID、native ID、角色、用途及清理狀態；控制者仍是該紀錄的單一寫入者。公司管理歸屬須有建立或明確移交證據；出現在清單中、名稱像舊任務、agent_session 殘留或只有 idle／done 都不足以取得清理權限。不新增 Bridge schema 或另一份競寫的總狀態。
- **交接後回收。** 在最終完成回報前，先保存候選、報告、必要證據、native ID 與續接點，由控制者確認角色已交付且無待處理工作，再讓本批臨時角色正常退出。每次關閉前重查明確 ID、實際前景程序及所有相關背景工作，確認只有可釋放的 shell；主題輔助程序須能明確歸屬此空 shell。只關本批管理的已釋放窗格；分頁內全部窗格均可回收才關整頁。控制者、本批尚需的角色、其他批次在途工作及使用者明確要求保留的窗格保持保護；不對 busy／blocked／unknown 或懸停程序送退出鍵，不批准對話、不為清版面中斷任務。
- **後續委託再核對。** 桌面交新批次前檢查前批的收尾紀錄；只有明確已交付、角色已釋放及有管理歸屬的舊空框可回收，不能掃除所有 active 登記 run 或僅看 reported_complete 就結案。遇未知背景程序、身分變動或清理失敗，保存待清理原因並保留窗格，不重送不確定的關閉、不啟動新清理 Agent、不循環喚醒模型。已通過的產品證據與原始資料都保留；清理結果納入交接，與產品驗收分開記錄。

## 背景通道與身分

桌面主Codex先讀 `~/Work/runtime/jackai-company/DEPLOYMENT.json`、`bridge/INSTALLATION.json`、`bridge/OPERATIONS.md`，並實查company_status及控制者身分。歷史驗證不是當前在線證明。MCP名稱jackai_company，八工具與持久cursor；未載入聊天時可用清單所記固定release的bridge.cli操作同一私有服務，不冒稱工具已載入，不向busy/blocked pane貼一般派工。

只有桌面主Codex在已授權專案範圍，透過私有管理CLI註冊run；controller、generation、正式spec/contract/code basis、scope與artifact_root逐值確認。Bridge自身協定版本與產品basis分開，不能把bridge版本當成產品正式規格。C491只支援其既有固定self-test；Bridge4完成升級與真身分恢復後，才允許在正式包指定範圍跑產品basis。使用者目前指定在Codex App聊天交辦與回報，不需要網頁任務看板；已撤回的Lab v2不再派工，既有隔離驗證成果保留。正式業務產品與發布依其具體使用者授權啟動。

先查固定command IDs及未讀events再送新任務；送達不明不換ID重派。已入列、accepted、running、reported_complete與產品驗收各自有證據；idle與Agent自述不能代替驗收。在途pause/cancel等真control版本安全點回報，契約改版先凍結、再新版包及各角色ACK。必要獨立審查、實際UI與機械gate對應同一candidate後，桌面才對外簽收。

重啟先查私有inspect-controller、SQL權威代次、實際boot/PID/start/foreground/native/cwd與未完成工作。不得只改config或根據版面重綁；舊程序未證停止、未知/在途或blocked時保存needs_attention，不自動批准對話、不重派。管理recover-controller有獨立鎖、預期代次及穩定recovery_id；僅明確queued0轉移可保留原ID/hash/期限並輪換票據。resolve-command只能有證據地abandoned_uncertain，不能當完成、回滾或授權重做。這些管理操作不在八個public MCP工具中。

公司專用supervisor僅管理jackai-company headless herdr，不動default或全域restore偏好；沿用原native並保留--no-daemon、官方自動審核及workspace-write。是否已部署/實測以當前DEPLOYMENT及操作證據為準，不因有程式就宣稱開機路徑已通過。Mac需開機且使用者登入；睡眠/關機不保證推論，物理冷啟動、登入啟動、程序重啟與提交client退出須如實區分。 原生resume首個turn前可能缺官方hook身分，supervisor會安全保留needs_attention；桌面先核對真程序及原native，再做只讀身分bootstrap，不能據缺失metadata自動重綁或宣稱完全無人冷啟動。實際恢復程序見runtime OPERATIONS.md。
