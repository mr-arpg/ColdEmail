import os
import smtplib
import csv
import time
import re
from email.message import EmailMessage

from dotenv import load_dotenv

load_dotenv()

MEU_EMAIL = os.getenv("SMTP_EMAIL", "").strip()
MINHA_PASSWORD = os.getenv("SMTP_PASSWORD", "").strip()

if not MEU_EMAIL or not MINHA_PASSWORD:
    raise SystemExit(
        "Define SMTP_EMAIL e SMTP_PASSWORD no ficheiro .env (copia .env.example para .env)."
    )

EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def enviar_emails():
    # Ligar ao servidor do Gmail (porta 465 com SSL)
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(MEU_EMAIL, MINHA_PASSWORD)
        
        # Ler o teu ficheiro CSV
        enviados = 0
        falhados = 0
        with open("lista.csv", "r", encoding="utf-8") as ficheiro:
            leitor = csv.DictReader(ficheiro, delimiter=";")

            for linha in leitor:
                email_destino = linha.get("Email", "").strip()

                # Ignorar os que não têm email ('nan' ou vazios)
                if not email_destino or email_destino.lower() == "nan":
                    continue
                if not EMAIL_REGEX.match(email_destino):
                    print(f"[SKIP] Email invalido: {email_destino}")
                    continue

                nome = linha.get("First Name", "").strip()
                loja = linha.get("Store Name", "").strip()

                # Criar a mensagem
                msg = EmailMessage()
                msg["Subject"] = f"VSTs on a pedalboard??!? yEs really..!!"
                # Keep sender header ASCII-only to avoid SMTPUTF8 delivery issues.
                msg["From"] = f"Armando Goncalves <{MEU_EMAIL}>"
                msg["To"] = email_destino

                corpo = f"""{nome},

I’m an audio hardware engineer/musician from Portugal building a "Lego-style" modular pedalboard. Not trying to sell you anything, I just want your expert feedback (1 minute of your time, 'YES/NO' answer) on this prototype you may find interesting.

The core is an x86 Main Board that runs PC/Mac VSTs plugins natively with ultra-low latency. Players physically snap on magnetic modules (footswitch, expression pedal, etc.) to build their custom board. No complicated routing, just plug-and-play.

We are preparing for a Kickstarter launch. I assume you are involved with the gear selection at {loja}, so I wanted to get your brutally honest opinion:

Does this sound like a product your customers would actually buy, or are we crazy?

I’m also open to any other feedback you have.

Best,
Armando
"""
                msg.set_content(corpo)
                
                # Enviar
                print(f"A enviar para: {nome} ({email_destino})...")
                try:
                    smtp.send_message(msg)
                    print(f"[OK] Entregue a {email_destino}")
                    enviados += 1
                except smtplib.SMTPException as e:
                    print(f"[ERRO] Falhou {email_destino}: {e}")
                    falhados += 1
                    continue
                
                # Pausa de 3 segundos para o Gmail não achar que és um bot de spam
                time.sleep(3)
                
    print(f"Disparo concluído. Enviados: {enviados} | Falhados: {falhados}")

if __name__ == '__main__':
    enviar_emails()