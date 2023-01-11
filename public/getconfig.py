#!/usr/bin/env python3
# _*_ coding: utf-8 _*_


"""
auth: bigger.wing@gmail.com
version: 
function: 
usage: 
note: 
"""


import os
import json
import hashlib


current_abs_path = os.path.abspath(__file__)
current_abs_path_dir = os.path.dirname(current_abs_path)
config_path = os.path.abspath(current_abs_path_dir) + '/../config/config.json'
logfile = os.path.abspath(current_abs_path_dir) + '/../log/run.log'
config_md5 = os.path.abspath(current_abs_path_dir) + '/../config/config.md5'


def get_config(file=config_path):
    with open(file, 'r') as config:
        contents = config.read()
        data = json.loads(contents)
        return data

# 检测配置文件md5是否发生变化，变化则更新md5
def get_config_change_status(file=config_path):
    config_md5_file = config_md5
    with open(config_md5_file, 'r') as md5_file:
        contents = md5_file.readlines()
        config_file_md5_old = contents[0]

    hash_code = hashlib.md5(open(config_path, 'rb').read()).hexdigest()
    config_file_md5_new = str(hash_code).lower()

    if config_file_md5_new == config_file_md5_old:
        return {
            'state': 0,
            'msg': 'config not changed',
            'md5': 'md5_old: %s, md5_new: %s' % (config_file_md5_old, config_file_md5_new)
        }
    else:
        with open(config_md5_file, 'r+') as f:
            f.seek(0)
            f.truncate()
            f.write(config_file_md5_new)

        return {
            'state': 1,
            'msg': 'config changed, you should reload process',
            'md5': 'md5_old: %s, md5_new: %s' % (config_file_md5_old, config_file_md5_new)
        }


if __name__ == '__main__':
    res = get_config()
    print(res)
    # md = get_config_change_status()
    # print(md)
