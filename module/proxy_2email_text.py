from public.mysql import MySQL
from public.public_base import *
from prettytable import PrettyTable
from module.send_email import MAIL    # 引入封装好的邮件模块
# from HTMLTable import (HTMLTable,)


class Proxy2Email:
    def __init__(self):
        self.today = time.strftime("%Y-%m-%d 00:00:00", time.localtime())

    # @property   # 获得今天的代理函数
    def proxies(self):
        sql = "select * from proxy_ip where update_time > '%s'" % self.today  # 【改成updateTime】
        proxies = MySQL(sql=sql).exec()['data']
        return proxies

    # @property   # 排版好看
    def proxies_table(self):
        proxies = self.proxies()   # 获取今天的代理数据

        if proxies:
            internet_proxy = '可访问互联网的代理: \n'
            intranet_proxy = '可访问内网的代理: \n'
            for proxy in proxies:
                ip = proxy.get('ip')
                port = proxy.get('port')
                protocol = proxy.get('protocol')
                type = proxy.get('type')
                service = proxy.get('service')
                product = proxy.get('product')
                authentication = proxy.get('authentication')
                internet_ip = proxy.get('internet_ip')
                internet_addr = proxy.get('internet_addr')
                white = proxy.get('white')

                if type == 'intranet':
                    proxy = 'ip地址: %s, \t端口: %s, \t协议: %s, \t已加白: %s, \t服务: %s, \t应用: %s, \t要认证: %s' \
                            % (ip, port, protocol, white, service, product, authentication)
                    intranet_proxy = intranet_proxy + proxy + '\n'   # 加在 可访问内网的代理: 换行后面
                else:
                    proxy = 'ip地址: %s\t端口: %s, \t协议: %s, \t已加白: %s, \t服务: %s, \t应用: %s, \t要认证: %s, \t' \
                            '互联网地址: %s, \t地理位置: %s' \
                            % (ip, port, protocol, white, service, product, authentication, internet_ip, internet_addr)
                    internet_proxy = internet_proxy + proxy + '\n'   # 加在 可访问互联网的代理: 换行后面

            proxy = intranet_proxy + internet_proxy

        else:
            proxy = '今日内网未发现任何代理IP地址'

        return proxy

    # @property
    def send(self):
        subject = '今日代理IP地址列表%s' % timestamp
        content = self.proxies_table.__str__()  # 直接返回成 str
        # userlist = ['wangzhangzheng@qianxin.com']
        userlist = ['sunhaobo@qianxin.com']
        # send_mail(subject=subject, content=content, userlist=userlist)
        MAIL().send_mail(subject, userlist, content)  # 发送邮件
        return


if __name__ == '__main__':
    print(Proxy2Email().proxies_table)
    Proxy2Email().send()
