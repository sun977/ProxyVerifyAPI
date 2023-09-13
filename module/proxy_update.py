"""
auth: bigger.wing@gmail.com
rebuild: sunhaobo
version:
function: 代理信息更新模块
usage:
note: 1、用来从asset_detail表里面取出疑似代理的IP信息，存入proxy_ip表中
      2、通过proxy_ip表里的 white 字段判断是否加白（看proxy_ip_white里面的IP，在proxy_ip中的white字段是true还是false）
date: 2022-11-15
"""

import ipaddress   # 用来处理IP和网络的库
from public.public_base import *
from public.mysql import MySQL
from module.proxy_verify import ProxyVerify

# 判断是否在白名单
class WhiteIPQuery:
    def __init__(self, ip):
        self.ip = ip

    # 取出所有的几百IP放入 white_iplist
    def all(self):
        white_iplist = MySQL(sql="select ip from proxy_ip_white").exec()['data']  # 这里直接取出IP，不包含其他的字段
        return [item['ip'] for item in white_iplist]   # 白名单
        # 如果在白名单里面就返回

    # 判断某个IP是不是在加白的地址段里面 【如果加白清单为空会报错-20221115】
    def identifyWhite(self):
        for net in self.all():     # 取出来是一堆网络
            net = net.strip()  # 分割
            if ipaddress.ip_address(self.ip) in ipaddress.ip_network(net, strict=False):   # 判断IP是否在取出的网路里面（所以加白清单可以是网络）
                white = True   # 若在，字段white置为true，退出循环
                break
            else:
                white = False   # 不在，字段white置为false
        return white

# 疑似代理数据更新的主类
class ProxyUpdate:
    def __init__(self):
        return

    # 内网端口扫描集群里面扫描-存放进去的数据，取出疑似代理的IP取出来了
    def get_proxy_orginal_list(self):
        sql = (
            "select ip, port, service, product "
            "from asset_detail "
            "where service like 'socks%' or product like '%proxy%' and product not like '%haproxy%'"
        )
        return MySQL(sql=sql).exec()['data']   # 返回一个字典
        # 从asset_detail表中取出服务包含socks，生产商包含proxy的机器并且生产商不包含haproxy（大数据组件）的数据

    # 把上面的从asset_detail取出来的疑似代理的数据插入到proxy_ip表里面
    def proxy2db(self):
        proxy_orginal_list = self.get_proxy_orginal_list()   # 拿到字典数据
        if not proxy_orginal_list:   # 判断列表是否为空
            print('%s, from proxy_update.ProxyUpdate.proxy2db, no proxy found' % timestamp)
        else:
            print('%s, from proxy_update.ProxyUpdate.proxy2db, found %s possible proxies'
                  % (timestamp, len(proxy_orginal_list)))

            for item in proxy_orginal_list:
                ip = item['ip']
                port = item['port']
                service = item['service']
                product = item['product']

                for proxy in ProxyVerify(ip=ip, port=port).verify:  # 这里引用了代理判断的函数 proxy_verify
                    type = proxy['type']
                    protocol = proxy['protocol']
                    internet_ip = proxy['internet_ip']
                    internet_addr = proxy['internet_addr']
                    authentication = proxy['authentication']
                    white = WhiteIPQuery(ip=ip).identifyWhite()  # 在这里判断IP是在加白表里面已经加白，并补充上 white 字段（true/false）然后一并插入 proxy_ip 表
                    sql = (
                            "insert into proxy_ip(ip, port, protocol, type, service, product, authentication, "
                            "internet_ip, internet_addr, white, update_time) "   
                            "values ('%s', '%s', '%s', '%s', '%s', '%s', '%s', '%s', '%s', '%s', now()) "
                            "on duplicate key update "
                            "service='%s', product='%s', authentication='%s', internet_ip='%s', internet_addr='%s', "
                            "white='%s', update_time=now()"
                            % (ip, port, protocol, type, service, product, authentication, internet_ip, internet_addr,
                               white,
                               service, product, authentication, internet_ip, internet_addr, white)
                    ) # 【改成updateTime】
                    MySQL(sql=sql).exec()  # 执行sql语句
                    print({'timestamp': timestamp, **item, **proxy, 'white': white})  #

        return '%s, from proxy_update.ProxyUpdate.proxy2db, proxy discovery finished' % timestamp


if __name__ == '__main__':
    print(ProxyUpdate().proxy2db())
