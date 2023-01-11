# _*_ coding: utf-8 _*_
# 这里是程序调用主程序
import time

from module.send_email import MAIL    # 引入封装好的邮件模块
from public.public_base import *
from public.mysql import MySQL  # 引入封装好的SQL模块
from module.proxy_update import ProxyUpdate
from module.proxy_2email_html import Proxy2EmailHtml


if __name__ == '__main__':
    today = time.strftime("%Y年%m月%d日", time.localtime())

    # 更新数据库
    ProxyUpdate().proxy2db()    # 里面已经判断是否加白了，添加了 white 字段 true 加白，false 未加白

    # 获取查询数据 生成 html 表格
    content = Proxy2EmailHtml().proxis_table_html('代理发现情况如下表格：')  # 获取html之后的数据  参数：表名

    # 邮件发送
    subject = f'今日代理IP-{today}'
    userlist = ['g-sec@qianxin.com']
    # userlist = ['sunhaobo@qianxin.com']
    Mail = MAIL().send_mail_html(subject, userlist, content)
