#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
"""
proxy_2email,proxy_update,basetools里面引用了
from public.public_base import *
但是没有使用函数
"""


"""
referer: http://zhangzheng.wang/
auth: bigger.wing@gmail.com
function: None
version: v1.0
usage: None
note: None
"""

import os
import sys
import time
import json
import uuid
import socket
import pymysql
import signal
import threading
from public.getconfig import *

config = get_config()

self_hostname = socket.gethostname()
self_ip = socket.gethostbyname(self_hostname)
timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())


global_timeout = 10


# 日志记录
class Logger(object):
    def __init__(self, file=logfile):
        self.terminal = sys.stdout
        self.log = open(file, 'a')

    def write(self, msg):
        self.terminal.write(msg)
        self.log.write(msg)

    def flush(self):
        pass


# 这个类基本上没用，先留这里了
class MyThread(threading.Thread):
    def __init__(self, func, args):
        threading.Thread.__init__(self)
        self.func = func
        self.args = args
        self.result = self.func(*self.args)

    def get_result(self):
        try:
            return self.result
        except Exception:
            return


def forcetimeout(timeout):
    def wrap(func):
        def handle(signum, frame):
            raise RuntimeError

        def to_do(*args, **kwargs):
            try:
                signal.signal(signal.SIGALRM, handle)
                signal.alarm(timeout)
                r = func(*args, **kwargs)
                signal.alarm(0)
                return r
            except Exception as error:
                print(error)

        return to_do

    return wrap


if __name__ == '__main__':
    print(self_ip)
    print(self_hostname)
