import requests
from module.public.func_gaea import *
from module.public.MySQL import OPS as mysql
from module.GetConfig import white_list

from multiprocessing.dummy import Pool as ThreadPool
proxy_ip_file = logfile


def get_proxy():
    proxy = []
    sql = ("select ip, port "
           "from intranet_scan_port "
           "where product like '%proxy%'")
    # sql = "select * from intranet_scan_port where product like '%proxy%' or service like '%proxy%';"
    res = gaea_exec(sql)
    if res['state'] == 1:
        data = res['data']
        for item in data:
            ip = item[0]
            port = item[1]

            # 处理白名单
            white = []
            with open(white_list, 'r') as file:
                data = file.readlines()
                for item in data:
                    white_ip = item.strip()
                    white.append(white_ip)
            if ip in white:
                pass
            else:
                proxy.append({'ip': ip, 'port': port})

        return {
            'state': 1,
            'proxy': proxy
        }
    else:
        return {
            'state': 0,
            'proxy': proxy
        }


def proxy_very_internet(proxy):
    ip = proxy.get('ip')
    port = proxy.get('port')
    proxy_url = 'http://' + ip + ':' + port
    proxies = {'http': proxy_url}

    verify_url = 'http://whois.pconline.com.cn/ipJson.jsp?json=true'

    try:
        res = requests.get(url=verify_url, proxies=proxies, timeout=5)
        if res.status_code == 200:
            internet_ip = res.json()['ip']
            internet_addr = res.json()['addr']
            print(time.ctime(), '发现可访问公网匿名代理服务器，本地IP: %s, 端口: %s, 互联网地址: %s, 位置: %s'
                  % (ip, port, internet_ip, internet_addr), file=open(proxy_ip_file, 'a'))
            print(time.ctime(), '发现可访问公网匿名代理服务器，本地IP: %s, 端口: %s, 互联网地址: %s, 位置: %s'
                  % (ip, port, internet_ip, internet_addr))

        # 清理旧数据
        db = mysql(sql="delete from db_state_proxy where ident=0 and type='internet'")
        db.exec

        # ident归0
        db = mysql(sql="update db_state_proxy set ident=0 where type='internet'")
        db.exec

    except:
        pass


def proxy_very_intranet(proxy):
    ip = proxy.get('ip')
    port = proxy.get('port')
    proxy_url = 'http://' + ip + ':' + port
    proxies = {'http': proxy_url}

    verify_url = 'http://10.95.58.94/'

    try:
        client = requests.get(url=verify_url, timeout=3)
        client = client.json().get('ip')
        res = requests.get(url=verify_url, proxies=proxies, timeout=5)
        if res.status_code == 200:
            ipaddr = res.json().get('ip')
            if ipaddr:
                if client != ipaddr:
                      print(time.ctime(), '发现内网匿名代理IP地址，代理IP: %s，代理端口: %s' % (ipaddr, port), file=open(proxy_ip_file, 'a'))
                      print(time.ctime(), '发现内网匿名代理IP地址，代理IP: %s，代理端口: %s' % (ipaddr, port))
        elif 'Access Denied' in res.text:   # squid代理认证特征
            print(time.ctime(), '发现内网需要认证的代理IP地址，代理IP: %s，代理端口: %s' % (ip, port), file=open(proxy_ip_file, 'a'))
            print(time.ctime(), '发现内网需要认证的代理IP地址，代理IP: %s，代理端口: %s' % (ip, port))
        elif '403 Access denied' in res.text:  # tinyproxy, Polipo代理需认证特征
            print(time.ctime(), '发现内网需要认证的代理IP地址，代理IP: %s，代理端口: %s' % (ip, port), file=open(proxy_ip_file, 'a'))
            print(time.ctime(), '发现内网需要认证的代理IP地址，代理IP: %s，代理端口: %s' % (ip, port))
        elif 'Connection refused' in res.text:  # tinyproxy, Polipo代理需认证特征
            print(time.ctime(), '发现内网需要认证的代理IP地址，代理IP: %s，代理端口: %s' % (ip, port), file=open(proxy_ip_file, 'a'))
            print(time.ctime(), '发现内网需要认证的代理IP地址，代理IP: %s，代理端口: %s' % (ip, port))
        elif 'IP' in res.text and 'MAC' in res.text:  # ccproxy代理需认证特征
            print(time.ctime(), '发现内网需要认证的代理IP地址，代理IP: %s，代理端口: %s' % (ip, port), file=open(proxy_ip_file, 'a'))
            print(time.ctime(), '发现内网需要认证的代理IP地址，代理IP: %s，代理端口: %s' % (ip, port))

    except:
        pass


def proxy_check():
    proxy = get_proxy()
    if proxy['state'] == 0:
        print('no proxies found!')
    else:
        proxy_list = proxy['proxy']
        pool = ThreadPool(10)
        pool.map(proxy_very_intranet, proxy_list)
        pool.map(proxy_very_internet, proxy_list)


if __name__ == '__main__':
    with open(proxy_ip_file, 'w') as file:
        pass
    proxy_check()
