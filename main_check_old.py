# 这里是程序调用主程序
import time

from module.send_email import MAIL    # 引入封装好的邮件模块
from public.public_base import *
from public.mysql import MySQL  # 引入封装好的SQL模块
from module.proxy_update import ProxyUpdate


# 获取今天的代理数据
def get_proxies():
    today = time.strftime("%Y-%m-%d", time.localtime())   # 获取今天的时间，用来取今天的数据
    sql = (
        "select * from proxy_ip where update_time like '%s%%' and white='False' order by type desc" % today   # 这里取出了所有未加白数据
    )
    # 在proxy_update.py的proxy2db函数已经将判断的是代理的ip信息存放进了proxy_ip表中了，这里只做了提取

    proxies = MySQL(sql=sql).exec()['data']  # public/mysql.py中,重新封装的mysql操作类 --2022-10-15 优化了mysql模块
    return proxies


if __name__ == '__main__':
    today = time.strftime("%Y年%m月%d日", time.localtime())

    # 更新数据库
    ProxyUpdate().proxy2db()    # 里面已经判断是否加白了，添加了 white 字段 true 加白，false 未加白

    res = get_proxies()
    # content = '今日发现内网 %s 条代理地址，清单如下，仅供参考\n\n' % len(res)    # 文本内容
    content = f'{today} 发现内网代理IP {len(res)} 条，清单如下，仅供参考。\n\n'   # 文本内容

    for item in res:
        ip = item['ip']
        port = item['port']
        protocol = item['protocol']
        type=item['type']
        service = item['service']
        authentication = item['authentication']
        internet_ip = item['internet_ip']
        internet_addr = item['internet_addr']

        if authentication == 'True':  # 判断是否需要认证
            authentication = '需要'
        else:
            authentication = '不需要'

        if type == 'internet':   # 判断是内网网代理
            type = '互联网代理'
            i = (
                f'IP地址: {ip}，'
                f'端口：{port}，'
                f'协议：{protocol}, '
                f'类型：{type}, '
                f'服务：{service}, '
                f'认证：{authentication}, '
                f'互联网IP：{internet_ip}, '
                f'地址位置：{internet_addr}'
            )
        else:
            type = '内网代理'
            i = (
                f'IP地址: {ip}，'
                f'端口：{port}，'
                f'协议：{protocol}, '
                f'类型：{type}, '
                f'服务：{service}, '
                f'认证：{authentication}'
            )
        content = content + i + '\n'  # 这是一个坑  不断的追加到content里面然后换行

    subject = f'今日代理IP-{today}'
    content = content
    # userlist = ['g-sec@qianxin.com']
    userlist = ['sunhaobo@qianxin.com']
    Mail = MAIL().send_mail(subject, userlist, content)  # 发送邮件 初始化对象然后调用，并不是取值


