# 反思提示词(Reflection Prompt)

> 用法:实质性会话结束时,把以下内容发给智能体(或写进强制钩子的注入内容)。
> English summary: end-of-session reflection — scan signals by confidence, dedupe
> against existing memory, output a diff proposal; nothing is written without approval.

---

本次会话已结束实质性工作,现在执行反思复盘。按以下步骤进行,不要跳步:

1. 信号扫描:回顾本次交互,列出候选信号并标注置信度——
   - 高(用户的纠正:"不对""应该用X""以后都…")
   - 中(用户的确认:"很好""就这样""正是我要的")
   - 低(反复出现但未被明说的模式)

2. 对照去重:将每条信号与 memory/INDEX.md 现有条目比对,标注:
   - [新增] 全新教训 → 起草新记忆文件
   - [印证] 已有记忆的再次验证 → 对应条目 verified_count +1
   - [冲突] 与已有记忆矛盾 → 不要修改,单独列出请用户裁决

3. 输出提案:以 diff 形式呈现全部拟写入/拟修改内容,等待确认。
   未经确认不得写入任何记忆文件。

4. 如果本次会话没有值得沉淀的信号,明确说"本次无沉淀项"并说明理由,
   不要为了产出而制造伪信号。
