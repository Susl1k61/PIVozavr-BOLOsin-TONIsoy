#!/usr/bin/env python3
# UDP-клиент: отправляет сообщение и файл, замеряет время

import socket
import time

HOST = "127.0.0.1"
PORT = 9002
BUFFER = 4096

def run():
    # Создаём тот же тестовый файл
    test_content = ("Это тестовый файл для передачи по UDP.\n" * 200).encode("utf-8")
    with open("test_file_udp.txt", "wb") as f:
        f.write(test_content)
    file_size = len(test_content)
    print(f"[UDP] Подготовлен файл test_file_udp.txt размером {file_size} байт")
    
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    # 1. Сообщение
    message = "Привет от UDP-клиента! Это тестовое сообщение."
    start = time.perf_counter()
    sock.sendto(message.encode("utf-8"), (HOST, PORT))
    ack, _ = sock.recvfrom(BUFFER)
    msg_time = time.perf_counter() - start
    print(f"[UDP] Сообщение отправлено. Ответ: {ack.decode()}")
    print(f"[UDP] Время передачи сообщения: {msg_time*1000:.3f} мс")
    
    # 2. Размер файла
    sock.sendto(str(file_size).encode("utf-8"), (HOST, PORT))
    time.sleep(0.05)
    
    # Отправляем файл кусками
    start = time.perf_counter()
    with open("test_file_udp.txt", "rb") as f:
        while True:
            chunk = f.read(BUFFER)
            if not chunk:
                break
            sock.sendto(chunk, (HOST, PORT))
            # небольшая пауза чтобы не потерять пакеты на localhost (хотя на localhost обычно ок)
            time.sleep(0.001)
    
    ack, _ = sock.recvfrom(BUFFER)
    file_time = time.perf_counter() - start
    
    print(f"[UDP] Файл отправлен. Ответ: {ack.decode()}")
    print(f"[UDP] Время передачи файла: {file_time*1000:.3f} мс")
    print(f"[UDP] Скорость: {file_size / file_time / 1024:.1f} КБ/с")
    
    sock.close()
    print("[UDP] Клиент завершил работу")

if __name__ == "__main__":
    run()
