#!/usr/bin/env python3
"""哥猜 1+1 研究循环：第二十五轮（甄别外部仓库 goldbach-grh-circle-toolkit）。

人类负责人提供：https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit
负责人明确要求：「里面会有很多好东西，也会有很多垃圾，你需要让 GPT 或者你进行
区辩论证以后能确定使用再审慎使用」。

执行层已做初步甄别（见 background/gbt_toolkit_triage.md），本轮要求 GPT 复核并严格论证。

用法：python3 run_round25.py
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
    "**本轮特别要求**：你将甄别一份外部仓库的材料。人类负责人明确说"
    "「里面会有很多好东西，也会有很多垃圾」。"
    "你必须**严格区分**该材料已证明的定理、未经核验的候选推论、与你的类比猜测；"
    "**绝对禁止**只靠名词替换把外部结果套到我们的问题上。"
    "**特别红线**：该仓库大量内容依赖 GRH（广义黎曼猜想）。"
    "我们的研究原则第 2 条明确禁止把 GRH 当作已知定理。"
    "任何 GRH 条件结果只能标为 CONDITIONAL，不得用于推进无条件结论。"
    "若你认为该材料确实无法用于我们的目标，请直接说明并给出精确理由——"
    "**否定结论和肯定结论同样有价值**。"
)

ROUND_DIRECTIVE = r"""继续深入研究，不要重复之前的研究计划。

## 本轮任务：甄别外部仓库 `goldbach-grh-circle-toolkit`

人类负责人提供：https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit

负责人原话：
> **「里面会有很多好东西，也会有很多垃圾，你需要让 GPT 或者你进行区辩论证以后能确定使用再审慎使用」**

你的任务**不是**全盘接受，也**不是**全盘否定，而是**逐项甄别**。

---

## 一、仓库事实（执行层已核验）

- public，28 星，2213 个文件条目，7.2 MB
- `lean/GoldbachCircleToolkit/` 下 **353 个 `.lean` 模块**（最大 231 KB）
- 基于 **Lean 4.36.0**，我们是 **Lean 4.33.1**（版本不兼容）
- `docs/` 10 MB，含 **19 条结构化障碍条目**（`route_barriers_2026.json`）
- README 声明纯 Mathlib 模块「**不依赖 GRH**」，公理仅 `[propext, Classical.choice, Quot.sound]`
- 但仓库名与描述都带 **GRH**，README 出现 16 次「GRH」

### 执行层已排除的

1. **353 个 Lean 模块不能直接复用**——仓库自己的失败教训警告：
   > 「把新版代码原样搬到旧 Mathlib，会遇到 API 与可约性差异」

2. **所有 GRH 条件结果违反我们的研究原则第 2 条**——只能标 CONDITIONAL

---

## 二、你必须优先回答的三个关键问题

### 问题 1（最重要）：B13 是否判死我们 round23 的路线？

我们 round23 的核心结论是：

> 固定 $p,q,h$ 后，纤维是 $ah\,s+pq\,t=N$。要筛掉 $s$ 中 $r\asymp U$ 的素因子，需处理素数 $t$ 在模数
> $$ahr\asymp X^{0.1105+0.11+o(1)}=X^{0.2205\sim0.221}$$
> 下的分布。因 $t\asymp X^{1/3}$，**所需分布指数约 0.6615~0.663**。
>
> 执行层核对 arXiv:2611.29075v2：最高可达 $5/8=0.625$（Heath-Brown 恒等式 / Pascadi 三重 well-factorable），**仍低于 0.6615，缺口 0.0365**。

而该仓库的 **B13 障碍**说：

