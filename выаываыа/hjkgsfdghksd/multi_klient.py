#!/usr/bin/env python3
# Multicast-клиент: подписывается на группу и принимает сообщения

import socket
import struct
import sys

MCAST_GRP = "224.1.1.1"
MCAST_PORT = 5007

def run(client_id=1):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    # Привязываемся к порту
    sock.bind(("", MCAST_PORT))
    
    # Подписываемся на multicast-группу
    mreq = struct.pack("4sl", socket.inet_aton(MCAST_GRP), socket.INADDR_ANY)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)
    
    print(f"[Клиент {client_id}] Подписался на {MCAST_GRP}:{MCAST_PORT}")
    print(f"[Клиент {client_id}] Жду сообщения... (Ctrl+C для выхода)")
    
    try:
        while True:
            data, addr = sock.recvfrom(1024)
            print(f"[Клиент {client_id}] Получено от {addr}: {data.decode('utf-8')}")
    except KeyboardInterrupt:
        print(f"\n[Клиент {client_id}] Выход")
    finally:
        # Отписываемся
        sock.setsockopt(socket.IPPROTO_IP, socket.IP_DROP_MEMBERSHIP, mreq)
        sock.close()

if __name__ == "__main__":
    cid = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    run(cid)
