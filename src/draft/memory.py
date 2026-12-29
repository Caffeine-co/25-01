


async def update_memory(
    state,
    perceptions,
    decision,
    results,
    storage
):
    # 保存实际感知到的经历
    await storage.save_experiences(perceptions)
    # 保存实际发生的行为结果
    await storage.save_action_results(results)
    # 处理有事实依据的记忆候选
    await process_memory_candidates(
        perceptions,
        decision.memory_candidates,
        results,
        storage
    )
    # 更新对他人的认知
    await update_relationships(
        perceptions,
        results,
        storage
    )