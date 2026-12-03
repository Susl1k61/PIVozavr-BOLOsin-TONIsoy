#!/usr/bin/env python3
"""
Простой WebSocket-чат сервер.
Клиенты подключаются, вводят ник и обмениваются сообщениями.
"""

import asyncio
import websockets
from websockets.server import serve

# Множество подключённых клиентов: websocket -> nickname
clients = {}

async def handler(websocket):
    nickname = None
    try:
        # Первое сообщение — ник
        await websocket.send("Введите ваш ник:")
        nickname = await websocket.recv()
        nickname = nickname.strip() or "Аноним"
        clients[websocket] = nickname
        
        # Оповещаем всех
        join_msg = f"*** {nickname} присоединился к чату ***"
        print(join_msg)
        await broadcast(join_msg, exclude=None)
        
        # Основной цикл сообщений
        async for message in websocket:
            text = f"[{nickname}]: {message}"
            print(text)
            await broadcast(text, exclude=websocket)
            
    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        if nickname and websocket in clients:
            del clients[websocket]
            leave_msg = f"*** {nickname} вышел из чата ***"
            print(leave_msg)
            await broadcast(leave_msg, exclude=None)

async def broadcast(message, exclude=None):
    """Отправляет сообщение всем клиентам кроме exclude"""
    if clients:
        await asyncio.gather(
            *[ws.send(message) for ws in clients if ws != exclude],
            return_exceptions=True
        )

async def main():
    host = "0.0.0.0"
    port = 8765
    print(f"[*] WebSocket чат-сервер запущен на ws://{host}:{port}")
    print("[*] Жду подключений...")
    async with serve(handler, host, port):
        await asyncio.Future()  # работаем вечно

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[*] Сервер остановлен")
