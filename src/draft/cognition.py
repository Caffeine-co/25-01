


async def think(state, perceptions, storage):
    # 加载人格及基础设定
    profile = await storage.load_profile()
    # 检索当前认知活动需要的记忆
    memories = await retrieve_memories(state, perceptions)
    # 检索相关的原作知识
    knowledge = await retrieve_knowledge(perceptions)
    # 组织当前认知活动的上下文
    context = {
        "profile": profile,
        "time": state.timestamp,
        "activity": state.activity,
        "situation": state.situation,
        "mood": state.mood,
        "physical": state.physical,
        "intentions": state.intentions,
        "perceptions": perceptions,
        "memories": memories,
        "knowledge": knowledge
    }
    # 调用 LLM 并校验结构化输出
    result = await llm_request(context, response_model=Decision)
    return result