import argparse
import subprocess
import sys
import os

def main():
    # 1. 設定參數解析
    parser = argparse.ArgumentParser(description="AI Code Reviewer CLI - 自動化代碼審查工具")
    parser.add_argument("file_path", help="要進行 Review 的程式碼檔案路徑")
    args = parser.parse_args()

    file_path = args.file_path

    # 2. 檢查檔案是否存在
    if not os.path.exists(file_path):
        print(f"❌ 錯誤: 找不到檔案 '{file_path}'")
        sys.exit(1)

    # 3. 讀取檔案內容
    try:
        # 嘗試以 utf-8 讀取，若失敗可視情況加入其他編碼處理
        with open(file_path, "r", encoding="utf-8") as f:
            code_content = f.read()
    except UnicodeDecodeError:
        print(f"❌ 錯誤: 無法解碼檔案 '{file_path}'，請確認檔案為 UTF-8 編碼。")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 讀取檔案時發生錯誤: {e}")
        sys.exit(1)

    if not code_content.strip():
        print("⚠️ 警告: 檔案是空的，沒有內容可以審查。")
        sys.exit(0)

    # 4. 構建提示詞
    prompt = f"請幫我 Review 這段程式碼，指出潛在的 Bug 並提供優化建議：\n\n{code_content}"

    print(f"🚀 正在將 '{file_path}' 發送給 Gemini 進行審查...")
    print("-" * 40)

    # 5. 呼叫系統指令 gemini
    try:
        # subprocess.run 接收 list 形式的參數可以自動處理大部分的跳脫字元問題
        # capture_output=True 會將輸出攔截下來，而不是直接印在螢幕上，方便我們後續處理
        result = subprocess.run(
            ["gemini", prompt],
            capture_output=True,
            text=True,
            encoding='utf-8', # 確保輸出編碼正確
            check=True        # 如果指令回傳非 0 狀態碼，會拋出 CalledProcessError
        )
        
        # 6. 列印結果
        print(result.stdout)

    except FileNotFoundError:
        print("❌ 錯誤: 系統中找不到 'gemini' 指令。\n   請確認你已經安裝了該工具，並且已加入環境變數 PATH 中。")
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        print("❌ 錯誤: Gemini 指令執行失敗。\n錯誤訊息: {e.stderr}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 發生未預期的錯誤: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
