#!/usr/bin/env python3
# _*_ coding: utf-8 _*_


"""
auth: bigger.wing@gmail.com
version: v1.0
function: 用于发蓝信消息
usage: 
note:
create: 2019.2.4
"""

# 参数:
# msg='测试消息', 定义要发送的消息
# mobile_list=['18566699964', '18771715533'], 定义要发送的对象手机号


import time
import json
import requests


class LanXin(object):

    def __init__(self):
        self.org_id = '2285568'
        self.appId = '2285568-8454144'
        self.appSecret = 'E369D02237F7B25AB5E89C7841F12C0B'
        self.time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())

    def __gettoken(self):
        url = 'https://apigw.b.lx.360.net/v1/apptoken/create'
        params = {
            'grant_type': 'client_credential',
            'appid': self.appId,
            'secret': self.appSecret
        }

        try:
            result = requests.get(url=url, params=params, timeout=3)
            data = result.json()

        except Exception as error:
            print('%s from Lanxin.__gettoken error: %s' % (self.time, error))
            data = {'errCode': 1, 'errMsg': 'UNKNOWN ERROR', 'status': 0}

        if data['errCode'] == 0:
            token = data['data']['app_token']
            return {
                'token': token,
                'status': 1,
                'msg': 'get token success'
            }
        else:
            return {
                'status': 0,
                'msg': 'get token failed'
            }

    def sentmsg(self, msg, mobile_list):

        def getuid(mobile):
            url = 'https://apigw.b.lx.360.net/v1/staffs/id_mapping/fetch'
            token = self.__gettoken()
            if token['status'] == 1:
                token = token['token']
            else:
                print('获取Token失败')

            data = {
                'app_token': token,
                'user_token': '',
                'org_id': self.org_id,
                'id_type': 'mobile',
                'id_value': mobile
            }

            try:
                result = requests.get(url=url, params=data, timeout=3)
                data = result.json()
            except:
                data = {'errCode': 1, 'errMsg': 'OTHER ERROR', 'status': 0}

            if data['errCode'] == 0:
                staffId = data['data']['staffId']
                return {
                    'staffId': staffId,
                    'status': 1,
                    'msg': 'get staffId success'
                }
            else:
                return {
                    'status': 0,
                    'msg': 'get staffId failed'
                }

        uid_list = []
        mobile_success = []
        mobile_fail = []

        for mobile in mobile_list:
            uid_res = getuid(mobile)
            if uid_res['status'] == 1:
                uid = uid_res['staffId']
                uid_list.append(uid)
                mobile_success.append(mobile)
            else:
                print('%s from Lanxin.sentmsg, get %s uid failed, please check' % (self.time, mobile))
                mobile_fail.append(mobile)

        token = self.__gettoken()
        if token['status'] == 1:
            token = token['token']

        url = 'https://apigw.b.lx.360.net/v1/messages/create'
        headers = {'Content-Type': 'application/json'}

        params = {
            'app_token': token
        }

        payload = {
            'userIdList': uid_list,
            'departmentIdList': [''],
            'msgType': 'text',
            'msgData': {
                'text': {
                    'content': msg
                }
            }
        }

        data = json.dumps(payload)
        res = requests.post(url=url, params=params, data=data, headers=headers, timeout=3)

        data = res.json()

        if data['errCode'] == 0:
            for mobile in mobile_success:
                print("%s sent %s message successfully" % (self.time, mobile))
        else:
            print("%s sent message failed" % self.time)


if __name__ == '__main__':
    LanXin().sentmsg(msg='测试消息', mobile_list=['18071752340'])
