# 扫描代理的类（用来验证是否真的是代理）
"""
rebuild: sunhaobo
version:
function: 判断疑似代理是否真的是代理
usage:
note:
date:

返回字段：
ip: IP地址
internet：互联网地址
protocol：协议，http/socks
type: 类型，如果有互联网地址，则为外网，否则为内网
authentication：是否需要认证
extrainfo：额外信息，即IP地址的地理位置
white: 是否加白，如果是在白名单，则为加白IP
state: 整型，表示是否是新增
"""

import requests
from public.mysql import MySQL

# 判断是否是验证代理
class AuthenticationIdentify:
    def __init__(self, content):
        self.content = content   # 定义一个验证代理的返回字段，然后定义一些关键字再里面匹配（true：代理，false：不是代理）
    # 如果有代理验证失败的关键字提示则表示是代理

    # @property
    def identifyProxy(self):    # 判断返回的关键字来确实是不是代理
        if 'ERR_ACCESS_DENIED' in self.content:  # 字段 ERR_ACCESS_DENIED
            authentication = True
        else:
            authentication = False

        return authentication

# 扫描代理的类--各种疑似代理的IP和端口拿出来--当做代理去挨个尝试
# 访问某个地址--返回的ip是自己的ip-->不是代理
#             或者访问不了      -->不是代理

