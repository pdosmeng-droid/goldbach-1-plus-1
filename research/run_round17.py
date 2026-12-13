#!/usr/bin/env python3
"""哥猜 1+1 研究循环：第十七轮（引入算术张量几何）。

本轮在常规循环状态之外，额外注入「算术张量几何」概念材料，
要求 GPT 先理解该理论，再判断它能否为当前障碍提供
（a）新的负贡献来源，或（b）新的模数处理方式。

用法：python3 run_round17.py
"""
from __future__ import annotations
import json, pathlib, sys, time

ROOT = pathlib.Path("/workspace/goldbach-1-plus-1/research")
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
    "**本轮特别要求**：你将接触一套外部的、尚未被数学界完全消化的新理论（算术张量几何）。"
    "你必须先**严格区分**该理论中已证明的定理与你的类比猜测；"
    "**绝对禁止**只靠名词替换把张量几何套到筛法上——那不构成数学进展。"
    "若你认为这套理论确实无法用于当前障碍，请直接说明并给出精确理由，这比强行类比有价值得多。"
)

ROUND_DIRECTIVE = """继续深入研究，不要重复之前的研究计划。

## 本轮特殊任务：引入算术张量几何

人类负责人要求你了解「算术张量几何」（Arithmetic Tensor Geometry）这一新概念，
并判断它能否为当前障碍提供突破。材料见下方「算术张量几何概念材料」。

### 你必须先回答的问题（理解阶段）

1. 用你自己的话准确复述该理论的核心对象与主定理：
   - 放置张量、谱点、价格（price）的定义与三条代数性质
   - 共享标签公式 $H(\\Delta_S(q))=W(S)\\log_2q$ 中平均宽度 $W(S)$ 的含义
   - 谱平坦的存在性定理
   - 算术张量几何主界（$nw-o(n)$ 型）与两类误差（欧氏 + $2^q$ 整除）
   - 阿代尔比较定理 A.1 的两个不等式
2. 明确指出：哪些是论文中已证明的定理，哪些只是本项目材料中标注的「待检验类比」。

### 然后回答核心问题（突破阶段）

当前障碍（round16 已精确定位）：
- **模数障碍**：二阶矩路线需合并模数 $ar_1r_2d$，指数达 $0.4425$，超过 Bombieri–Vinogradov 可用的平方根指数 $1/3$。
- **负贡献障碍**：现有负组 $\\mathcal B_-$ 的常数比 $\\log(111/110)\\approx0.00905$，远小于宽正组所需的 $\\log(5/4)\\approx0.22314$（差 24.7 倍）；且负组不能重复使用。
- **有符号平均障碍**（round9 指出）：需要控制 $\\sum\\eta(q_1,q_2)E(q_1,q_2)$ 而非 $\\sum|\\eta E|$。

请分别检验：

**(A) 能否提供新的负贡献来源？**
- 张量价格的「限制单调性」是否对应某种"加约束不增加成本"的机制？
- 共享标签的增量界（命题 5.2）能否用来构造 round13–16 之外的负项？
- 阿代尔比较的 $\\sum_vn_v\\mathbb E[P_v-H]\\ge0$ 是**有符号加权平均**，这是否正是 round9 所需的机制？

**(B) 能否提供新的模数处理方式？**
- 把不同模数/尺度视为平面上的点，用全局几何泛函替代逐模数的 BV 误差预算，是否可行？
- 两类误差中的 **$2^q$ 整除约束**是否提供当前筛法论证中不存在的新信息？
- 若可行，必须明确给出：点是什么、共享指标是什么、价格对应什么、以及为什么这不违反 BV 的平方根障碍。

### 硬性要求

1. **禁止名词替换式类比**。若你说"价格 = 覆盖成本"，必须给出严格定义并证明它保留了质数问题的关键信息（round5 的教训：人为凑出的模型不能代替真实质数行）。
2. 若你认为 ATG **确实无法**用于当前障碍，请直接给出精确的数学理由，并说明它缺少什么。
3. 无论结论如何，都必须尝试**至少三种**具体的技术方案，并对每种给出精确的失败或成功定位。
4. 若你得到任何**新的严格引理**，给出完整证明并明确列出依赖的已知定理。
5. 若你引用 ATG 论文中的结论，必须注明它在该论文中的地位（已证明 / 非正式表述 / 材料中的类比）。

### 输出结尾必须包含

- 我对算术张量几何的理解（准确复述）
- 本轮严格证明的部分
- 尚未证明的关键引理（下一轮的唯一目标）
- 精确的失败定位（哪一个不等式 / 逻辑步骤）
- 下一轮最值得研究的方向
- **对 ATG 适用性的诚实评估**：它是否真的有用，还是仅为表面类比
"""

def main() -> int:
    n = 17
    rdir = ROOT / f"round{n}"
    rdir.mkdir(parents=True, exist_ok=True)
    state = (ROOT / "loop_state.md").read_text(encoding="utf-8")
    atg = (ROOT / "background" / "arithmetic_tensor_geometry.md").read_text(encoding="utf-8")
    prev = (ROOT / "round16" / "gpt_raw_output.md").read_text(encoding="utf-8")

    user = (
        ROUND_DIRECTIVE
        + "\n\n## 算术张量几何概念材料\n\n" + atg
        + "\n\n## 循环状态与累积结论\n\n" + state
        + "\n\n## 上一轮（round16）你的完整产出\n\n" + prev
    )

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
        "special": "引入算术张量几何（Arithmetic Tensor Geometry）",
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    (rdir / "run_record.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(rec, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
