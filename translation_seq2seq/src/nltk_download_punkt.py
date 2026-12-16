# nltk_download_punkt.py
import os
import sys

def main():
    # 检查授权开关是否已生效（必须在进程启动前设置）
    allow = os.environ.get("NLTK_ALLOW_PROXIED_URLOPEN")
    if allow != "1":
        print("[WARN] 环境变量 NLTK_ALLOW_PROXIED_URLOPEN 未设置为 1。")
        print("       如果当前环境配置了代理，下载很可能再次触发 Security Violation。")
        print("       请在 PowerShell 中先执行：")
        print('       $env:NLTK_ALLOW_PROXIED_URLOPEN = "1"')
        print("       然后重新运行本脚本。\n")

    import nltk

    # 可选：在代码层面也显式授权（双保险）
    try:
        nltk.pathsec.ALLOW_PROXIED_FETCH = True
    except AttributeError:
        # 旧版本 NLTK 没有 pathsec 模块，忽略即可
        pass

    print("[INFO] 开始下载 punkt_tab ...")
    ok = nltk.download("punkt_tab")
    if not ok:
        print("[ERROR] punkt_tab 下载失败。")
        print("        请检查：1) 代理是否可信；2) 网络是否可达 raw.githubusercontent.com；")
        print("        3) 是否已正确设置 NLTK_ALLOW_PROXIED_URLOPEN=1。")
        sys.exit(1)

    print("[INFO] 下载成功，开始校验 ...")
    try:
        nltk.data.find("tokenizers/punkt_tab")
    except LookupError:
        print("[ERROR] 数据包未在 NLTK 搜索路径中找到，请检查 nltk_data 目录。")
        sys.exit(1)

    print("[INFO] 校验通过，进行分词测试 ...")
    from nltk.tokenize import sent_tokenize, word_tokenize

    text = "Hello world. NLTK is working now!"
    print("句子分词:", sent_tokenize(text))
    print("词语分词:", word_tokenize(text))
    print("[INFO] 全部完成 ✅")

if __name__ == "__main__":
    main()