#!/usr/bin/env python3
"""哥猜 1+1 研究循环：外层调度版运行器（按外层指令第四节流程）。

与 run_round.py 的区别：
- 读取 docs/ 下的持久化文件（ProofGraph / Frontier / VerifiedResults /
  Counterexamples / Conjectures / Literature / NextTask），而非仅 loop_state.md
- 注入执行层独立审查发现（重复计数风险、C4 检查等）作为硬性约束
- 明确要求区分证明状态标签

用法：python3 run_round_sched.py <轮次号>
"""
from __future__ import annotations
import json, pathlib, sys, time

ROOT = pathlib.Path("/workspace/goldbach-1-plus-1")
RESEARCH = ROOT / "research"
DOCS = ROOT / "docs"
sys.path.insert(0, "/workspace/goldbach-solver")
sys.path.insert(0, "/workspace")
sys.path.insert(0, "/workspace/tcars/service")

SYSTEM = (
    "你是一名具备顶尖数学研究能力的人工智能研究员，正在执行一个多轮研究循环。"
    "你的唯一目标是尝试证明哥德巴赫猜想，但**绝不虚构证明**。"
    "严格遵守以下原则："
    "不得把哥德巴赫猜想、黎曼猜想、广义黎曼猜想或其他未证明命题当作已知定理；"
    "不得把质数视为相互独立的随机变量；不得把数值实验当作无限范围的证明；"
    "不得忽略误差项、常数、适用范围与量词；不得编造论文、定理、引理或引用；"
    "必须明确区分「已知定理 / 严格证明的新结论 / 实验规律 / 未证明猜想」；"
    "不得掩盖尚未解决的关键步骤；没有实际执行的形式化验证不得声称已通过验证。"
    "输出使用 Markdown，数学公式用 LaTeX（$...$ 或 $$...$$）。"
    "凡你写的 Python 实验代码须完整可运行（放在代码块中），执行层会在本机实际运行；"
    "你不得声称自己已运行过，引用数值结果须标注为「待执行层验证的预期」。"
    "**本轮特别要求**：你必须先阅读下方「证明依赖图」与「硬性约束」，"
    "不得重复已排除的路线；每个新结论必须标注证明状态"
    "（LEAN_VERIFIED / PAPER_PROOF / CONDITIONAL / CONJECTURE / NUMERIC_ONLY）。"
)

ROUND_DIRECTIVE = """继续深入研究，不要重复之前的研究计划。

## 本轮唯一目标

见下方「下一轮可直接恢复的研究任务」中的第三节。**只研究那一个目标。**

## 必须遵守的硬性约束

见下方「硬性约束」。违反任何一条的推导一律无效。

## 必须主动进行的反方审查

每得到一个关键数学引理，立即切换为严格反方审稿人，尝试推翻它。重点检查：
- 隐含假设与量词错误
- 循环论证
- **重复计数**（执行层已发现 round13 的 E_2 ⊂ round17 族 D 的 k=2 情形）
- 无限求和与极限交换
- 渐近估计的一致性
- 误差项是否被不当忽略
- 是否把原始难题隐藏到新定义中

发现错误时保留反例，撤销错误结论并修正路线。

## 奇偶性障碍检查

不得因为找到大量负系数、改善权重或获得局部密度优势，就宣布突破奇偶性障碍。
若声称任何进展，必须明确回答：
- 获得了传统筛法缺乏的什么信息？
- 为什么这些信息能区分质数与某些合数？
- 经典奇偶性反例是否仍然适用？
- 新结论如何严格推进最终猜想？

## 输出格式

必须包含以下九节：

1. 本轮实际研究的问题
2. 新发现的数学结论及精确前提（含证明状态标签）
3. 可以形式化的完整数学命题
4. 自然语言证明或详细推导
5. 对应的 Lean 代码或具体形式化任务
6. 主动发现的漏洞与反例
7. 与已有数学文献的关系
8. 对最终研究目标的实际贡献
9. 下一轮最值得探索的具体问题

**明确区分**：已严格证明 / 尚未形式化的证明 / 依赖额外假设的条件性结果 /
仅有数值实验支持的猜想 / 已被反例推翻的结果。

不要为了表现出进展而制造无实际价值的新定理。
你的任务是发现真实的数学知识，而不是迎合研究目标。
"""


def main() -> int:
    n = int(sys.argv[1])
    rdir = RESEARCH / f"round{n}"
    rdir.mkdir(parents=True, exist_ok=True)

    parts = [ROUND_DIRECTIVE]

    # 1. 证明依赖图
    parts.append("\n\n## 证明依赖图（ProofGraph.md）\n\n" +
                 (DOCS / "ProofGraph.md").read_text(encoding="utf-8"))
    # 2. 当前瓶颈
    parts.append("\n\n## 当前核心瓶颈（Frontier.md）\n\n" +
                 (DOCS / "Frontier.md").read_text(encoding="utf-8"))
    # 3. 下一轮任务（含精确符号定义与硬性约束）
    parts.append("\n\n## 下一轮可直接恢复的研究任务（NextTask.md）\n\n" +
                 (DOCS / "NextTask.md").read_text(encoding="utf-8"))
    # 4. 反例与已排除路线
    parts.append("\n\n## 反例与失败路线（Counterexamples.md）\n\n" +
                 (DOCS / "Counterexamples.md").read_text(encoding="utf-8"))
    # 5. 待证猜想
    parts.append("\n\n## 待证明猜想（Conjectures.md）\n\n" +
                 (DOCS / "Conjectures.md").read_text(encoding="utf-8"))
    # 6. 文献与原创性
    parts.append("\n\n## 文献来源与原创性对比（Literature.md）\n\n" +
                 (DOCS / "Literature.md").read_text(encoding="utf-8"))
    # 7. 上一轮产出
    prev = RESEARCH / f"round{n-1}" / "gpt_raw_output.md"
    if prev.exists():
        parts.append(f"\n\n## 上一轮（round{n-1}）你的完整产出\n\n" +
                     prev.read_text(encoding="utf-8"))

    user = "".join(parts)

    import adapters
    t0 = time.time()
    reply = adapters.CALLERS["gpt"](
        [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}],
        timeout=5400,
    )
    elapsed = round(time.time() - t0, 1)
    out = rdir / "gpt_raw_output.md"
    out.write_text(reply.text, encoding="utf-8")
    rec = {
        "round": n, "channel": "gpt", "model": reply.model, "effort": adapters.EFFORT,
        "elapsed_sec": elapsed, "ttfb_sec": reply.ttfb, "attempts": reply.attempts,
        "status": reply.status, "usage": reply.usage, "chars": len(reply.text),
        "prompt_chars": len(user), "output_path": str(out),
        "runner": "run_round_sched.py（外层调度版，注入 docs/ 持久化文件）",
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    (rdir / "run_record.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(rec, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
