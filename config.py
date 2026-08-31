'''南邮网站爬取数据项目的配置文件
'''

# ---------- 爬取配置 ----------
url = 'https://cxcy.njupt.edu.cn/' #设置抓取的网页地址

headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0'} # 请求头


# ---------- 邮件通知配置 ----------
SMTP_SERVER = 'smtp.qq.com'          # QQ 邮箱的 SMTP 服务器地址
SMTP_PORT = 465                       # SSL 加密端口
SENDER_EMAIL = 'example@qq.com'      # 你的发件邮箱
AUTHORIZATION_CODE = 'your_authorization_code' # 注意：是授权码，不是 QQ 密码！
RECEIVER_EMAIL = 'example@qq.com'  # 可以给自己发，也可以发给别人