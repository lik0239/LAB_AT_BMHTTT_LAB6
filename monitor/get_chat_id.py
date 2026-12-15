import asyncio
from getpass import getpass
from telegram import Bot
from telegram.error import Conflict, InvalidToken, NetworkError, TelegramError, TimedOut


async def main():
    token = getpass("Bot token (hidden): ").strip()
    if not token:
        print("[LOI] Token rong.")
        return

    bot = Bot(token=token)
    try:
        me = await bot.get_me()
        print("Bot username:", me.username)
        updates = await bot.get_updates(timeout=10)
    except InvalidToken:
        print("[LOI] Token sai")
        return
    except Conflict:
        print("Conflict: Tat phien doc cap nhat khac.")
        return
    except (NetworkError, TimedOut) as err:
        print(type(err).__name__)
        return
    except TelegramError as err:
        print(type(err).__name__)
        return

    found = False
    for upd in updates:
        msg = upd.message or upd.edited_message
        if msg and msg.text and (msg.text.startswith("/start") or msg.text.startswith("/id")):
            print(f"Type: {msg.chat.type} | Chat ID: {msg.chat.id}")
            found = True
    if not found:
        print("Chua thay /start")


if __name__ == "__main__":
    asyncio.run(main())
