from flask import Flask, request


app = Flask(__name__)


@app.route('/', methods=['get', 'post'])
def index():
    ip = request.remote_addr
    headers = request.headers
    return str('ClientIP: %s\nHeaders:\n%s' % (ip, headers))



if __name__ == '__main__':
    app.run(
        # host='10.95.58.94',
        host='127.0.0.1',
        port='8000',
        debug=True
    )
