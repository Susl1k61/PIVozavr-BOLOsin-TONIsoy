#!/usr/bin/env python3
"""
Простой WebSocket-клиент для чата.
Запуск: python3 chat_client.py [ник]
"""

import asyncio
import websockets
import sys

async def chat_client(nickname=None):
    uri = "ws://127.0.0.1:8765"
    
    try:
        async with websockets.connect(uri) as websocket:
            # Получаем запрос ника
            prompt = await websocket.recv()
            print(prompt)
            
            if not nickname:
                nickname = input("> ").strip() or "Аноним"
            else:
                print(f"> {nickname}")
            
            await websocket.send(nickname)
            
            # Задача на чтение входящих сообщений
            async def receive():
                try:
                    async for message in websocket:
                        print(f"\r{message}\n> ", end="", flush=True)
                except websockets.exceptions.ConnectionClosed:
                    print("\n[*] Соединение закрыто сервером")
            
            receive_task = asyncio.create_task(receive())
            
            # Читаем ввод пользователя
            loop = asyncio.get_event_loop()
            while True:
                # Простой способ читать stdin в async
                message = await loop.run_in_executor(None, sys.stdin.readline)
                message = message.strip()
                if not message:
                    continue
                if message.lower() in ("/exit", "/quit", "exit"):
                    break
                await websocket.send(message)
            
            receive_task.cancel()
            
    except ConnectionRefusedError:
        print("[!] Не удалось подключиться. Сервер запущен?")
    except Exception as e:
        print(f"[!] Ошибка: {e}")

if __name__ == "__main__":
    nick = sys.argv[1] if len(sys.argv) > 1 else None
    try:
        asyncio.run(chat_client(nick))
    except KeyboardInterrupt:
        print("\n[*] Выход")
