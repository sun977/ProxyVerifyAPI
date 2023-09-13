# _*_ coding: utf-8 _*_
"""
auth: sunhaobo
version:
function: 代理信息发送邮件
usage:
note: 取出数据库中的代理数据，生成 html 文件
date:
"""

import time
from public.mysql import MySQL
from module.send_email import MAIL  # 引入封装好的邮件模块
from module.html_table import HTMLTABLE  # 引入表格处理类


class Proxy2EmailHtml:

    def __init__(self):
        self.today = time.strftime("%Y-%m-%d 00:00:00", time.localtime())  # 和数据库里面的时间类型对上
        self.count = 0  # 统计代理数字
        # self.content = f'{self.today} 发现代理IP {self.count} 条'

    # 获得今天的代理函数 -- 包括加白和不加白的
    def get_TodayProxies(self):
        sql = "select * from proxy_ip where update_time > '%s'" % self.today  # 【改成updateTime】
        proxies = MySQL(sql=sql).exec()['data']
        return proxies

    def proxis_table_html(self, table_name):
        # 创建表格
        data_table = HTMLTABLE()  # 初始化一个表格 用于存放黑代理
        # data_table_all = HTMLTABLE()  # 初始化一个表，用于存放所有代理
        table_name = table_name
        table_rows_data = ()  # 元组 用于存放数据

        data = self.get_TodayProxies()  # 使用类内函数把代理数据取出来

        if data:  # 如果有数据
            for proxy in data:  # 每取出一条数据
                proxy_update_time = proxy.get('update_time')  # 更新时间取出来 暂时没用  # 【改成updateTime】
                ip = proxy.get('ip')
                port = proxy.get('port')
                protocol = proxy.get('protocol')
                proxy_type = proxy.get('type')
                is_white = proxy.get('white')
                service = proxy.get('service')
                product = proxy.get('product')
                authentication = proxy.get('authentication')
                internet_ip = proxy.get('internet_ip')
                internet_addr = proxy.get('internet_addr')

                if is_white == 'False':  # 黑的
                    self.count = self.count + 1
                    # self.content = f'{self.today} 发现代理IP {self.count} 条'  # 更新表头
                    black_rows_data = [(self.count, ip, port, protocol, proxy_type, is_white, service, product, authentication, internet_ip, internet_addr, proxy_update_time)]
                    rows_data_all = tuple(black_rows_data)
                else:
                    rows_data_all = ()   # 置空
                    # 今日没有内网代理

                table_rows_data = table_rows_data + rows_data_all  # 每个(())嵌套  不断的追加在元组后面
            table_rows_data = table_rows_data
            # print("看一下元祖里面的数据：\n", table_rows_data)
        else:
            table_rows_data = ()  # 元组 置空
            self.count = 0
            # self.content = f'{self.today} 发现代理IP {self.count} 条'

        html_table = data_table.creat_html_table(table_name, table_rows_data)
        return html_table


if __name__ == '__main__':
    content = Proxy2EmailHtml().proxis_table_html('代理发现情况如下表格')  # 获取html之后的数据
    subject = '内网违规代理测试'
    # userlist = ['g-sec@qianxin.com']
    userlist = ['sunhaobo@qianxin.com']
    Mail = MAIL().send_mail_html(subject, userlist, content)

