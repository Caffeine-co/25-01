




def choose_activity(state, profile, now):
    if need_sleep(state, now):
        return create_sleep_activity(now)
    if has_due_intention(state, now):
        return activity_from_intention(state, now)
    if has_scheduled_activity(state, now):
        return get_scheduled_activity(state, now)
    return choose_daily_activity(state, profile, now)

def advance_life(state, now):
    events = []
    # 处理从上一次运行到现在的时间跨度
    while state.timestamp < now:
        # 如果没有正在进行的活动
        if state.activity is None:
            state.activity = choose_activity(state, profile, state.timestamp)
        activity = state.activity
        # 下一次需要处理的活动事件时间
        boundary = next_activity_boundary(state, activity)
        # 当前活动可以推进到的时间点
        target = min(boundary, now)
        # 处理这段时间内的必要变化
        advance_activity(state, activity, target - state.timestamp)
        state.timestamp = target
        # 到达活动事件或结束时间
        if target == boundary:
            event = process_activity_boundary(state, activity)
            events.append(event)
    return events