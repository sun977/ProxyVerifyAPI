"""
auth: sunhaobo
date: 2022-12-22
version: v1.0
node: api服务的主函数
"""

import flask
from flask import Flask, request, redirect, url_for
import json
from module.api.mysql_server import *
from public.getconfig import get_config
from module.api.http_server import *
# import threading
# from module.api.http_server import HTTPPROXYSERVER

from werkzeug import run_simple
from werkzeug.middleware.dispatcher import DispatcherMiddleware

# 声明应用
app = Flask(__name__)


@app.before_request
def before_request():
    config = get_config()
    apikey_string = config['api']['api_key']
    url = request.path  # 获取请求的url
    passurl = ["/api/v1/proxy"]  # 允许访问的url 不判断 /api 下面的函数自己判断
    if url in passurl:
        pass
    else:
        res = request.get_data()  # 取出请求数据
        head = json.loads(res)['head']
        apikey = head['apikey']  # 从请求数据中取出来对应的 json 字段
        if apikey == apikey_string:
            return {
                "code": "200",
                "msg": "Authentication successfully",
                "data": ""
            }
            # return redirect(url_for('test'))  # 转到 对应的函数处理
            # 【跳转不过来，报错json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0) 】
        else:
            return {
                "code": "200",
                "msg": "Authentication failed",
                "data": ""
            }

@app.route('/api/v1/proxy', methods=['get', 'post'])
def api():
    # NowTime = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    if request.method == 'GET':
        return HTTPPROXYSERVER().http_proxy_verity(request.remote_addr)  # 获取请求主机和端口，使用函数取出端口， 这里是远端的IP，request.remote_addr，不是request.host
    elif request.method == 'POST':
        config = get_config()  # 导入配置文件
        apikey_string = config['api']['api_key']  # 导入配置文件的 api_key
        url = request.url
        passurl = []  # 允许访问的url
        if url in passurl:
            pass
        else:
            res = request.get_data()  # 取出请求数据
            body = json.loads(res)['body']
            head = json.loads(res)['head']
            apikey = head['apikey']  # 从请求数据中取出来对应的 json 字段
            module = head['module']  # 获取路由用于判断指定的 处理函数
            function = head['function']  #
            if apikey == apikey_string:
                # API 接口
                if module == "mysql_server":
                    if function == "find_proxy_ip_data":
                        # res = find_proxy_ip_data()
                        res = MYSQLSERVER().find_proxy_ip_data()
                        return {
                            "head": {
                                "module": "mysql_server",
                                "function": "find_proxy_ip_data",
                                "code": "200"
                            },
                            "body": {
                                "msg": res['msg'],
                                "state": res['state'],  # state=1 sql exec sql exec successfully
                                "data": res['data']
                            }
                        }
                    elif function == "select_proxy_ip_data":
                        ip = body['ip']
                        # res = select_proxy_ip_data(ip)
                        res = MYSQLSERVER().select_proxy_ip_data(ip)
                        return {
                            "head": {
                                "module": "mysql_server",
                                "function": "select_proxy_ip_data",
                                "code": "200"
                            },
                            "body": {
                                "msg": res['msg'],
                                "state": res['state'],
                                "data": res['data']
                            }
                        }
                    elif function == "insert_proxy_ip_data":
                        ip = body['ip']
                        description = body['description']
                        director = body['director']
                        use_time = body['use_time']
                        # res = insert_proxy_ip_data(ip, description, director, use_time)  # 返回的列表在if里
                        res = MYSQLSERVER().insert_proxy_ip_data(ip, description, director, use_time)
                        return {
                            "head": {
                                "module": "mysql_server",
                                "function": "insert_proxy_ip_data",
                                "code": "200"
                            },
                            "body": {
                                "msg": res['msg'],
                                "state": res['state'],  # state=1 sql exec sql exec successfully
                                "data": res['data']
                            }
                        }
                    elif function == "delete_proxy_ip_data":
                        ip = body['ip']
                        # res = delete_proxy_ip_data(ip)
                        res = MYSQLSERVER().delete_proxy_ip_data(ip)
                        return {
                            "head": {
                                "module": "mysql_server",
                                "function": "delete_proxy_ip_data",
                                "code": "200"
                            },
                            "body": {
                                "msg": res['msg'],
                                "state": res['state'],  # state=1 && data
                                "data": res['data']
                            }
                        }
                    elif function == "update_proxy_ip_data":
                        ip = body['ip']
                        description = body['description']
                        director = body['director']
                        use_time = body['use_time']
                        # res = update_proxy_ip_data(ip, description, director, use_time)
                        res = MYSQLSERVER().update_proxy_ip_data(ip, description, director, use_time)
                        return {
                            "head": {
                                "module": "mysql_server",
                                "function": "update_proxy_ip_data",
                                "code": "200"
                            },
                            "body": {
                                "msg": res['msg'],
                                "state": res['state'],
                                "data": res['data']
                            }
                        }
                    else:
                        return {
                            "head": {
                                "code": "200"
                            },
                            "body": {
                                "msg": f"no function: {function}"
                            }
                        }
                # 这里可以添加让 扫描程序重启的代码 --- 20221224
                else:
                    return {
                        "head": {
                            "code": "200"
                        },
                        "body": {
                            "msg": f"no module: {module}",
                        }
                    }
            else:
                return {
                    "head": {
                        "code": "200"
                    },
                    "body": {
                        "msg": "Authentication failed",
                    }
                }
    else:  # 请求方法不为 GET POST
        return {
            "head": {
                "code": "200"
            },
            "body": {
                "msg": "methed does not support",
            }
        }


if __name__ == '__main__':
    config = get_config()  # 导入配置文件
    apikey_string = config['api']['api_key']
    host = config['api']['host']
    port = config['api']['port']
    debug = config['api']['debug']
    app.run(
        # host=host,
        # port=port,
        # debug=debug,
        host='127.0.0.1',
        port=8000,
        debug=True  # 开启 debug 模式
    )

    # run_simple('127.0.0.1', port=8000, use_debugger=True, application=appGroup)
