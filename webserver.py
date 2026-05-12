from flask import Flask, render_template
from gevent.pywsgi import WSGIServer
import requests
from threading import Thread
import time

application=Flask(__name__)


@application.route('/')
def index():
  return render_template('index.html')


def run():
    http_server=WSGIServer(('0.0.0.0', 8080), application)
    http_server.serve_forever()


def keep_awake():
    t=Thread(target=run)
    t.start()


def send_request(url):
    response=requests.get(url)
    print(response.text)


def periodic_check(url, interval=300):
    while True:
        send_request(url)
        time.sleep(interval)


if __name__ == "__main__":
   application.run(host='0.0.0.0', port=8080)
