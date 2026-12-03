#!/usr/bin/env python3
# UDP-сервер: принимает сообщения и файл (по кускам)

import socket

HOST = "127.0.0.1"
PORT = 9002
BUFFER = 4096

def run():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((HOST, PORT))
    print(f"[UDP] Сервер слушает {HOST}:{PORT}")
    
    # 1. Сообщение
    data, addr = sock.recvfrom(BUFFER)
    print(f"[UDP] Получено сообщение от {addr}: {data.decode('utf-8')}")
    sock.sendto(b"ACK: message received", addr)
    
    # 2. Размер файла
    data, addr = sock.recvfrom(BUFFER)
    file_size = int(data.decode("utf-8").strip())
    print(f"[UDP] Ожидаю файл размером {file_size} байт")
    
    received = 0
    with open("received_udp.txt", "wb") as f:
        while received < file_size:
            chunk, addr = sock.recvfrom(BUFFER)
            f.write(chunk)
            received += len(chunk)
            # Можно слать ACK, но для простоты не будем (UDP же)
    
    print(f"[UDP] Файл получен ({received} байт), сохранён как received_udp.txt")
    sock.sendto(b"ACK: file received", addr)
    
    sock.close()
    print("[UDP] Сервер завершил работу")

if __name__ == "__main__":
    run()
