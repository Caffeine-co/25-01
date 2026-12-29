




async def perceive(state, storage, events, now):
    perceptions = []
    # 首先感知自身生活中发生的事情
    perceptions.extend(events)
    # 判断当前活动是否允许关注社交信息
    if not can_access_chat(state, now):
        return perceptions
    # 获取能够被角色注意到的通知
    notifications = await storage.get_notifications()
    perceptions.extend(
        filter_notifications(state, notifications)
    )
    # 如果当前正在浏览某个会话
    if state.current_session is not None:
        messages = await storage.get_unread_messages(
            state.current_session
        )
        perceptions.extend(messages)
    return perceptions