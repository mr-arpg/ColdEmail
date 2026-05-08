import os
import smtplib
import csv
from email.message import EmailMessage

from dotenv import load_dotenv

load_dotenv()

MEU_EMAIL = os.getenv("SMTP_EMAIL", "").strip()
MINHA_PASSWORD = os.getenv("SMTP_PASSWORD", "").strip()

if not MEU_EMAIL or not MINHA_PASSWORD:
    raise SystemExit(
        "Define SMTP_EMAIL e SMTP_PASSWORD no ficheiro .env (copia .env.example para .env)."
    )



def enviar_email_teste():
    # Ligar ao servidor 
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(MEU_EMAIL, MINHA_PASSWORD)

        # Ler apenas a primeira linha do ficheiro CSV (teste)
        with open("lista.csv", "r", encoding="utf-8") as ficheiro:
            leitor = csv.DictReader(ficheiro, delimiter=";")
            primeira_linha = next(leitor, None)

        if not primeira_linha:
            print("O ficheiro lista.csv está vazio.")
            return

        email_destino = primeira_linha.get("Email", "").strip()
        print(f"DEBUG email_destino: '{primeira_linha}'")  # ver o que está a ler
        if not email_destino or email_destino.lower() == "nan":
            print("A primeira linha não tem um email válido.")
            return

        nome = primeira_linha.get("First Name", "").strip()
        loja = primeira_linha.get("Store Name", "").strip()

        # Criar a mensagem
        msg = EmailMessage()
        msg["Subject"] = f"VSTs on a pedalboard??!? yes really..!!"
        msg["From"] = "Armando Gonçalves"
        msg["To"] = email_destino

        # O corpo do email
        corpo = f"""{nome},

I’m an audio hardware engineer/musician building a "Lego-style" modular pedalboard. Not trying to sell you anything, I just want your expert feedback (1 minute of your time, 'YES/NO' answer) on this prototype you may find interesting.

The core is an x86 Main Board that runs PC/Mac VSTs plugins natively with ultra-low latency. Players physically snap on magnetic modules (footswitch, expression pedal, etc.) to build their custom board. No complicated routing, just plug-and-play.

We are preparing for a Kickstarter launch. I assume you lead the gear selection at {loja}, so I wanted to get your brutally honest opinion:

Does this sound like a product your customers would actually buy, or are we crazy?

I’m also open to any other feedback you have.

Best,
Armando
"""
        msg.set_content(corpo)

        # Enviar apenas 1 email (linha 1)
        print(f"A enviar TESTE para: {nome} ({email_destino})...")
        smtp.send_message(msg)

    print("Email de teste enviado com sucesso.")


if __name__ == "__main__":
    enviar_email_teste()
