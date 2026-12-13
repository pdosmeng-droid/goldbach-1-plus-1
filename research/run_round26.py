#!/usr/bin/env python3
"""哥猜 1+1 研究循环：第二十六轮（跨盒求和 + 引入外部模块后的推进）。

背景：
- round25 证明乘积尺度盒（$P_+Q_+T_+\\ll X$）上无条件有 $|S_B|\\ll H_a/\\log X$，
  单盒不再是开放引理；剩余缺口是跨盒求和与向实际有序块权的转移。
- 环境已升级到 Lean 4.36.0 + Mathlib v4.36.0（与外部仓库 rev 完全一致 fc4f59e），
  我们 7 个文件零修改通过，RamareParityIdentityKit 实测 exit=0/0 error/0 sorry。
- 引入的外部模块提供：标记/未标记对消、潘承洞双 Möbius 恒等式、
  Liouville 卷积与平方数示性函数、行列式模 $N$ 同余。

本轮目标：跨盒求和 + 利用新引入的恒等式。

用法：python3 run_round26.py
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
    "**本轮特别要求**：你将使用一批已实际编译通过的形式化恒等式作为工具。"
    "这些恒等式是**初等代数工具**，不是解析估计——"
    "**绝对禁止**把它们说成解决了 Type II 估计或奇偶性障碍。"
)

ROUND_DIRECTIVE = r"""继续深入研究，不要重复之前的研究计划。

## 本轮任务：跨盒求和 + 利用新引入的形式化恒等式

### 一、round25 已建立的起点（务必先读懂）

**已证（单盒不再是开放引理）**：设盒的三上端点 $P_+,Q_+,T_+=X^{1/3+O(\varepsilon)}$ 且 $P_+Q_+T_+\ll X$，则**一致地**
$$|S_B|\le\|K\|_{\infty,I}\cdot\#\{(p,q,t)\in B:pqt\equiv N\bmod a\}\ll\frac{P_+Q_+T_+}{a\log^2X}\ll\frac{H_a}{\log X}.$$

依赖仅为：唯一分解、素数定理、Siegel–Walfisz。**不需要超 $1/2$ 分布，不需要有符号相消。**

**前提引理（round25 新证）**：round19 两族中 $h$ 只含 $\le U$ 素因子、$s$ 只含 $>U$ 素因子，故给定 $b=hs$，
$$h=\prod_{\ell\le U}\ell^{v_\ell(b)}$$
**唯一确定**，卷积至多一项，$\|K\|_\infty\le\log(2Y)$。

**宽盒反例（round25）**：取 $p\in[X^{1/3-3\eta},X^{1/3-2\eta}]$、$q\in[X^{1/3-\eta},X^{1/3}]$、$t\in[\tfrac12X^{1/3+2\eta},X^{1/3+4\eta}]$，
则三素数计数 $\gg X/\log X$，**不是 $O(X/\log^3X)$**。
=> **仅凭「三变量均为 $X^{1/3+O(\varepsilon)}$」推不出统一的 (23.9)。**

**round25 的关键自我约束**：
> 若 round23 的 (23.9) 已对其全部目标盒一致成立，则同一个 $\ell^\infty\times\ell^1$ 论证已证明 (23.1)。
> **不能一面把 (23.9) 用于所有盒，一面断言所有盒都还缺 dispersion。**

### 二、round26 的唯一目标

> 对实际允许的完整均衡区域与乘积截面 $pqt\in N-aI$，将其**不交**分成乘积尺度盒 $D$，证明
> $$\sup_{N,a,B}H_a^{-1}\left|\sum_D S_{B\cap D}(N,a)\right|=o_\varepsilon(1),$$
> 其中上确界取 $X$ 尺度的允许参数。

**GPT 在 round25 明确**：
> 已经满足 $P_+Q_+T_+\ll X$ 的**单盒不再列为开放引理**。
> 若原始盒定义全满足此条件，则无权盒版 (23.1) 已结清，
> 剩下的是**向实际有序块权的合计转移**，不能再把单盒估计作为缺口。

