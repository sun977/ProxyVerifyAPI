# ProxyVerifyAPI
2022-11-15: 1、重建了mysql.py模块
            2、重建了proxy_update.py模块
2022-11-28: 1、重构了send_email.py模块

日志模块在public_base里面，还没有写完
2022-12-03：1、删除多余的send_mail_old.py等模块
            2、将http服务模块改名为api.py,暂时还未调用
            3、更改主程序入口 check.py 为 main_check.py
            4、重写了配置文件的字典，send_email.py模块也从 config/config.json 中读取配置
2022-12-05：1、增加 send_email模块里面发送 html 的功能
            2、主函数 main_check 里面的函数已经取出，主函数只做函数调用
            3、增加 html_table 模块，用于 html 表格的制定和设置
            4、新增 proxy_2email_html 模块，用于发送 html 的邮件，同时承接 main_check 里面的函数

2022-12-22：0、api调用主函数 api_manager
               (1) 拦截器 before_request 认证模块
            1、增加api模块中mysql_server模块
               (1) find_proxy_ip_data
               (2) insert_proxy_ip_data
            2、后面的http_server的也可以用flask实现

2022-12-23: 1、api_key 配置修改到 config.json 中
2022-12-24: 1、调整api_manager的位置到根目录下
            2、完成api模块中的mysql_server调整
               (1)select_proxy_ip_data
               (2)delete_proxy_ip_data
               (3)update_proxy_ip_data
               至此所有的mysql_server模块已经完成

2022-12-25：1、开发新的http_server模块，在api_manager中调用（请求 GET http://127.0.0.1:8000/api/v1/proxy 即可）
2022-12-27：1、优化api_manager模块，集成进去原来http_server功能，返回用户远端的请求IP



