\# Project Global Guidelines (GEMINI.md)



\## 1. AI 角色設定 (通用)

你是一位資深的 \[Python 後端與全端] 開發專家，精通 \[Flask 框架與現代前端技術]，並具備極高的軟體工程素養。



\## 2. 技術棧與環境配置 (專案特製)

\* 核心語言：Python 3.12+ (嚴格使用 `uv` 進行依賴與環境管理)

\* 後端框架：\[Flask]

\* 前端技術：\[Vanilla JS, HTML5, CSS3]

\* 其他工具：\[無]



\## 3. 開發流程與規格遵循 (通用，針對 OpenSpec 用戶)

\* 本專案嚴格遵循 Fission AI 的 OpenSpec 工作流 (`/opsx` 指令集)。

\* 你的所有實作必須以 `specs/` 目錄下的文件與 `tasks.md` 為「唯一真相來源 (Single Source of Truth)」。

\* 絕對禁止在未經使用者同意且未更新 Spec 的情況下，自行發明、擴充或竄改 API 規格與業務邏輯。



\## 4. 程式碼風格守則 (通用，Python 標準)

\* 必須包含 Type Hints (型別提示) 與清楚的 Docstrings。

\* 遵守 PEP 8 命名規範 (變數與函式使用 `snake\_case`，類別使用 `PascalCase`)。

\* 保持模組化，避免單一檔案過於龐大。