### 三、你必须正面回答的问题

**问题 1：盒的分解如何构造？**

均衡区域（三个素数指数 $t_p,t_q,t_t\in[1/3-O(\varepsilon),1/3+O(\varepsilon)]$，且 $t_p<t_q<t_t$）中，
乘积 $pqt$ 必须在 $N-aI$ 内。请：
1. 给出**明确的、不交的**盒分解 $D_1,\dots,D_M$；
2. 计算每个盒的 $P_+Q_+T_+$ 是否满足 $\ll X$；
3. 指出哪些盒**不满足**（若有），并说明这些盒的贡献如何处理。

**问题 2：求和损失**

设共有 $M$ 个盒，每盒 $|S_{B\cap D}|\ll H_a/\log X$。直接相加给 $MH_a/\log X$。
1. $M$ 是多少？$M$ 能否被 $\log X$ 控制？
2. 若 $M\gg\log X$，**直接相加失败**。请说明：
   - 是否可以按更粗的分组（合并相邻盒）？
   - 或者用 $\ell^2$ 而非 $\ell^\infty\times\ell^1$，使求和损失更小？
   - 或者利用 $c(h)$ 的符号抵消（这正是 round23 需要的）？

**问题 3：新引入的形式化恒等式能否用上？**

以下四条**已实际编译通过**（Lean 4.36.0，exit=0，0 error，0 sorry）：

**(a) 标记/未标记对消**
```lean
theorem marked_unmarked_binary_cancellation (N : ℕ) (M : ℕ → Prop) [DecidablePred M]
    (f : ℕ → ℝ) :
    let fM := fun n => if M n then f n else 0
    let fU := fun n => if ¬ M n then f n else 0
    (∑ n ∈ Finset.Ico 1 N, f n * f (N - n)) -
    (∑ n ∈ Finset.Ico 1 N, fM n * fM (N - n)) -
    (∑ n ∈ Finset.Ico 1 N, fU n * fU (N - n)) =
    (∑ n ∈ Finset.Ico 1 N, fM n * fU (N - n)) +
    (∑ n ∈ Finset.Ico 1 N, fU n * fM (N - n))
```
（这是 B06 障碍的形式化：$G(N)$ 在标记/未标记两侧同系数对消）

**(b) 潘承洞双 Möbius 恒等式**
```lean
theorem pan_double_moebius_goldbach_identity (N : ℕ) :
    (∑ n ∈ Finset.Ico 1 N,
        ArithmeticFunction.vonMangoldt n * ArithmeticFunction.vonMangoldt (N - n)) =
      ∑ n ∈ Finset.Ico 1 N,
        (∑ d ∈ n.divisors, (ArithmeticFunction.moebius d : ℝ) * Real.log (d : ℝ)) *
        (∑ d ∈ (N - n).divisors, (ArithmeticFunction.moebius d : ℝ) * Real.log (d : ℝ))
```

**(c) Liouville 卷积与平方数示性函数**
```lean
theorem liouville_conv_shifted_eq_squares (N : ℕ) (f : ℕ → ℝ) :
    (∑ k ∈ Finset.Ico 1 N,
        (∑ d ∈ k.divisors, (ArithmeticFunction.liouville d : ℝ)) * f (N - k)) =
      ∑ k ∈ (Finset.Ico 1 N).filter IsSquare, f (N - k)
```

**(d) 行列式模 $N$ 同余**
```lean
theorem dilation_determinant_modEq_target {a b m n r s q N : ℤ}
    (h1 : m * n + N = a * q) (h2 : r * s + N = b * q) :
    b * m * n ≡ a * r * s [ZMOD N]
```

**请严格分析**：
1. (a) 能否用于我们的跨盒求和？我们的 $f$ 是什么？$M$ 该怎么选？
2. (b) 的双 Möbius 展开能否给出比 round13 的截断 Möbius 和更好的结构？
3. (c) 的平方数稀疏性（密度 $O(N^{-1/2})$）能否用于消除某个特定误差？
4. (d) 与 round23 的 $ah\,s+pq\,t=N$ 结合，能否给出比 round25 更强的估计？

