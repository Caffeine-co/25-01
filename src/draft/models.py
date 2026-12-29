from typing import Literal
from pydantic import BaseModel, Field


class Session(BaseModel):
    """一个聊天会话的平台地址。"""
    platform: str
    bot_id: str
    type: Literal["group", "private"]
    id: str

class Message(BaseModel):
    """程序实际接收到的消息。"""
    id: str
    session: Session
    sender_id: str
    sender_name: str
    content: str
    timestamp: float
    mentioned: bool = False

class Activity(BaseModel):
    """角色当前正在进行的活动。"""
    name: str
    purpose: str
    start_time: float
    end_time: float
    interruptible: bool = True

class Intention(BaseModel):
    """尚未完成的个人意图。"""
    id: str
    content: str
    execute_after: float | None = None
    deadline: float | None = None

class CharacterState(BaseModel):
    """角色当前的持久化信息。"""
    # 已经推进到的物理时间
    timestamp: float
    # 下一次计划进行认知或活动检查的时间
    next_wakeup: float
    activity: Activity | None = None
    # 当前处境
    situation: list[str] = Field(default_factory=list)
    # 当前主观状态
    mood: str = ""
    physical: str = ""
    # 尚未完成的意图
    intentions: list[Intention] = Field(default_factory=list)
    # 当前正在关注的聊天会话
    current_session: Session | None = None

class Action(BaseModel):
    type: Literal[
        "open_session",
        "close_session",
        "send_message",
        "start_activity",
        "create_intention"
    ]
    session: Session | None = None
    content: str | None = None


class Decision(BaseModel):
    # 此刻的认知结果摘要
    understanding: str = ""
    # 当前的行为动机
    intention: str = ""
    # 希望执行的行为
    actions: list[Action] = Field(default_factory=list)
    # 对自身主观状态变化的提议
    mood: str | None = None
    # 值得保留的经历或认知
    memory_candidates: list[str] = Field(default_factory=list)