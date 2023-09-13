"""
auth: sunhaobo
date: 2022-12-22
version: v1.0
node: api调用的mysql服务的函数，主要用于对代理扫描加白表的操作
"""

from public.mysql import MySQL
import time

class MYSQLSERVER(object):
    def __init__(self):
        self.time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())

    # 查询数据
    def find_proxy_ip_data(self):
        sql = (
            "select * from proxy_ip_white order by update_time DESC"  # 【改成updateTime】
        )
        try:
            data = MySQL(sql=sql).exec()
        except Exception as error:
            print('%s module.api.mysql_server.find_proxy_ip_data have error: %s' % (self.time, error))
        return data  # 取出数据   return {'state': state, 'data': data, 'msg': msg}

    def select_proxy_ip_data(self, ip):
        sql = (
            "select * from proxy_ip_white where ip='%s'" % ip
        )
        try:
            data = MySQL(sql=sql).exec()
        except Exception as error:
            print('%s module.api.mysql_server.select_proxy_ip_data have error: %s' % (self.time, error))
        return data

    # 插入数据
    def insert_proxy_ip_data(self, ip, desctiption, director, use_time):
        sql = (
                "insert into proxy_ip_white(ip, description, director, use_time)"
                "values ('%s', '%s', '%s', '%s')"
                % (ip, desctiption, director, use_time)
        )
        sql_data = MySQL(sql=sql).exec()  # 如果插入失败，返回值里是没有数据的，没有 state ，就会报错
        # print(sql_data)
        # print(sql_data['msg'])
        if sql_data['state'] == 1:  # state 是 数字 型
            try:
                # print("数据插入成功！")
                sql_find = (
                        "select * from proxy_ip_white where ip = '%s'" % ip
                )
                sql_find_data = MySQL(sql=sql_find).exec()
                # print(sql_find_data)
                return sql_find_data
            except Exception as error:
                print('%s module.api.mysql_server.insert_proxy_ip_data_1 have error: %s' % (self.time, error))
        else:  # state 不是 1 ，说明捕捉到报错，必须把报错变成 str 后才能输出
            try:
                # print("数据插入失败！")
                sql_data['msg'] = str(sql_data['msg'])  # 转换成 字符串才能输出
                return sql_data
            except Exception as error:
                print('%s module.api.mysql_server.insert_proxy_ip_data_2 have error: %s' % (self.time, error))

    # 删除数据
    def delete_proxy_ip_data(self, ip):
        sql = (
                "select * from proxy_ip_white where ip = '%s'" % ip
        )
        sql_data = MySQL(sql=sql).exec()  # 先查询，判断是否有这个记录
        # print(sql_data)
        # print(sql_data['msg'])
        if sql_data['state'] == 1:  # state 是 数字 型
            if sql_data['msg'] == "no data found":  # 没有查询到数据
                sql_data['msg'] = "data does not exist"  # 返回数据不存在
                return sql_data
            else:
                # state = 1 且 data 有数据
                try:
                    # print("数据删除成功！")
                    sql_del = (
                            "delete from proxy_ip_white where ip = '%s'" % ip
                    )
                    sql_del_data = MySQL(sql=sql_del).exec()
                    sql_del_data['msg'] = "delete data successfully"
                    # print(sql_del_data)
                    return sql_del_data
                except Exception as error:
                    print('%s module.api.mysql_server.delete_proxy_ip_data_1 have error: %s' % (self.time, error))
        else:
            try:
                # print("数据删除失败！")
                sql_data['msg'] = str(sql_data['msg'])  # 转换成 字符串才能输出
                return sql_data
            except Exception as error:
                print('%s module.api.mysql_server.delete_proxy_ip_data_2 have error: %s' % (self.time, error))

    # 更新数据
    def update_proxy_ip_data(self, ip, destination, director, use_time):
        sql = (
                "select * from proxy_ip_white where ip = '%s'" % ip
        )
        sql_data = MySQL(sql=sql).exec()  # 先查询，判断是否有这个记录
        # print(sql_data)
        # print(sql_data['msg'])
        if sql_data['state'] == 1:  # state 是 数字 型
            if sql_data['msg'] == "no data found":  # 没有查询到数据
                sql_data['msg'] = "data does not exist"  # 返回数据不存在
                return sql_data
            else:
                # state = 1 且 data 有数据
                try:
                    # print("数据删除成功！")
                    sql_del = (
                            "update proxy_ip_white set description='%s', director='%s', use_time='%s' where ip='%s'" % (
                        destination, director, use_time, ip)
                    )
                    sql_del_data = MySQL(sql=sql_del).exec()
                    sql_del_data['msg'] = "update data successfully"
                    # print(sql_del_data)
                    return sql_del_data
                except Exception as error:
                    print('%s module.api.mysql_server.update_proxy_ip_data_1 have error: %s' % (self.time, error))
        else:
            try:
                # print("数据删除失败！")
                sql_data['msg'] = str(sql_data['msg'])  # 转换成 字符串才能输出
                return sql_data
            except Exception as error:
                print('%s module.api.mysql_server.update_proxy_ip_data_2 have error: %s' % (self.time, error))