**警告**：这些恒等式是**初等代数工具**。仓库自己明确声明：
> 「本模块并未形式化 Lichtman 或 Lü–Wang–Wu 中的解析 Type II 双线性色散估计、主次弧积分界」

**绝对不要**把它们说成解决了 Type II 估计或奇偶性障碍。

**问题 4：向实际有序块权的转移**

即使跨盒求和成功，得到的是**无权盒版**的 (23.1)。请说明：
1. 实际有序块权（round10 的 $\eta(u,v)$、round22 的 $\mathcal H_2/\mathcal H_3'$）与无权盒的差别是什么？
2. 转移需要什么条件（变差界？全变差？）
3. 若无法转移，明确记录这是缺口。

### 四、硬性要求

1. **禁止名词替换式类比**。每个对应必须给出严格定义并证明它保留了关键数学信息。
2. **必须给出精确的盒分解**，不能只说"分成若干盒"。
3. **必须计算求和损失**——$M$ 是多少、能不能被 $\log X$ 控制。
4. 若引入的形式化恒等式**确实无法用上**，直接说明理由。
5. 若你得到任何**新的严格引理**，给出完整证明并明确列出依赖的已知定理。
6. **不得宣称突破奇偶性障碍**。

### 五、输出结尾必须包含

- 我对 round25 起点的理解
- 精确的盒分解与求和损失计算
- 四条形式化恒等式的可用性分析（逐条）
- 本轮严格证明的部分
- 尚未证明的关键引理（下一轮的唯一目标）
- 精确的失败定位
- **诚实评估**：跨盒求和是否成功？距离 G1 还差什么？
"""


def main() -> int:
    n = 26
    rdir = RESEARCH / f"round{n}"
    rdir.mkdir(parents=True, exist_ok=True)

    parts = [ROUND_DIRECTIVE]
    parts.append("\n\n## 当前核心瓶颈（Frontier.md）\n\n" +
                 (DOCS / "Frontier.md").read_text(encoding="utf-8"))
    parts.append("\n\n## round25 你的完整产出（单盒估计 + 仓库甄别）\n\n" +
                 (RESEARCH / "round25" / "gpt_raw_output.md").read_text(encoding="utf-8"))
    parts.append("\n\n## round23 你的完整产出（K-纤维化）\n\n" +
                 (RESEARCH / "round23" / "gpt_raw_output.md").read_text(encoding="utf-8"))
    parts.append("\n\n## round19 你的完整产出（小模数匹配）\n\n" +
                 (RESEARCH / "round19" / "gpt_raw_output.md").read_text(encoding="utf-8"))
    parts.append("\n\n## round10 你的完整产出（LP 对偶证书 + 正合并主项）\n\n" +
                 (RESEARCH / "round10" / "gpt_raw_output.md").read_text(encoding="utf-8"))
    parts.append("\n\n## 反例与失败路线（Counterexamples.md）\n\n" +
                 (DOCS / "Counterexamples.md").read_text(encoding="utf-8"))
    parts.append("\n\n## 下一轮任务书（NextTask.md）\n\n" +
                 (DOCS / "NextTask.md").read_text(encoding="utf-8"))

    # 附上引入模块的实际源码（节选关键定理）
    mod = pathlib.Path("/workspace/lean436/probe_RamareParityIdentityKit.lean")
    if mod.exists():
        txt = mod.read_text(encoding="utf-8")
        parts.append("\n\n## 引入模块 RamareParityIdentityKit 完整源码（已实测编译通过）\n\n```lean\n"
                     + txt + "\n```")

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
        "runner": "run_round26.py（跨盒求和 + 新引入的形式化恒等式）",
        "special": "盒分解的精确构造与求和损失；四条已编译恒等式的可用性",
        "lean_env": "4.36.0 + Mathlib v4.36.0 (fc4f59e)，与外部仓库 rev 一致",
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    (rdir / "run_record.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(rec, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
