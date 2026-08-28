from bs4 import BeautifulSoup
import requests
from urllib.parse import urljoin
import json
import time

LIST_URL = "https://cxcy.njupt.edu.cn/tzgg/list.htm"
BASE_URL = "https://cxcy.njupt.edu.cn/"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36"
}

def main():
    resp = requests.get(LIST_URL, headers=HEADERS)
    resp.encoding = "utf-8"
    soup = BeautifulSoup(resp.text, "html.parser")   
    time.sleep(0.5)

    ul = soup.find("ul", class_="news_list list2")
    li_list = ul.find_all("li")[:5]
    print(f"抓到通知公告数量：{len(li_list)}")

    res = []
    for li in li_list:
        a = li.find("a")
        href = urljoin(BASE_URL, a["href"])
        title = a.get_text(strip=True)
        full_text = li.get_text(strip=True)
        date = full_text.split(title)[-1].strip()

        res.append({
            "标题": title,
            "发布日期": date,
            "详情页完整URL": href
        })

    with open(r"D:\spider\notice.json", "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=2)

    print("\n====输出结果====")
    print(json.dumps(res, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()


