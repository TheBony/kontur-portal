"""Точка входа для запуска server.py в Docker.

server.py слушает 127.0.0.1, поэтому из хоста через проброшенный порт
недоступен. Внутри контейнера меняем только адрес привязки на 0.0.0.0.
Проверки Host и Origin в server.py остаются прежними: портал по-прежнему
работает только по адресу http://127.0.0.1:<порт>.
"""
import runpy
import socketserver


_original_server_bind = socketserver.TCPServer.server_bind


def _server_bind(self):
    host, port = self.server_address[:2]
    if host == "127.0.0.1":
        self.server_address = ("0.0.0.0", port)
    return _original_server_bind(self)


socketserver.TCPServer.server_bind = _server_bind
runpy.run_path("/app/server.py", run_name="__main__")
