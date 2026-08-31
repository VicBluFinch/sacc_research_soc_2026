'''南邮网站爬取数据项目的爬取模块'''



from bs4 import BeautifulSoup
import requests
from requests.compat import urljoin
import time
import random
from config import url, headers

def get_data():
    response = requests.get(url, headers=headers)

    response.encoding = 'utf-8' # 也有可能是 gbk，视情况而定

    time.sleep(random.uniform(2, 3))  # 延迟2-3秒 但是我觉得这个项目不需要延迟，因为只进行了一次请求就完成了任务。加上了这个延迟，以便后续更新应对更复杂的情况

    data_list=[]

    if response.status_code == 200:
        # 使用BeautifulSoup解析网页内容
        soup = BeautifulSoup(response.text, 'lxml')
        # 查找窗口23标签
        column= soup.find('div', class_='post post1 post-23 mbox')
        if not column:
            print("未找到窗口23标签")
            return data_list  # 返回空列表
        
        #找到子标签，也就是当前窗口下的列表
        son_column = column.find('ul',class_="news_list clearfix")

        if son_column:
            #找列表中的标题
            title=son_column.find_all('a')
            #找列表中的日期
            date=son_column.find_all('span',class_="news_meta")
            #找列表中的链接
            need_url=son_column.find_all('a',href=True)
        
        # 限制打印前5个或更少的子标签，防止出 bug
            for i in range(min(5, len(need_url))):  
            # 将相对链接转换为绝对链接
                full_link = urljoin(url, need_url[i]['href'])  
            #一一对应三者
                item= {
                    "title": title[i].get_text(),
                    "date": date[i].get_text(),
                    "link": full_link
                }
                data_list.append(item)
            print(data_list)
        else:
            print("未找到新闻列表")
    else:
        print("请求失败，状态码：", response.status_code)

    return data_list