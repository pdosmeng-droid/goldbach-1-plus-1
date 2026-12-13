#!/usr/bin/env python3
"""哥猜 1+1 研究循环：第二十二轮（注入 Möbius 纤维归约借鉴包）。

本轮注入外部材料「Mobius 纤维归约 · 借鉴包」，该材料：
1. 包含与我们 round17/18 完全相同的常数与负系数族（需诚实处理原创性）
2. 给出筛法路线的「判死结论」（带具体数字）
3. 提供一个已 Lean 验证的代数归约链（Lean 4.36.0）

用法：python3 run_round22.py
"""
from __future__ import annotations
import json, pathlib, sys, time

ROOT = pathlib.Path("/workspace/goldbach-1-plus-1")
RESEARCH = ROOT / "research"
DOCS = ROOT / "docs"
BG = RESEARCH / "background"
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
    "**本轮特别要求**：你将收到一份外部借鉴材料，其中包含与我们此前轮次**完全相同的常数**。"
    "你必须**诚实处理原创性问题**——不得把该材料中已有的结果当作本项目的原创发现。"
    "同时，该材料给出了一个「判死结论」，你必须正面评估它是否适用于我们的路线，"
    "而不是回避或淡化。"
)

ROUND_DIRECTIVE = """继续深入研究，不要重复之前的研究计划。

## 本轮特殊任务：评估 Möbius 纤维归约借鉴包

人类负责人提供了一份外部材料《Möbius 纤维归约 · 借鉴包》。它来自公开的 Goldbach 众包讨论
（GitHub Discussions #8304/#8305），整理时间 2026-12-13。

### 你必须先回答的三个问题

**问题 1（原创性核对，务必诚实）**

该材料包含以下内容，与我们 round17/round18 的发现**数值完全相同**：
- 负系数族 $R(hs)=\\mu(h)\\log s$（条件：$b=hs$ 平方自由、$h>U$、$h$ 的所有真因子 $\\le U$、$P^-(s)>U$）
- 常数 $\\kappa=\\tfrac12\\log^23-\\log\\tfrac32=0.198009372$
- 反例常数 $\\tfrac32\\log\\tfrac32-\\tfrac12\\log^23=0.004723182$
- 密度比 $\\tfrac12\\log^23/\\log(3/2)=1.488351$

**请明确回答**：我们 round17/18 的这些发现是否构成原创？
若不构成，请说明该材料已经把哪些部分做完了，我们还剩下什么。

**问题 2（判死结论是否适用于我们）**

该材料给出如下判词：
> 需要 $\\sum_{b\\le X,\\ P^-(b)>s}\\mu(b)\\cdot\\mathbf1_{N-sb\\text{ 素}}$ 的带符号渐近，
> 主项 $G(X,s)\\approx -X/(u^2\\log s)<0$；**误差须 $o(X/\\log^2X)$**，
> 而筛法的奇偶误差是 $O(X/\\log)$ —— **差一个完整 log，parity barrier**。
>
> 因此 `E_total ≤ M/6` 在现有筛法下不可达。

以及具体数字：
- 二维线性筛逐对 $\\lambda=16.2\\sim41.1$，闭合只需 $\\lambda\\le1.166$，差 14–35 倍
- $\\lambda\\approx2$（奇偶因子，不可去）$\\times2.66$（筛深被压到 $X^{0.376}$）$\\times4.61$（第二线性形式活在 $\\log N$ 尺度）
- 绝对常数路线可证明地不可能：`hlayer/(M_max/6) ≈ 1.21 > 1`

**请正面评估**：
1. 这个判死结论是否适用于我们当前的路线（round1–21）？
2. 我们 round21 的障碍（即使 (20.1) 延伸到 $X^{2/3-\\varepsilon}$ 仍漏掉 $Y/\\log X$ 量级贡献）是否就是这个 parity barrier 的另一种表述？
3. 若判死成立，我们还剩下哪些**不被该判词覆盖**的方向？

**问题 3（该材料的可借鉴内容）**

该材料提供：
- 已 Lean 验证的代数归约链（8+6+10 条引理，Lean 4.36.0，三公理，0 sorry）
- 一个被抓住的错误及其反例：$N-p=11^3\\cdot13\\cdot17=294151$（$p=294157,N=588308$），
  $\\Omega=5$、$\\mu=0$、不平方自由，且可由 Bertrand 构造任意大
- 数值锚点：实测 `LHS/M` 最大仅 0.0042（额度 1/6≈0.1667）；无符号 `band/M` 最高 0.3803

**请评估**：
1. 该代数归约链能否与我们 round1 的精确覆盖恒等式结合？
2. 它能否提供我们缺失的「新负贡献来源」或「有符号条件平均」？
3. 该反例（$\\Omega$ 奇但 $\\mu=0$）对我们 round17 的负系数族有何影响？

### 硬性要求

1. **不得回避判死结论**。若你认为我们的路线确实已被判死，请直接说明，并给出精确理由。
2. **不得把材料中已有的结果当作原创**。
3. 若你认为判死结论**不适用**于我们，必须给出严格理由，指出该判词依赖的哪个前提我们不满足。
4. 无论结论如何，必须尝试**至少三种**具体的技术方案。

### 输出结尾必须包含

- 我对借鉴包的理解（准确复述，含原创性核对）
- 判死结论对我们路线的适用性评估（明确是/否/部分）
- 本轮严格证明的部分
- 尚未证明的关键引理（下一轮的唯一目标）
- 精确的失败定位
- 下一轮最值得研究的方向
- **诚实评估**：我们是否应该继续当前路线，还是转向
"""


def main() -> int:
    n = 22
    rdir = RESEARCH / f"round{n}"
    rdir.mkdir(parents=True, exist_ok=True)

    parts = [ROUND_DIRECTIVE]
    parts.append("\n\n## 借鉴包全文（Möbius 纤维归约）\n\n" +
                 (BG / "mobius_fibre_reduction.md").read_text(encoding="utf-8"))
    parts.append("\n\n## 证明依赖图（ProofGraph.md）\n\n" +
                 (DOCS / "ProofGraph.md").read_text(encoding="utf-8"))
    parts.append("\n\n## 当前核心瓶颈（Frontier.md）\n\n" +
                 (DOCS / "Frontier.md").read_text(encoding="utf-8"))
    parts.append("\n\n## 下一轮任务（NextTask.md）\n\n" +
                 (DOCS / "NextTask.md").read_text(encoding="utf-8"))
    parts.append("\n\n## 反例与失败路线（Counterexamples.md）\n\n" +
                 (DOCS / "Counterexamples.md").read_text(encoding="utf-8"))
    prev = RESEARCH / "round21" / "gpt_raw_output.md"
    if prev.exists():
        parts.append("\n\n## 上一轮（round21）你的完整产出\n\n" +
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
        "runner": "run_round22.py（注入 Möbius 纤维归约借鉴包）",
        "special": "评估外部借鉴包 + 原创性核对 + 判死结论适用性",
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    (rdir / "run_record.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(rec, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