> **Kloosterman 分数界与固定剩余类超 1/2 分布水平（BFI / Maynard / Lichtman / Pascadi）**
>
> **定量死点**：即便处处平方根相消也仅覆盖 $\beta+2\beta'>1$（当 $b,b'\le N^{1/3}$ 时 $(d,d')$ 对数超过解数）；**BFI/Maynard/Lichtman 超 1/2 水平均要求固定非零剩余类，而哥猜剩余类为随模增长的 $N$，指数退化失效。**

**请严格分析**：

1. 我们 round23 的剩余类是 $t\equiv N(pq)^{-1}\pmod{ahr}$。这里 $N$ 是我们要研究的偶数，$ahr$ 是模数。
   **这个剩余类是否属于 B13 所说的「随模增长的 $N$」？**
2. B13 说「超 1/2 水平均要求固定非零剩余类」。我们需要的 0.6615 属于超 1/2。
   **B13 是否意味着即便 Runbo Li 的 5/8 能达到，我们的路线仍然被这个「固定剩余类」要求卡住？**
3. 若 B13 确实适用，这是否**判死** round23 的「$K$-纤维化」路线？还是只判死其中「借用现成超 1/2 定理」这一种做法？
4. 请给出**精确的量词分析**：B13 的「固定剩余类」指的是剩余类 $a$ 固定，还是模数 $q$ 固定？我们的情况是哪一个？

### 问题 2：Lichtman / Lü–Wang–Wu 的移位固定性

执行层已核验两篇预印本**真实存在**：

**Lichtman, arXiv:2611.28392**（2026-11-20，36 页）"Improved bounds for the binary Chowla conjecture"：
$$\sum_{n\le x}\mu(n)\mu(n+1)\ll_\epsilon\frac{x}{(\log x)^{1-\epsilon}},$$
$$\sum_{p\le x}\mu(p+2)\ll_\epsilon\frac{\pi(x)}{(\log x)^{1/2-\epsilon}}.$$
> 摘要原话：This improves on **OpenAI's recent bound of $x/(\log x)^c$**... We replace the averaged prime weights of **Lü–Wang–Wu** with an exact partition of prime intervals.

**Lü–Wang–Wu, arXiv:2610.20242**（v2 2026-11-19）"On the Hardy–Littlewood–Chowla conjecture"：
$$\sum_{p\le x}\mu(p+2)=o(\pi(x)).$$
> 摘要原话：This is also a well-known model case for the parity problem in sieve theory. **In this paper, we prove this conjecture.**

**借鉴包的判死结论说**：
> 需要 $\sum_{b\le X,\,P^-(b)>s}\mu(b)\cdot\mathbf1_{N-sb\text{ 素}}$ 的带符号渐近，
> 主项 $-X/(u^2\log s)<0$；**误差须 $o(X/\log^2X)$**，而筛法奇偶误差 $O(X/\log)$ —— **差一个完整 log**。

**请严格分析**：

1. 这两篇证明的是**固定移位**（$h=1$ 或 $h=2$），我们要的是 $h=N$（随 $N$ 增长）。
   **这个差异是否致命？** 请给出精确的量词分析。
2. Lü–Wang–Wu 声称证明了「奇偶性障碍的模型情形」。这是否意味着**奇偶性障碍被突破**？
   还是说模型情形与真正障碍之间还有本质差距？
3. 借鉴包要求误差 $o(X/\log^2X)$；Lichtman 给的是 $x/(\log x)^{1-\epsilon}$（任意 $\epsilon$）。
   **$1-\epsilon$ 能否达到 2？** 即 $\epsilon$ 能否取负？
4. 这两篇是否**改变了我们 round22 的「应当转向」结论**？

### 问题 3：P04 与我们的 round23 是否同一问题？

该仓库的 **P04**（open-route）说：

> **固定大偶数 $N$ 上的移位 Möbius 相消 $\sum_{p<N}\mu(N-p)=o(\pi(N))$ 与反射二点 Chowla $C(N)\ll N(\log N)^{-c}$**
>
> **核心缺口为大移位转移（Shift Transfer）：移位 $h=N$ 使伸缩图行列式满足 $bmn\equiv ars\pmod N$，需以模 $N$ Kloosterman 和及模 $N$ 剩余类方差替代固定移位的逐弧界。**

我们 round23 的方程是 $ah\,s+pq\,t=N$。

**请严格分析**：

1. P04 的「大移位转移」与我们 round23 的纤维化，**是否同一个问题**？
2. 若不是同一问题，两者的精确差异是什么？
3. P04 提到「需模 $N$ Kloosterman 和」。这是否对应我们 round9 的「逐块非负上界成本 $0.06207>\Delta$」？
4. 我们 round21 的障碍（测试序列在模数 $\le X^{2/3-\varepsilon}$ 的除数统计中不可见）是否与 P04 相关？

---

## 三、你必须做的甄别工作

### 任务 A：19 条障碍与我们 17 条 REFUTED 的交叉核对

我们已有 17 条 REFUTED（见 Counterexamples.md）。请逐条核对：
1. 哪些我们的 REFUTED **已被该仓库的障碍覆盖**？（说明我们的独立发现得到印证）
2. 哪些我们的 REFUTED **该仓库没有提到**？（说明我们可能有独立价值）
3. **该仓库有哪条障碍我们还没发现？**（这是最重要的——能避免我们走死路）

### 任务 B：甄别「好东西」与「垃圾」

请明确分类：

**可能的好东西**（需严格论证其可用性）：
- 19 条障碍条目（排雷价值）
- 垃圾值清单（我们已核验未踩坑）
- 失败教训三条（尤其「壁垒有适用范围」）
- Lichtman / Lü–Wang–Wu 的技术（若移位问题能解决）

**明确的垃圾 / 不能用**：
- 353 个 Lean 模块（版本不兼容）
- 所有 GRH 条件结果（违反原则第 2 条）
- 未经核验的候选推论（仓库自己声明「尚未经完整证明核验」）

**你必须特别警惕仓库自己的这段声明**（执行层摘自其核心文档）：

> **「本模块并未形式化 Lichtman 或 Lü–Wang–Wu 中的解析 Type II 双线性色散估计、主次弧积分界，亦未形式化移位素数或 $N=p+a\cdot q$ 候选渐近定理本身。Agent 在调用本模块时，切勿误认为破奇偶所需的 Type II 核心估计已在 Lean 中证毕。」**
>
> 综述来源是「2026 年 12 月 3 日在 AI4S 哥德巴赫维护协作群内流转的**未署名综述手稿**」。

### 任务 C：与我们的失败教训对照

该仓库的三条总经验：

1. **反例和壁垒都有适用范围**。奇偶障碍也是如此：粗糙度恰为零、权的阶数固定时，奇偶消去论证成立；但**不能由这个端点推出「对每个 $\varepsilon>0$ 都排除 $X^\varepsilon$」**，因为粗糙度为正时，所用光滑权的阶数可以随所求指数变化（[F-EXP-012]）。

2. **台账里查不到，不等于没人试过**。

3. **引用已发表的定理，要把它的假设与归一化一起照搬**。

**请评估第 1 条对我们是否适用**：
- 我们 round8 的「任何单因子权：$81/170>\log(49/32)$」
- 我们 round9 的「逐块非负上界成本 $0.06207>\Delta=0.01413$（与分布水平无关）」

**这两条是否也是「特定参数与权类下的壁垒」，不能外推为「对一切 $\varepsilon$ 都不可能」？**
如果是，我们的 round8/round9 结论需要如何修正表述？

---

## 四、硬性要求

1. **禁止名词替换式类比**。每个对应必须给出严格定义并证明它保留了关键数学信息。
2. **必须明确区分**「已证明的定理」「未经核验的候选推论」「你的类比猜测」。
3. **GRH 红线**：任何 GRH 条件结果只能标 CONDITIONAL。
4. 无论结论如何，必须尝试**至少三种**具体的技术方案。
5. 若你得到任何**新的严格引理**，给出完整证明并明确列出依赖的已知定理。
6. **否定结论和肯定结论同样有价值**——不要为了显得有进展而强行接受外部材料。

---

## 五、输出结尾必须包含

- 我对该仓库的理解（准确复述其核心内容与适用条件）
- **三个关键问题的逐一回答**（B13 / 移位固定性 / P04）
- 19 条障碍与我们 17 条 REFUTED 的交叉核对表
- 「好东西 / 垃圾」的明确分类
- 本轮严格证明的部分（若有）
- 尚未证明的关键引理（下一轮的唯一目标）
- 精确的失败定位
- **诚实评估**：这个仓库对我们的实际价值有多大？是「排雷」还是「供弹」？
"""


def main() -> int:
    n = 25
    rdir = RESEARCH / f"round{n}"
    rdir.mkdir(parents=True, exist_ok=True)

    parts = [ROUND_DIRECTIVE]
    parts.append("\n\n## 执行层的初步甄别（待你复核）\n\n" +
                 (BG / "gbt_toolkit_triage.md").read_text(encoding="utf-8"))
    parts.append("\n\n## 该仓库的 19 条障碍条目（结构化数据）\n\n```json\n" +
                 (BG / "gbt_route_barriers_2026.json").read_text(encoding="utf-8") + "\n```")
    parts.append("\n\n## 该仓库的奇偶性障碍图谱\n\n" +
                 (BG / "gbt_PARITY_BARRIERS.md").read_text(encoding="utf-8"))
    parts.append("\n\n## 该仓库的垃圾值清单\n\n" +
                 (BG / "gbt_JUNK_VALUES.md").read_text(encoding="utf-8"))
    parts.append("\n\n## 该仓库的失败路线教训\n\n" +
                 (BG / "gbt_FAILED_ROUTE_LESSONS.md").read_text(encoding="utf-8"))
    parts.append("\n\n## 我们当前的证明依赖图（ProofGraph.md）\n\n" +
                 (DOCS / "ProofGraph.md").read_text(encoding="utf-8"))
    parts.append("\n\n## 我们当前的核心瓶颈（Frontier.md）\n\n" +
                 (DOCS / "Frontier.md").read_text(encoding="utf-8"))
    parts.append("\n\n## 我们的反例与失败路线（Counterexamples.md）\n\n" +
                 (DOCS / "Counterexamples.md").read_text(encoding="utf-8"))
    parts.append("\n\n## round23 你的完整产出（K-纤维化）\n\n" +
                 (RESEARCH / "round23" / "gpt_raw_output.md").read_text(encoding="utf-8"))
    parts.append("\n\n## round22 你的完整产出（借鉴包判死结论评估）\n\n" +
                 (RESEARCH / "round22" / "gpt_raw_output.md").read_text(encoding="utf-8"))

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
        "runner": "run_round25.py（甄别外部仓库 goldbach-grh-circle-toolkit）",
        "special": "逐项甄别外部材料；GRH 红线；B13 是否判死 round23",
        "source": "https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit",
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    (rdir / "run_record.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(rec, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
