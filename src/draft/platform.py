from nonebot import get_adapter
from nonebot.adapters.onebot.v11 import Adapter
from .models import Session


async def send_message(session: Session, content: str):
    if session.platform == "onebot.v11":
        adapter = get_adapter(Adapter)
        bot = adapter.bots.get(session.bot_id)
        if bot is None:
            raise ConnectionError("Bot is offline")
        if session.type == "group":
            return await bot.send_group_msg(
                group_id=int(session.id),
                message=content,
                auto_escape=True
            )
        elif session.type == "private":
            return await bot.send_private_msg(
                user_id=int(session.id),
                message=content,
                auto_escape=True
            )
    raise ValueError("Unsupported session")