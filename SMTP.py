"""
邮件通知模块

功能：通过 QQ 邮箱 SMTP 服务，发送爬虫运行状态或抓取结果的邮件通知。
"""

import smtplib
from email.mime.text import MIMEText
from email.header import Header
from config import SMTP_SERVER, SMTP_PORT, SENDER_EMAIL, AUTHORIZATION_CODE, RECEIVER_EMAIL

def send_notification(subject, content, content_type):
    """
    发送邮件通知
    
    Args:
        subject (str): 邮件主题
        content (str): 邮件正文内容
        content_type (str): 邮件内容类型，'plain' 表示纯文本，'html' 表示 HTML 格式
    
    Returns:
        bool: 发送成功返回 True，失败返回 False
    """
    try: # 如果因为网络问题或配置问题导致发送失败，捕获异常并打印错误信息
        # 1. 构造邮件内容（中文需设置编码）
        msg = MIMEText(content, content_type, 'utf-8')
        msg['Subject'] = Header(subject, 'utf-8')   # 标题处理中文
        msg['From'] = SENDER_EMAIL                   # 发件人
        msg['To'] = RECEIVER_EMAIL                   # 收件人

        # 2. 建立 SSL 加密连接（QQ 邮箱强制要求 SSL）
        # 注意：这里使用 SMTP_SSL，端口为 465
        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as server:  #连接到网络，用 with 占用端口资源后，如果有问题会自动关闭
            # 3. 登录邮箱（使用授权码）
            server.login(SENDER_EMAIL, AUTHORIZATION_CODE)
            # 4. 发送邮件
            server.sendmail(SENDER_EMAIL, [RECEIVER_EMAIL], msg.as_string()) # 支持发送给多个收件人，传入列表即可
        
        return True

    except smtplib.SMTPAuthenticationError:
        print("❌ 邮件发送失败：授权码错误，请检查 config.py 中的 AUTHORIZATION_CODE")
    except smtplib.SMTPRecipientsRefused:
        print("❌ 邮件发送失败：收件人被拒绝，请检查 RECEIVER_EMAIL 是否正确")
    except Exception as e:
        print(f"❌ 邮件发送异常：{e}")
    
    return False

