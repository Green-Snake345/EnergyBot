from gevent.pywsgi import WSGIServer
from webserver import application
import time

def run_server():
    http_server=WSGIServer(('0.0.0.0', 8080), application)
    print("Сервер WSGI запущен и работает")

    try:
        http_server.serve_forever()
    except Exception as e:
        print(f"Произошла ошибка с сервером WSGIServer: {str(e)}")
    finally:
        print("Сервер WSGI отключен")

def awaken_server():
    while True:
        try:
            run_server()
        except Exception as error:
            print(f"Внутренняя ошибка сервера: {str(error)}")
            print(
            "Сервер WSGI переход в спящий режим, перезапуск через 5 секунд")
            time.sleep(5)

if __name__ == "__main__":
    awaken_server()