class ProxyVerify(object):
    def __init__(self, ip, port):
        self.ip = ip
        self.port = str(port)
        self.url = f'{self.ip}:{self.port}'

        # http代理
        self.proxies_http = {
            'http': 'http://' + self.url,
            'https': 'http://' + self.url
        }

        # socks4代理
        self.proxies_socks4 = {
            'http': 'socks4://' + self.url,
            'https': 'socks4://' + self.url
        }

        # socks5代理
        self.proxies_socks5 = {
            'http': 'socks5://' + self.url,
            'https': 'socks5://' + self.url
        }
        self.timeout = 3

    # 内网代理的判断函数
    def intranet(self, proxy):
        # 代码：proxy_check里面的http_ip_verify.py是自己起了一个http服务，用于返回客户端的IP地址
        # 所以这里会去请求10.95.58.94，如果返回的是自己的IP就说明不是代理，内网访问58.94
        # verify_url = 'http://10.95.58.94/'  # 【20221224 添加新的内网http_server GET http://10.95.58.94:8000/api/v1/proxy】
        verify_url = 'http://10.95.58.94:8000/api/v1/proxy'   #【使用成功】
        try:
            # 开代理去访问内网的http服务器，返回200就说明是代理，或者有代理验证的字段特征信息也说明是代理
            res = requests.get(url=verify_url, proxies=proxy, timeout=self.timeout)
            authentication = AuthenticationIdentify(res.text).identifyProxy()   # 已经修改-20221205
            if res.status_code == 200:
                proxy = True  # 状态码是200 说明是代理  这里的 proxy 是一个标记值 true 或者 false 和 实参不一样
            else:
                if authentication:
                    proxy = True  # 返回内部包含代理验证失败字段也表示是代理
                else:
                    proxy = False  # 否则不是代理
        except Exception as error:
            # print(error)
            proxy = False
            authentication = False

        return {
            'proxy': proxy,
            'authentication': authentication,   # proxy 和 authentication 同步都为true或者false
            'type': 'intranet'
        }

    # 外网代理判断函数
    def internet(self, proxy):
        verify_url = 'http://whois.pconline.com.cn/ipJson.jsp?json=true'
        try:
            res = requests.get(url=verify_url, proxies=proxy, timeout=self.timeout)
            authentication = AuthenticationIdentify(res.text).identifyProxy()
            if res.status_code == 200:
                proxy = True
                internet_ip = res.json().get('ip')  # 获取返回的json里面的ip字段，数据是json对象
                internet_addr = res.json().get('addr')  # 获取ip的物理位置
            else:
                if authentication:
                    proxy = True
                    internet_ip = ''   # 要是验证页面就无法获得信息
                    internet_addr = ''
                else:
                    proxy = False
                    internet_ip, internet_addr = '', ''
        except Exception as error:
            # print(error)
            proxy, authentication = False, False
            internet_ip, internet_addr = '', ''

        return {
            'proxy': proxy,
            'authentication': authentication,
            'type': 'internet',
            'internet_ip': internet_ip,
            'internet_addr': internet_addr
        }

    # 私有函数，主要调用
    def __get_type(self, proxy):  # __函数名，说明这个方法是私有方法，外部不可调用
        proxy_list = []  # 定义空的列表用于追加内容进去，内容是字典格式
        verify_intranet = self.intranet(proxy=proxy)  # 获取内网的代理的代理方式  【调用了自己类里面的方法】 返回字典
        verify_internet = self.internet(proxy=proxy)  # 获取外网代理的代理方式  【调用了自己类里面的方法】 返回字典
        for res in [verify_intranet, verify_internet]:  # 内外网代理一起追加了 [字典1，字典2]
            proxy = res.get('proxy')    # 获取proxy的值。true或者false
            authentication = res.get('authentication')  # 获取authentication的值。true或者false
            type = res.get('type')
            internet_ip = res.get('internet_ip', '')
            internet_addr = res.get('internet_addr', '')
            if proxy:   # 如果 proxy 的值为 true，就以字典的形式追加到 proxy_list 中
                proxy_list.append(
                    {'type': type, 'authentication': authentication, 'internet_ip': internet_ip, 'internet_addr': internet_addr}
                )

        return proxy_list


    # 可变不定数量的参数，放在最后
    # *args 表示按位置传递可变数量参数，多出的位置会被处理成元组，不收集 实参
    # **kwagrs 表示按关键字传递可变数量参数，多出的部分会被处理成字典，可以收集 实参

    # x for xx in yy 链表推导式，x 是表达式，xx是限定x表达式中的参数，yy是列表【对列表里的限定的参数执行表达式操作】
    # num = [1, 2, 3, 4, 5]
    # res = [x * 2 for x in num]
    # print(res) 输出
    # [2, 4, 6, 8, 10]
    # 参考：https://blog.csdn.net/jinhuo_2007/article/details/114117195

    # return 里面 调用了私有函数 __get_type ，私有函数里面调用了内网和外网的代理判断函数
    # 同时 列表 里每个字典都追加了 'protocol': protocol 键值对
    def http(self):
        protocol = 'http/https'
        proxies = self.proxies_http
        return [{**proxy, 'protocol': protocol} for proxy in self.__get_type(proxy=proxies)]
        # 如果在自己的代理列表里面
        # {**proxy, 'protocol': protocol} 里面的 **proxy 是从 for 后面的 proxy 里面取出来的，proxy 内容是循环后面的 列表 里来的

    # return 里面 调用了私有函数 __get_type ，私有函数里面调用了内网和外网的代理判断函数
    def socks4(self):
        protocol = 'socks4'
        proxies = self.proxies_socks4   # 字典
        return [{**proxy, 'protocol': protocol} for proxy in self.__get_type(proxy=proxies)]

    # return 里面 调用了私有函数 __get_type ，私有函数里面调用了内网和外网的代理判断函数
    def socks5(self):
        protocol = 'socks5'
        proxies = self.proxies_socks5
        return [{**proxy, 'protocol': protocol} for proxy in self.__get_type(proxy=proxies)]

    # 最后返回所有获取到的IP地址，供proxy_update.py使用（先写到数据库里面然后再使用）
    @property
    def verify(self):
        return self.http() + self.socks4() + self.socks5()


if __name__ == '__main__':
    # res = ProxyVerify(ip='10.251.12.35', port='1080')
    res = ProxyVerify(ip='10.95.55.178', port='3128')
    print(res.verify)
# [{'type': 'intranet', 'authentication': False, 'internet_ip': '', 'internet_addr': '', 'protocol': 'http/https'},
# {'type': 'internet', 'authentication': False, 'internet_ip': '103.114.158.1', 'internet_addr': '香港 移动', 'protocol': 'http/https'}]
