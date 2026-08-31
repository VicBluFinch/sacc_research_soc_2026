'''南邮网站爬取数据项目的主程序入口模块'''


# 导入所需函数
from crawl import get_data
from save import save_data_to_json
from SMTP import send_notification
from save import generate_html_report
import schedule
import time

#定义主函数
def main():
    print("开始爬取数据...")
    data = get_data()  # 调用crawl模块的get_data函数获取数据
    html_content = generate_html_report(data)
    if data: # 判断是否获取到数据
        save_data_to_json(data)  # 调用save模块的save_data_to_json函数保存数据
        judge=send_notification("爬虫已完成", html_content, content_type='html')  
        if judge:  # 判断邮件发送是否成功
            print("📧 邮件通知发送成功！")
        else:
            print("❌ 抓取数据成功，但是邮件通知发送失败！")
    else:
        print("未获取到数据，发送失败的邮件通知。") 
        judge=send_notification("爬虫任务失败", "未获取到数据")  
        if judge: # 判断失败的邮件发送是否成功
            print("📧 失败邮件通知发送成功！")
        else:
            print("❌ 失败邮件通知发送失败！")
    print("任务完成！")




if __name__ == '__main__':
    main()  
    print("已设置定时任务，每天15点执行爬虫任务。")  
    schedule.every().day.at("15:00").do(main)
    while True:
        schedule.run_pending()
        time.sleep(1)
