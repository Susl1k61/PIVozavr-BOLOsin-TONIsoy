#!/usr/bin/env python3
# Multicast-сервер: периодически отправляет сообщения в группу

import socket
import time
import struct

# Адрес multicast-группы (из диапазона 224.0.0.0 – 239.255.255.255)
MCAST_GRP = "224.1.1.1"
MCAST_PORT = 5007

def run():
    # Создаём UDP-сокет
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    
    # Разрешаем повторное использование адреса
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    # Устанавливаем TTL (время жизни пакета в сети)
    ttl = struct.pack("b", 1)  # 1 = только локальная сеть
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, ttl)
    
    print(f"[*] Multicast-сервер запущен")
    print(f"[*] Группа: {MCAST_GRP}:{MCAST_PORT}")
    print("[*] Отправляю сообщения каждые 2 секунды. Ctrl+C для выхода.")
    
    counter = 1
    try:
        while True:
            message = f"Сервер обновлен #{counter} | время: {time.strftime('%H:%M:%S')}"
            sock.sendto(message.encode("utf-8"), (MCAST_GRP, MCAST_PORT))
            print(f"[>] Отправлено: {message}")
            counter += 1
            time.sleep(2)
    except KeyboardInterrupt:
        print("\n[*] Сервер остановлен")
    finally:
        sock.close()

if __name__ == "__main__":
    run()
