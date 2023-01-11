"""
auth: sunhaobo
date: 2022-12-03
node: api_manager模块调用使用，在服务器上永久运行，GET访问自己服务器IP返回数据
返回数据,返回 request.remote_addr
{
    "ip": "127.0.0.1"
}
"""
import time
from http.server import HTTPServer, BaseHTTPRequestHandler
import json


class HTTPPROXYSERVER(object):
    def __init__(self):
        self.time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())

    def http_proxy_verity(self, ip):
        try:
            return {
                "ip": ip.split(':')[0]  # 获取请求者的 IP   【这里应该获得请求者IP，不是请求主机的IP】
            }
        except Exception as error:
            print('%s module.api.http_server.http_proxy_verity have error: %s' % (self.time, error))


