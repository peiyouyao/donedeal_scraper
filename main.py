from pathlib import Path

import requests
from rich import print


def main():
    print("Hello from donedeal-scraper!")
    # 1. 使用你捕获到的完整 URL
    # 表示从第11个开始抓10个，你可以根据需要修改
    offset=0
    limit=20
    url = f"https://www.donedeal.ie/ddapi/v1/users/savedads/all?offset={offset}&limit={limit}"
    
    token_file = Path(__file__).parent / "token"
    if not token_file.exists():
        print("[bold red]错误：找不到 token 文件！[/bold red]")
        return
        
    token = token_file.read_text().splitlines()[0].strip()

    # 2. 根据你提供的 Header 进行完整模拟
    headers = {
        "authority": "www.donedeal.ie",
        "accept": "application/json",
        "authorization": f"Bearer {token}",
        "brand": "donedeal",
        "platform": "web",
        "version": "2026.4.30-134307.production",
        "referer": "https://www.donedeal.ie/dashboard/saved/all",
        "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36",
        "accept-language": "en-US,en;q=0.9,zh-CN;q=0.8",
        # "cookie": cookie,
    }

    try:
        # 发起 GET 请求
        response = requests.get(url, headers=headers)
        
        # 打印状态码，方便调试 (200 是正常，401/403 是 Token 或权限问题)
        print(f"Status Code: [bold green]{response.status_code}[/bold green]")
        
        response.raise_for_status()
        data = response.json()
        
        # 假设返回的车辆列表在 'ads' 或 'data' 键下面
        # 你可以先打印出来看一眼结构
        print(data)

    except requests.exceptions.HTTPError as e:
        print(f"[bold red]请求失败，检查 Token 是否过期:[/bold red] {e}")
    except Exception as e:
        print(f"[bold red]程序出错:[/bold red] {e}") # 序出错: 'latin-1' codec can't encode characters in position 29-35: ordinal not in range(256)


if __name__ == "__main__":
    main()
