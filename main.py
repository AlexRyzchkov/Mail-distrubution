import smtplib
import os

from dotenv import load_dotenv


load_dotenv()
login = os.getenv("YANDEX_LOGIN")
password = os.getenv("YANDEX_PASSWORD")
address = os.getenv("EMAIL_ADDRESS")
sender = login
recipient = address
head = "Акции от GreenKraft"
title = f"""From: {sender}
To: {recipient}
Subject: {head}
Content-Type: text/plain; charset="UTF-8";
"""
letter = """
Здравствуйте, #user_name#!
Мы рады предложить вам специальное предложение на нашу продукцию! Мы дарим вам уникальный промокод, который дает скидку 20% на все наши товары.

Промокод: #promo#

Просто введите этот код при оформлении заказа на нашем сайте и получите скидку на любой товар в нашем ассортименте. Но не забудьте, что этот промокод действителен только до #data#.

Не упустите шанс сэкономить на покупке наших товаров! Мы надеемся, что вы найдете что-то, что подойдет именно вам.

С уважением,
Команда #name_team#!
"""
letter = letter.replace("#user_name#!", "Иван")
letter = letter.replace("#promo#", "#PRO20")
letter = letter.replace("#data#", "декабря 2023 года")
letter = letter.replace("#name_team#", "GreenKraft")
full_letter = title + letter
full_letter = full_letter.encode("UTF-8")
server = smtplib.SMTP_SSL('smtp.yandex.ru:465')
server.login(login, password)
server.sendmail(sender, recipient, full_letter)
server.quit()