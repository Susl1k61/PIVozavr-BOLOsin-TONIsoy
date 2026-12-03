#!/usr/bin/env python3
# Простой FTP-клиент: подключается к публичному серверу, авторизуется и скачивает текстовый файл

from ftplib import FTP
import os

# Публичный тестовый FTP-сервер
FTP_HOST = "test.rebex.net"
FTP_USER = "demo"
FTP_PASS = "password"
REMOTE_FILE = "readme.txt"   # известный файл на этом сервере
LOCAL_FILE = "downloaded_readme.txt"

def main():
    print(f"[*] Подключаюсь к FTP-серверу {FTP_HOST}...")
    
    try:
        ftp = FTP(FTP_HOST, timeout=15)
        print(f"[+] Подключился. Приветствие: {ftp.getwelcome()}")
        
        print(f"[*] Авторизация как {FTP_USER}...")
        ftp.login(user=FTP_USER, passwd=FTP_PASS)
        print("[+] Авторизация успешна")
        
        print("[*] Содержимое текущей директории:")
        ftp.retrlines("LIST")
        
        print(f"\n[*] Скачиваю файл {REMOTE_FILE}...")
        with open(LOCAL_FILE, "wb") as f:
            ftp.retrbinary(f"RETR {REMOTE_FILE}", f.write)
        
        print(f"[+] Файл сохранён как {LOCAL_FILE}")
        
        # Показываем содержимое
        print("\n========== СОДЕРЖИМОЕ ФАЙЛА ==========")
        with open(LOCAL_FILE, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
            print(content[:1500])
            if len(content) > 1500:
                print(f"\n... (ещё {len(content)-1500} символов)")
        
        ftp.quit()
        print("\n[*] Соединение закрыто")
        
    except Exception as e:
        print(f"[!] Ошибка: {e}")

if __name__ == "__main__":
    main()
