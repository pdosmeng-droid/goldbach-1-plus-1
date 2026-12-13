#!/usr/bin/env python3
"""哥猜 1+1 研究循环：通用轮次运行器。

用法：python3 run_round.py <轮次号>
读取：loop_state.md（累积已验证结论）、上一轮 gpt_raw_output.md
产出：round<N>/gpt_raw_output.md、round<N>/run_record.json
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
)

ROUND_DIRECTIVE = """继续深入研究，不要重复之前的研究计划。

从上一轮结果中选择最有潜力、最具有原创性的未证明引理，将其作为本轮唯一核心目标。

集中推导这个引理，尝试至少三种不同的证明方法，并主动寻找反例。

如果证明失败，精确指出失败发生在哪一个数学不等式或逻辑步骤。

分析能否通过修改定义、引入辅助变量、增加独立约束、改变数学空间或者重新构造函数来消除这个障碍。

不要轻易放弃，也不要虚构证明。

优先取得一个微小但完全正确的数学突破，而不是给出一个宏大但存在漏洞的完整证明。

现在开始实际推导。

---

## 执行层附加要求

1. 本轮**唯一核心目标**已在下方「当前唯一核心目标」中指明，请集中全部篇幅推导它，不要分心重做上一轮已完成的结论。
2. 必须尝试**至少三种**不同的证明方法（例如：直接估计、换元/分段、傅里叶或指数和、图论/超图、线性规划对偶、构造辅助序列等），并对每种方法给出**失败或成功的精确定位**。
3. 主动寻找反例：若某个中间不等式在某些参数下失效，请给出具体数值或构造。
4. 若你得到任何**新的严格引理**，请给出完整证明，并明确列出依赖的已知定理（只允许引用真实存在的经典结果）。
5. 输出结尾请按以下四节组织：
   - 本轮严格证明的部分
   - 尚未证明的关键引理（下一轮的唯一目标）
   - 精确的失败定位（哪一个不等式/逻辑步骤）
   - 下一轮最值得研究的方向
"""


def main() -> int:
    n = int(sys.argv[1])
    rdir = ROOT / f"round{n}"
    rdir.mkdir(parents=True, exist_ok=True)
    state = (ROOT / "loop_state.md").read_text(encoding="utf-8")
    prev = ""
    if n > 1:
        p = ROOT / f"round{n-1}" / "gpt_raw_output.md"
        if p.exists():
            prev = p.read_text(encoding="utf-8")

    user = ROUND_DIRECTIVE + "\n## 循环状态与累积结论\n\n" + state
    if prev:
        user += "\n\n## 上一轮（round%d）你的完整产出\n\n" % (n - 1) + prev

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
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    (rdir / "run_record.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(rec, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
