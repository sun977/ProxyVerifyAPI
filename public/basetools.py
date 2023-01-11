#!/usr/bin/env python3
# _*_ coding: utf-8 _*_


"""
Author: wangzhangzheng@qianxin.com
Version: V1.0
Create: 2020.05.26
Usage: python3 poc.py --ip 1.1.1.1 --port 445
Note: 一些小工具
Changelog：
    V1.0: Create
    V1.1：Modify, Add Something
"""


from public.public_base import *


# IP地址合法性较验
# 利用socket中的inet_aton函数将一个字符串IP地址转换为一个32位的网络序列IP地址
# 如果这个函数成功，函数的返回值非零，如果输入地址不正确则会返回零
def ip(ip):
    try:
        if len(ip.split('.')) == 4:
            socket.inet_aton(ip)
            return True
        else:
            return False
    except:
        return False


# 端口是否开放检查
def isportopen(ip, port):
    timeout = config['globalPortTimeout']
    sk = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sk.settimeout(int(timeout))
    try:
        sk.connect((ip, int(port)))
        return True
    except Exception as error:
        return False
    finally:
        sk.close()


def getuuid():
    host_name = socket.gethostname()
    try:
        host_ip = socket.gethostbyname(socket.gethostname())
    except:
        host_ip = '0.0.0.0'
    uid = uuid.uuid1().hex[-12:]

    return {
        'hostname': host_name,
        'ip': host_ip,
        'uid': uid
    }


def list_slice(alist, step):
    # 列表按固定长度切片
    # alist为传入的列表，step为切片的步长
    start = 0
    end = 1

    result = []

    while True:

        fetch = alist[start * step:end * step]
        start = start + 1
        end = end + 1

        if fetch:
            result.append(fetch)
        else:
            break

    return result


if __name__ == '__main__':
    ip = '10.95.58.17'
    port = '123'
    res = isportopen(ip, port)
    print(res)
