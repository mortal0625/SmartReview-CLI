# SmartReview-CLI (AI 驅動的代碼審查助手)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Platform](https://img.shields.io/badge/Platform-Windows-win)
![License](https://img.shields.io/badge/license-MIT-green)

**SmartReview-CLI** 是一個旨在提升開發者效率的命令行工具。它無縫整合了本地的 Python 環境與 Gemini AI 模型，實現了自動化的程式碼審查 (Code Review) 流程。只需一行指令，即可獲得 AI 針對潛在 Bug 的分析與優化建議，無需離開終端機。

## 核心功能

- **🚀 自動化審查**：自動讀取檔案並構建提示詞，將程式碼發送至 AI 進行分析。
- **⚡ 極速回饋**：直接在終端機 (CLI) 顯示審查結果，無需複製貼上到網頁介面。
- **🛡️ 錯誤處理**：內建完善的檔案路徑檢查與編碼處理機制。
- **💻 Windows 優化**：提供批次檔封裝，支援全域指令執行。

## 技術棧

- **語言**：Python 3
- **核心模組**：`argparse` (參數解析), `subprocess` (系統進程調用)
- **AI 整合**：Gemini CLI Integration

## 安裝與設定

### 1. 事前準備
請確保你的系統已安裝以下環境：
*   **Python 3.x**：[前往下載](https://www.python.org/downloads/)
*   **Gemini CLI**：請確保你的終端機中可以直接執行 `gemini` 指令。

### 2. 下載專案
將本專案的 `ai_reviewer.py` 與 `ai-reviewer.bat` 下載至你的電腦中（例如 `C:\Tools\SmartReview`）。

### 3. 設定環境變數 (Windows)
為了在任何路徑下都能使用 `ai-reviewer` 指令，請將專案資料夾加入系統 PATH：

1. 按下 `Win + S` 搜尋 **"編輯系統環境變數"** 並開啟。
2. 點擊右下角的 **"環境變數"** 按鈕。
3. 在 **"使用者變數"** (上方區塊) 找到 `Path` 變數，選取後點擊 **"編輯"**。
4. 點擊 **"新增"**，輸入你的專案路徑 (例如 `C:\Tools\SmartReview`)。
5. 點擊 **"確定"** 儲存所有設定。
6. **重啟你的終端機 (CMD 或 PowerShell)** 以套用變更。

## 使用方式

設定完成後，你可以在任何專案目錄下直接呼叫指令。

### 基本語法
```bash
ai-reviewer <檔案路徑>
```

### 範例

假設你有一個名為 `data_process.py` 的檔案需要審查：

```powershell
ai-reviewer data_process.py
```

### 執行結果範例

程式將會輸出類似以下的 AI 審查報告：

```text
🚀 正在將 'data_process.py' 發送給 Gemini 進行審查...
----------------------------------------
Gemini 回應：
這段程式碼主要功能是處理 CSV 數據，但我發現了幾個潛在問題：
1. 在第 15 行，沒有處理除以零的例外狀況。
2. 建議使用 pandas 庫來替代手動解析 CSV，效能會更好。
...
```

## 授權

本專案採用 MIT License 開源授權。
