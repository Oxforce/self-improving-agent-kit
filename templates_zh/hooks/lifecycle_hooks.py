"""Lifecycle hooks — framework-agnostic reference implementation.

把关键环节从"自觉"升级为"制度"。两个钩子:
  1. 会话开始:注入"先读记忆"提醒 + 盘点超期状态
  2. 会话结束:实质性会话强制先反思再结束

三处防御,缺一不可:
  - 复杂度阈值:纯闲聊/极短任务不打扰
  - 单次标记:每个会话最多拦一次,避免死循环
  - 故障安全:钩子自身出错必须静默放行,绝不阻塞正常工作

适配说明(本文件是伪代码风格的参考实现,不能直接运行):
  - Claude Code: 映射到 hooks 配置的 SessionStart / Stop 事件,
    以 JSON 输出 additionalContext / decision:block
  - Cursor: 映射到 hooks.json 的对应事件脚本
  - 自研框架: 映射到会话中间件
"""

from datetime import date

MEMORY_DIR = "memory"
REVIEW_FILE = f"{MEMORY_DIR}/.last-review"
REVIEW_INTERVAL_DAYS = 14
SUBSTANTIAL_TOOL_CALLS = 10


def days_since_last_review() -> int:
    with open(REVIEW_FILE, encoding="utf-8") as f:
        last = date.fromisoformat(f.read().strip())
    return (date.today() - last).days


def on_session_start(context):
    """钩子一:会话开始时注入记忆提醒。"""
    try:
        days = days_since_last_review()
        reminder = (
            f"开工前先读 {MEMORY_DIR}/CORE.md 与 {MEMORY_DIR}/INDEX.md。"
            f"距上次记忆盘点已 {days} 天。"
        )
        if days > REVIEW_INTERVAL_DAYS:
            reminder += " 已超期,建议本次会话安排一次盘点。"
        return context.inject(reminder)
    except Exception:
        return context.allow()  # 故障安全:钩子出错必须静默放行


def on_session_end(context):
    """钩子二:会话结束前拦截,强制反思。"""
    try:
        substantial = context.tool_call_count >= SUBSTANTIAL_TOOL_CALLS
        already_done = context.has_marker("reflection_done")
        if substantial and not already_done:
            context.set_marker("reflection_done")  # 每会话最多拦一次
            return context.block(
                "会话结束前请先执行反思复盘"
                "(templates_zh/prompts/reflection.md),完成后方可结束。"
            )
        return context.allow()
    except Exception:
        return context.allow()  # 同上:改进机制绝不能卡死正常工作
