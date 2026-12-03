#!/usr/bin/env python3
# Простой HTTP-клиент на сокетах (без requests)

import socket
import sys

def http_get(host, port=80, path="/"):
    # Создаём TCP-сокет
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(10)
    
    try:
        print(f"[*] Подключаюсь к {host}:{port}...")
        sock.connect((host, port))
        
        # Формируем простой HTTP/1.1 GET-запрос
        request = (
            f"GET {path} HTTP/1.1\r\n"
            f"Host: {host}\r\n"
            f"User-Agent: SimpleSocketClient/1.0\r\n"
            f"Connection: close\r\n"
            f"\r\n"
        )
        
        print("[*] Отправляю запрос...")
        sock.sendall(request.encode("utf-8"))
        
        # Читаем ответ
        response = b""
        while True:
            data = sock.recv(4096)
            if not data:
                break
            response += data
        
        # Разделяем заголовки и тело
        response_text = response.decode("utf-8", errors="replace")
        if "\r\n\r\n" in response_text:
            headers, body = response_text.split("\r\n\r\n", 1)
        else:
            headers = response_text
            body = ""
        
        print("\n========== ЗАГОЛОВКИ ОТВЕТА ==========")
        print(headers)
        print("\n========== ТЕЛО ОТВЕТА (HTML) ==========")
        # Чтобы не заспамить консоль, выводим первые 1500 символов
        print(body[:1500])
        if len(body) > 1500:
            print(f"\n... (ещё {len(body) - 1500} символов)")
        
    except Exception as e:
        print(f"[!] Ошибка: {e}")
    finally:
        sock.close()
        print("\n[*] Соединение закрыто")

if __name__ == "__main__":
    # Можно передать хост как аргумент, иначе example.com
    host = sys.argv[1] if len(sys.argv) > 1 else "example.com"
    path = sys.argv[2] if len(sys.argv) > 2 else "/"
    http_get(host, path=path)
