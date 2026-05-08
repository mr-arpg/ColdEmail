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
SMTPUTF8_RETRY_EMAILS = {
    "derek@peachguitars.com",
    "cpucher@guitarcenter.com",
    "frank@loopersparadise.de",
    "walter@station-music.de",
    "kristoffer@effektpedaler.dk",
    "john.priest@peachguitars.com",
    "m.sauer@musicstore.de",
    "jgrabowski@sweetwater.com",
}


def enviar_retry_smtputf8():
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(MEU_EMAIL, MINHA_PASSWORD)

        enviados = 0
        falhados = 0
        fora_da_lista = 0

        with open("lista.csv", "r", encoding="utf-8") as ficheiro:
            leitor = csv.DictReader(ficheiro, delimiter=";")

            for linha in leitor:
                email_destino = linha.get("Email", "").strip().lower()

                if not email_destino or email_destino == "nan":
                    continue
                if not EMAIL_REGEX.match(email_destino):
                    print(f"[SKIP] Email invalido: {email_destino}")
                    continue
                if email_destino not in SMTPUTF8_RETRY_EMAILS:
                    fora_da_lista += 1
                    continue

                nome = linha.get("First Name", "").strip()
                loja = linha.get("Store Name", "").strip()

                msg = EmailMessage()
                msg["Subject"] = "VSTs on a pedalboard??!? yEs really..!!"
                msg["From"] = f"Armando Goncalves <{MEU_EMAIL}>"
                msg["To"] = email_destino

                corpo = f"""{nome},

I’m an audio hardware engineer/musician from Portugal building a "Lego-style" modular pedalboard. Not trying to sell you anything, I just want your expert feedback (1 minute of your time, 'YES/NO' answer) on this prototype you may find interesting.

The core is an x86 Main Board that runs PC/Mac VSTs plugins natively with ultra-low latency. Players physically snap on magnetic modules (footswitch, expression pedal, etc.) to build their custom board. No complicated routing, just plug-and-play.

We are preparing for a Kickstarter launch. I assume you lead the gear selection at {loja}, so I wanted to get your brutally honest opinion:

Does this sound like a product your customers would actually buy, or are we crazy?

I’m also open to any other feedback you have.

Best,
Armando
"""
                msg.set_content(corpo)

                print(f"A enviar retry SMTPUTF8 para: {nome} ({email_destino})...")
                try:
                    smtp.send_message(msg)
                    print(f"[OK] Entregue a {email_destino}")
                    enviados += 1
                except smtplib.SMTPException as e:
                    print(f"[ERRO] Falhou {email_destino}: {e}")
                    falhados += 1
                    continue

                time.sleep(3)

    print(
        f"Retry SMTPUTF8 concluído. Enviados: {enviados} | Falhados: {falhados} | Fora da lista: {fora_da_lista}"
    )


if __name__ == "__main__":
    enviar_retry_smtputf8()
