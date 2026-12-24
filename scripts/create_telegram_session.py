"""Run locally once to generate TELEGRAM_SESSION for GitHub Actions.

Install: python -m pip install telethon
Run: python scripts/create_telegram_session.py

Never share the printed session string. Add it only as a private GitHub Actions secret.
"""

from getpass import getpass
from telethon import TelegramClient
from telethon.sessions import StringSession


def main():
    api_id = int(input("Telegram API ID: ").strip())
    api_hash = getpass("Telegram API hash: ").strip()
    with TelegramClient(StringSession(), api_id, api_hash) as client:
        print("\nTELEGRAM_SESSION (copy directly into the GitHub secret):\n")
        print(client.session.save())
        print("\nKeep this value private. Anyone with it may access your Telegram account.")


if __name__ == "__main__":
    main()
