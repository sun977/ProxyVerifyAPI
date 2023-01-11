"""
auth: sunhaobo
version: v1.0
function: 定义邮件HTML格式
usage: 传入表名和数据，返回 html 格式的表格
note:
date: 2022-12-06
"""
from HTMLTable import HTMLTable
from module.send_email import MAIL


class HTMLTABLE:
    def __init__(self):
        '''
        生成邮件正文内容，HTML格式
        table_name ： 表的名称
        rows_text ： 原始数据
        '''
    def creat_html_table(self, table_name, rows_text):
        #  标题内容
        table = HTMLTable(caption=table_name)

        # 没有实现空行
        table.append_data_rows('')

        # 定义表头
        table.append_header_rows((('序号', 'IP地址', '代理端口', '代理协议', '网络类型', '是否加白', '服务', '应用', '需要认证', '互联网IP', '地理位置', '更新时间'),))

        # 表中添加原始数据
        table.append_data_rows(rows_text)

        # 标题样式
        caption_style = {
            'text-align': 'left',  # left 默认、center、right
            'cursor': 'pointer'
        }
        table.caption.set_style(caption_style)

        # 设置边框
        border_style = {
            'border-color': '#000',
            'border-width': '1px',
            'border-style': 'solid',
            'border-collapse': 'collapse',
            # 实现表格居中
            'margin': 'auto',
        }
        # 表格外边框
        table.set_style(border_style)
        # 单元格边框
        table.set_cell_style(border_style)

        # 单元格样式
        # 先得设置cell_style，cell_style包括header_cell_style，会把header_cell_style配置覆盖
        cell_style = {
            'text-align': 'center',
            'padding': '4px',
            'background-color': '#ffffff',    # 白色
            'font-size': '0.95em',
        }
        table.set_cell_style(cell_style)

        # 表头样式
        header_cell_style = {
            'text-align': 'center',
            'padding': '4px',
            'background-color': '#aae1fe',  # 表头背景颜色
            'color': '#000',    # 表头单元格字颜色 黑色
            'font-size': '0.95em',
        }
        table.set_header_cell_style(header_cell_style)

        # # 如果通过率小于80%，标红
        # for row in table.iter_data_rows():
        #     # 共 28，通过 24，通过率= 85.71%
        #     tmp_value = row[3].value
        #     # 85.71%
        #     # tmp_res = re.findall(r".+?通过率= (.+)", tmp_value)[0]
        #     # 85.71
        #     res = tmp_value.strip('%')
        #     if float(res) < 80:
        #         # 通过率<80%，标红
        #         row[3].set_style({
        #             'background-color': '#ffdddd',
        #         })

        # 生产HTML
        html_table = table.to_html()
        # print(html)
        return html_table


if __name__ == '__main__':
    rows_text = (
        ('10.41.229.151', '3128', 'http/https', 'internet', 'False', 'http-proxy', 'Squid http proxy', 'True', '', '', '2022-12-06 09:09:22'),
        ('10.41.229.152', '3128', 'http/https', 'internet', 'False', 'http-proxy', 'Squid http proxy', 'True', '', '', '2022-12-06 09:09:22')
    )
    table_name = '代理数据表测试'
    # html = creat_email_html(table_name, rows_text)
    html = HTMLTABLE().creat_html_table(table_name, rows_text)

    Mail = MAIL()
    subject = '代理表格 Test2'
    # contenthtml = '<h1>Mail Conten HTML</h1>'
    userlist = ['sunhaobo@qianxin.com']  # 收件人列表
    Mail.send_mail_html(subject, userlist, html)
