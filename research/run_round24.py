#!/usr/bin/env python3
"""哥猜 1+1 研究循环：第二十四轮（评估 OpenAI Family 007 对奇偶性障碍的作用）。

背景：用户要求评估 OpenAI Math Release 中是否有内容可帮助突破奇偶性障碍。
执行层检索发现 Family 007「Ordinary two-point correlations of multiplicative functions」
证明了 Liouville 两点相关的对数幂节省——这正是奇偶性障碍所需的「带符号渐近」类型。

用法：python3 run_round24.py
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
    "**本轮特别要求**：你将评估一份外部材料是否可用于突破奇偶性障碍。"
    "你必须**严格区分**该材料已证明的定理与你的类比猜测；"
    "**绝对禁止**只靠名词替换把外部结果套到我们的问题上。"
    "若你认为该材料确实无法用于我们的目标，请直接说明并给出精确理由。"
)

ROUND_DIRECTIVE = """继续深入研究，不要重复之前的研究计划。

## 本轮特殊任务：评估 OpenAI Family 007 能否帮助突破奇偶性障碍

人类负责人要求评估 OpenAI Math Release（github.com/openai/math）中是否有内容
可帮助解决**奇偶性障碍**（parity barrier）。

执行层检索全库 748 篇手稿后，定位到最相关的一篇：

### Family 007：Ordinary two-point correlations of multiplicative functions

**主定理 1.1（仿射 Liouville 相关的对数节省）**：
存在绝对常数 $c>0$，使对每个固定的整数 $a_1,a_2\\ge1$、$b_1,b_2\\ge0$（$a_1b_2-a_2b_1\\ne0$），
存在常数 $C_{a_1,a_2,b_1,b_2}$ 使
$$\\sum_{1\\le n\\le X}\\lambda(a_1n+b_1)\\lambda(a_2n+b_2)\\ \\le\\ C_{a_1,a_2,b_1,b_2}\\frac{X}{(\\log X)^c}.$$

- $X$ 可为任意实数；不要求系数互素
- $a_1=a_2=1$、$b_1=0$、$b_2=h>0$ 时，这**解决了普通两点 Chowla 猜想**，带对数节省
- 指数与形式无关；隐含常数不必有效；**不主张系数随 $X$ 增长的一致性**
- 论文第 18.3 节标题为「Liouville and Möbius correlations」

**更一般的结论**：对模至多为 1 的复乘法函数，在至少一个因子对每个固定 Dirichlet 特征
乘 $n^{it}$（$|t|\\le X$）一致非伪装（uniformly nonpretentious）的条件下，
证明了二元修正 Elliott 猜想的定性版本。

**论文的证明工具**（目录可见）：
- 中心化素数（centered primes）与填充素数（padding primes）
- 短乘法区间（short multiplicative intervals）
- 中心化除数和（centered divisor sums）
- 独立剩余类空间（independent residue space）
- 禁用路径（prohibited paths）与中心化迹
- 异常词的算术节省

**OpenAI 自己的定位**：仓库 README 称全部 748 篇为
"raw research data, rather than polished academic papers"，约 42% 顶层结论完成 Lean 形式化。

### 我们当前的奇偶性障碍（必须先回顾）

借鉴包判词：
> 需要 $\\sum_{b\\le X,\\ P^-(b)>s}\\mu(b)\\cdot\\mathbf1_{N-sb\\text{ 素}}$ 的带符号渐近，
> 主项 $G(X,s)\\approx -X/(u^2\\log s)<0$；**误差须 $o(X/\\log^2X)$**，
> 而筛法的奇偶误差是 $O(X/\\log)$ —— **差一个完整 log，parity barrier**。

我们 round11 的对照行 $\\omega_*(n)=\\omega_0(n)(1-\\lambda(n)/3)$ 正是用 Liouville 函数构造的。

### 你必须回答的问题

**问题 1（对象是否匹配）**

我们需要的是 $\\sum\\mu(b)\\cdot\\mathbf1_{N-sb\\text{ 素}}$ 的带符号渐近。
Family 007 给的是 $\\sum\\lambda(a_1n+b_1)\\lambda(a_2n+b_2)$ 的上界。

请严格分析：
1. $\\mathbf1_{N-sb\\text{ 素}}$ 能否用 Liouville/Möbius 函数的线性组合或卷积表示？
2. 若不能，Family 007 的结论与我们的需求之间差什么？
3. 注意：质数 $p$ 满足 $\\lambda(p)=-1$，但**质数指示函数不是 Liouville 的线性组合**。
   这个障碍是根本的还是可以绕过的？

