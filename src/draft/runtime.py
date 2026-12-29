import asyncio
import time
from contextlib import suppress
from .storage import Storage
from .life import advance_life, schedule_next_wakeup
from .perception import perceive
from .cognition import think, should_think
from .action import execute
from .memory import update_memory


class Runtime:
    def __init__(self, storage: Storage):
        self.storage = storage
        self.state = None
        self.task = None
        # 用于外部事件唤醒主循环
        self.wakeup = asyncio.Event()

    async def start(self) -> None:
        self.state = await self.storage.load_state()
        self.task = asyncio.create_task(
            self.run()
        )

    async def stop(self) -> None:
        if self.task is not None:
            self.task.cancel()
            with suppress(asyncio.CancelledError):
                await self.task

    def notify(self) -> None:
        self.wakeup.set()

    async def run(self) -> None:
        while True:
            # 在处理前清除唤醒信号，
            # 处理期间收到的新信号仍会保留
            self.wakeup.clear()
            await self.step()
            # 距离下一次计划运行还有多久
            delay = max(0, self.state.next_wakeup - time.time())
            try:
                # 新事件或者到达计划时间，
                # 任一条件成立即可继续运行
                await asyncio.wait_for(self.wakeup.wait(), timeout=delay)
            except asyncio.TimeoutError:
                pass

    async def step(self) -> None:
        now = time.time()
        # 1. 推进角色的生活活动和处境
        events = advance_life(self.state, now)
        # 2. 获取角色实际感知到的信息
        perceptions = await perceive(
            self.state,
            self.storage,
            events,
            now
        )
        # 3. 判断是否需要进行认知活动
        if should_think(self.state, perceptions):
            # 4. 产生角色的决策
            decision = await think(
                self.state,
                perceptions,
                self.storage
            )
            # 5. 执行角色的行为
            results = await execute(
                self.state,
                decision,
                self.storage
            )
            # 6. 处理经历及记忆
            await update_memory(
                self.state,
                perceptions,
                decision,
                results,
                self.storage
            )
        # 7. 确定下一次主动运行时间
        schedule_next_wakeup(self.state)
        # 8. 持久化角色信息
        await self.storage.save_state(self.state)