'''南邮网站爬取数据项目的保存模块'''


import json

# 定义保存数据到JSON文件的函数
def save_data_to_json(data):
    with open('news_data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    print("数据已保存到 news_data.json 文件中。")

def generate_html_report(data):
    html = "<h2>📰 以下是抓取到的南邮最新 5 条的通知公告</h2><ul>"
    for item in data:
        html += f"<li><a href='{item['link']}'>{item['title']}</a> - {item['date']}</li>"
    html += "</ul>"
    return html