from nonebot import get_driver, on_message
from nonebot.adapters.onebot.v11 import Bot, MessageEvent

from .runtime import Runtime
from .platform import parse_message
from .storage import Storage


driver = get_driver()

storage = Storage()
runtime = Runtime(storage)

message_matcher = on_message(priority=1, block=False)


@driver.on_startup
async def startup() -> None:
    await storage.initialize()
    await runtime.start()


@driver.on_shutdown
async def shutdown() -> None:
    await runtime.stop()
    await storage.close()


@message_matcher.handle()
async def receive_message(bot: Bot, event: MessageEvent) -> None:
    # 不重复处理角色自己发送的消息
    if event.user_id == event.self_id:
        return
    # 转换成项目内部统一的消息结构
    message = parse_message(bot, event)
    # 检查会话是否在允许处理的范围内
    if not await storage.session_allowed(message.session):
        return
    # 保存真实发生的消息
    await storage.save_message(message)
    # 通知角色外部有新的事件
    runtime.notify()