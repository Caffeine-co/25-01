


async def execute(state, decision, storage):
    results = []
    for action in decision.actions:
        # 检查当前时间、处境、平台权限等
        if not await validate_action(state, action, storage):
            continue
        match action.type:
            case "open_session":
                state.current_session = action.session
            case "close_session":
                state.current_session = None
            case "send_message":
                result = await send_message(action.session, action.content)
                results.append(result)
            case "start_activity":
                result = start_activity(state, action.content)
                results.append(result)
            case "create_intention":
                result = create_intention(state, action.content)
                results.append(result)
    return results