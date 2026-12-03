#!/usr/bin/env python3
# Простейший HTTP-сервер на сокетах
# Отдаёт статическую HTML-страницу на порту 8080

import socket

HOST = "0.0.0.0"
PORT = 8080

HTML = """<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Привет, мир!</title>
    <style>
        body { font-family: Arial, sans-serif; text-align: center; margin-top: 50px; }
        h1 { color: #333; }
    </style>
</head>
<body>
    <h1>Привет, мир!</h1>
    <p>Это простой HTTP-сервер на сокетах.</p>
    <p>Работает на порту 8080.</p>
</body>
</html>
"""

def run_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)
    print(f"[*] HTTP-сервер запущен на http://127.0.0.1:{PORT}")
    print("[*] Нажми Ctrl+C чтобы остановить")
    
    try:
        while True:
            client, addr = server.accept()
            print(f"[+] Подключение от {addr[0]}:{addr[1]}")
            
            # Читаем запрос (нам он особо не нужен)
            request = client.recv(1024).decode("utf-8", errors="ignore")
            print(f"    Запрос: {request.splitlines()[0] if request else 'пусто'}")
            
            # Формируем ответ
            response_body = HTML.encode("utf-8")
            response_headers = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/html; charset=utf-8\r\n"
                f"Content-Length: {len(response_body)}\r\n"
                "Connection: close\r\n"
                "\r\n"
            )
            
            client.sendall(response_headers.encode("utf-8") + response_body)
            client.close()
            print("    [+] Ответ отправлен, соединение закрыто")
            
    except KeyboardInterrupt:
        print("\n[*] Сервер остановлен")
    finally:
        server.close()

if __name__ == "__main__":
    run_server()
