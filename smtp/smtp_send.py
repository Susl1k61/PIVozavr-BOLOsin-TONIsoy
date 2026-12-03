#!/usr/bin/env python3
"""
Скрипт отправки письма через SMTP с вложением.
Поддерживает: текст, HTML, файл-вложение.

ВАЖНО: 
- Для Gmail нужно включить "Небезопасные приложения" или лучше создать
  пароль приложения (App Password) в настройках аккаунта Google.
- Замените EMAIL_FROM, EMAIL_PASSWORD, EMAIL_TO на свои данные.
"""

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os

# ============ НАСТРОЙКИ (замени на свои) ============
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587                    # TLS
EMAIL_FROM = "your_email@gmail.com"
EMAIL_PASSWORD = "your_app_password"   # пароль приложения, не обычный пароль!
EMAIL_TO = "recipient@example.com"
# ===================================================

def send_email_with_attachment():
    # Создаём multipart-сообщение
    msg = MIMEMultipart("alternative")
    msg["From"] = EMAIL_FROM
    msg["To"] = EMAIL_TO
    msg["Subject"] = "Тестовое письмо из Python (SMTP) с вложением"
    
    # Текстовая часть
    text_part = MIMEText(
        "Привет!\n\nЭто обычная текстовая версия письма.\n"
        "Отправлено скриптом на сокетах/SMTP.\n",
        "plain", "utf-8"
    )
    
    # HTML-часть
    html_content = """
    <html>
      <body>
        <h2 style="color: #2c3e50;">Привет!</h2>
        <p>Это <b>HTML</b>-версия письма.</p>
        <p>Отправлено из учебного скрипта по SMTP.</p>
        <ul>
          <li>Текст</li>
          <li>HTML</li>
          <li>Вложение</li>
        </ul>
      </body>
    </html>
    """
    html_part = MIMEText(html_content, "html", "utf-8")
    
    msg.attach(text_part)
    msg.attach(html_part)
    
    # Создаём тестовый файл для вложения (если его нет)
    attachment_name = "attachment.txt"
    if not os.path.exists(attachment_name):
        with open(attachment_name, "w", encoding="utf-8") as f:
            f.write("Это содержимое вложенного файла.\nСделано для лабораторной работы.\n")
    
    # Прикрепляем файл
    with open(attachment_name, "rb") as f:
        part = MIMEBase("application", "octet-stream")
        part.set_payload(f.read())
        encoders.encode_base64(part)
        part.add_header(
            "Content-Disposition",
            f"attachment; filename= {attachment_name}"
        )
        msg.attach(part)
    
    print(f"[*] Подключаюсь к {SMTP_SERVER}:{SMTP_PORT}...")
    
    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT, timeout=20)
        server.ehlo()
        server.starttls()
        server.ehlo()
        
        print("[*] Авторизация...")
        server.login(EMAIL_FROM, EMAIL_PASSWORD)
        
        print(f"[*] Отправляю письмо на {EMAIL_TO}...")
        server.send_message(msg)
        print("[+] Письмо успешно отправлено!")
        
        server.quit()
        print("[*] Соединение закрыто")
        
    except smtplib.SMTPAuthenticationError:
        print("[!] Ошибка авторизации. Проверь email и пароль приложения.")
    except Exception as e:
        print(f"[!] Ошибка: {e}")

if __name__ == "__main__":
    # Проверка, что пользователь заменил данные
    if "your_email" in EMAIL_FROM or "your_app_password" in EMAIL_PASSWORD:
        print("=" * 60)
        print("ВНИМАНИЕ: Замени EMAIL_FROM, EMAIL_PASSWORD и EMAIL_TO")
        print("на реальные данные перед запуском!")
        print("Для Gmail создай пароль приложения:")
        print("  https://myaccount.google.com/apppasswords")
        print("=" * 60)
    else:
        send_email_with_attachment()
