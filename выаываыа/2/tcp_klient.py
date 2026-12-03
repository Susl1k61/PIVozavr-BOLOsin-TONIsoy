#!/usr/bin/env python3
# TCP-клиент: отправляет сообщение и файл, замеряет время

import socket
import time
import os

HOST = "127.0.0.1"
PORT = 9001
BUFFER = 4096

def run():
    # Создаём тестовый файл
    test_content = ("Это тестовый файл для передачи по TCP.\n" * 200).encode("utf-8")
    with open("test_file.txt", "wb") as f:
        f.write(test_content)
    file_size = len(test_content)
    print(f"[TCP] Подготовлен файл test_file.txt размером {file_size} байт")
    
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((HOST, PORT))
    print(f"[TCP] Подключился к серверу")
    
    # 1. Отправляем сообщение
    message = "Привет от TCP-клиента! Это тестовое сообщение."
    start = time.perf_counter()
    sock.sendall(message.encode("utf-8"))
    ack = sock.recv(BUFFER)
    msg_time = time.perf_counter() - start
    print(f"[TCP] Сообщение отправлено. Ответ: {ack.decode().strip()}")
    print(f"[TCP] Время передачи сообщения: {msg_time*1000:.3f} мс")
    
    # 2. Отправляем файл
    # Сначала размер
    sock.sendall(f"{file_size}\n".encode("utf-8"))
    time.sleep(0.05)  # небольшая пауза чтобы сервер успел
    
    start = time.perf_counter()
    with open("test_file.txt", "rb") as f:
        while True:
            chunk = f.read(BUFFER)
            if not chunk:
                break
            sock.sendall(chunk)
    ack = sock.recv(BUFFER)
    file_time = time.perf_counter() - start
    
    print(f"[TCP] Файл отправлен. Ответ: {ack.decode().strip()}")
    print(f"[TCP] Время передачи файла: {file_time*1000:.3f} мс")
    print(f"[TCP] Скорость: {file_size / file_time / 1024:.1f} КБ/с")
    
    sock.close()
    print("[TCP] Клиент завершил работу")

if __name__ == "__main__":
    run()
