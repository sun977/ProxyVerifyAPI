from module.SendMail import sendmail
from module.send_email import MAIL    # 引入封装好的邮件模块
from verify_old import proxy_check
from module.public.func_gaea import *

if __name__ == '__main__':
    proxy_ip_file = logfile
    content = '警告：代理IP地址请勿滥用！\n'
    timestr = time.strftime("%Y%m%d", time.localtime())
    with open(proxy_ip_file, 'w') as file:
        pass
    proxy_check()

    with open(proxy_ip_file, 'r') as file:
        data = file.readlines()
        for item in data:
            content = content + item

    subject = '今日代理IP' + timestr
    userlist = ['g-sec@qianxin.com']
    # sendmail(subject=subject, userlist=userlist, content=content)
    Mail = MAIL().send_mail(subject, userlist, content)

