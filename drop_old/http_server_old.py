"""
auth: sunhaobo
date: 2022-12-03
node: api_manager模块调用使用，在服务器上永久运行，GET访问自己服务器IP返回数据
返回数据
{
    "ip": "127.0.0.1"
}
"""
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import time


class HttpProxy(BaseHTTPRequestHandler):
    def do_GET(self):
        NowTime = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        print('%s module.api.HttpProxy.do_GET running successfully' % NowTime)
        try:
            self.send_response(200)  # 这里发送 200 的状态吗，用于后面的程序判断
            self.end_headers()
            # self.wfile.write(b'Hello, world!')
            client_ip = self.client_address[0]  # 获取请求者的 IP
            msg = {
                'ip': client_ip
            }
            msg = json.dumps(msg).encode('utf-8')
            self.wfile.write(msg)  # 把请求者的 IP 信息封成一个字典返回前端
        except Exception as error:
            print('%s module.api.http_server.HttpProxyGET have error: %s' % (NowTime, error))


if __name__ == '__main__':
    # print('HttpProxyGET running \n')
    httpd = HTTPServer(('0.0.0.0', 80), HttpProxy)
    httpd.serve_forever()