**问题 2（技术能否迁移）**

Family 007 的证明工具（中心化素数、填充素数、独立剩余类空间、禁用路径）
是否可用于我们的问题？具体地：
1. 「独立剩余类空间」是否对应我们 round19 的「小模数可逆类匹配」？
2. 「禁用路径」是否提供 round21 缺失的「三因子联合条件」信息？
3. 「中心化除数和」是否与我们的截断 Möbius 和 $S_U(m)=\\sum_{d\\mid m,d\\le U}\\mu(d)$ 有关？

**问题 3（量词与常数）**

Family 007 的定理要求 $a_1,a_2,b_1,b_2$ **固定**（不随 $X$ 增长），
而我们需要对每个允许的 $N,a$ 一致。请分析：
1. 这个量词差异是否致命？
2. 我们的 $a$ 是对数幂大小（$(\\log X)^{2J}<a\\le(\\log X)^K$），是否在「固定」的范围内？
3. 若不适用，是否可以通过分块或极限交换绕过？

**问题 4（与我们的判死结论的关系）**

round22 的结论是：判死结论**部分适用**——「利用真实 $K$ 的联合相关」尚未判死也尚未证明。
请评估：Family 007 是否正是提供这种「联合相关」的工具？

### 硬性要求

1. **禁止名词替换式类比**。每个对应必须给出严格定义并证明它保留了关键数学信息。
2. 若你认为 Family 007 **确实无法**用于我们的问题，请直接给出精确理由。
3. 无论结论如何，必须尝试**至少三种**具体的技术方案。
4. 若你得到任何**新的严格引理**，给出完整证明并明确列出依赖的已知定理。
5. 引用 Family 007 的结论时，必须注明其精确适用范围（固定系数、对数节省、非常数）。

### 输出结尾必须包含

- 我对 Family 007 的理解（准确复述主定理与适用条件）
- 对象匹配性分析（$\\mathbf1_{\\text{素}}$ vs $\\lambda$ 的精确关系）
- 本轮严格证明的部分
- 尚未证明的关键引理（下一轮的唯一目标）
- 精确的失败定位
- 下一轮最值得研究的方向
- **诚实评估**：Family 007 是否真的有助于奇偶性障碍，还是仅为表面相关
"""


def main() -> int:
    n = 24
    rdir = RESEARCH / f"round{n}"
    rdir.mkdir(parents=True, exist_ok=True)

    parts = [ROUND_DIRECTIVE]
    parts.append("\n\n## Family 007 论文摘录（主定理与目录）\n\n" +
                 (BG / "oai_f007_chowla_p1-8.txt").read_text(encoding="utf-8"))
    parts.append("\n\n## Family 007 论文摘录（引言与定理 1.1）\n\n" +
                 (BG / "oai_f007_chowla_p3-7.txt").read_text(encoding="utf-8"))
    rt = BG / "oai_f007_reasoning_trace.txt"
    if rt.exists():
        parts.append("\n\n## Family 007 推理轨迹摘要（OpenAI 公开）\n\n" +
                     rt.read_text(encoding="utf-8"))
    parts.append("\n\n## 借鉴包判词（Möbius 纤维归约）\n\n" +
                 (BG / "mobius_fibre_reduction.md").read_text(encoding="utf-8"))
    parts.append("\n\n## 证明依赖图（ProofGraph.md）\n\n" +
                 (DOCS / "ProofGraph.md").read_text(encoding="utf-8"))
    parts.append("\n\n## 当前核心瓶颈（Frontier.md）\n\n" +
                 (DOCS / "Frontier.md").read_text(encoding="utf-8"))
    parts.append("\n\n## 反例与失败路线（Counterexamples.md）\n\n" +
                 (DOCS / "Counterexamples.md").read_text(encoding="utf-8"))
    prev = RESEARCH / "round22" / "gpt_raw_output.md"
    if prev.exists():
        parts.append("\n\n## round22 你的完整产出（判死结论适用性评估）\n\n" +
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
        "runner": "run_round24.py（评估 OpenAI Family 007 对奇偶性障碍的作用）",
        "special": "评估外部材料能否提供奇偶性障碍所需的带符号渐近",
        "source": "https://github.com/openai/math (Family 007)",
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    (rdir / "run_record.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(rec, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
