#!/usr/bin/env python3
# TCP-сервер: принимает сообщения и файл

import socket
import time
import os

HOST = "127.0.0.1"
PORT = 9001
BUFFER = 4096

def run():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(1)
    print(f"[TCP] Сервер слушает {HOST}:{PORT}")
    
    conn, addr = server.accept()
    print(f"[TCP] Подключился клиент {addr}")
    
    # Сначала принимаем текстовые сообщения
    data = conn.recv(BUFFER).decode("utf-8")
    print(f"[TCP] Получено сообщение: {data}")
    conn.sendall(b"ACK: message received\n")
    
    # Потом принимаем файл
    # Сначала размер
    size_data = conn.recv(BUFFER).decode("utf-8").strip()
    file_size = int(size_data)
    print(f"[TCP] Ожидаю файл размером {file_size} байт")
    
    received = 0
    with open("received_tcp.txt", "wb") as f:
        while received < file_size:
            chunk = conn.recv(min(BUFFER, file_size - received))
            if not chunk:
                break
            f.write(chunk)
            received += len(chunk)
    
    print(f"[TCP] Файл получен ({received} байт), сохранён как received_tcp.txt")
    conn.sendall(b"ACK: file received\n")
    
    conn.close()
    server.close()
    print("[TCP] Сервер завершил работу")

if __name__ == "__main__":
    run()
