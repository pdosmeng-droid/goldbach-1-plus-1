# 实验脚本与验证记录（第一轮）

本目录脚本由**执行层**（Claude）编写或运行，用于独立核验 `../research/round1/` 中 GPT 提出的数学断言。

## 脚本

| 文件 | 作者 | 作用 |
|---|---|---|
| `baseline.py` | 执行层 | $A(N),B(N),T(N),D(N)$ 的独立实现，用于与 GPT 脚本交叉核验 |
| `gpt_experiment.py` | GPT（第一轮交付） | GPT 提出的完整实验脚本，含三个成本 $\Phi_1,\Phi_2,\Phi_3$ 与人工质数集合构造 |
| `verify_round1_claims.py` | 执行层 | 独立验证断言 1~4（精确覆盖恒等式、森林不等式、二次约束引理、两个特例） |
| `verify_asymptotics.py` | 执行层 | 检验两条渐近断言（$\Phi_2$ 归零、$\Phi_3=o(\pi(H))$）在 $N$ 到 $10^7$ 时的表现 |
| `check_N108.py` | 执行层 | 独立重算 $N=108$ 的严格反例 |

## 复现

```bash
python3 baseline.py 3000                # A/B/T/D 基线
python3 verify_round1_claims.py 2000    # 断言 1~4 逐一验证
python3 verify_asymptotics.py           # 渐近表现
python3 check_N108.py                   # N=108 反例
python3 gpt_experiment.py 2000 > out.jsonl   # GPT 脚本
```

依赖：仅 Python 3 标准库。

## 运行结果（2026-12-13）

- `verify_round1_claims.py 2000`：999 个偶数，断言 1/2/4 各 0 例失败；3962 组 $(N,H,W)$ 二次约束引理 0 例越界；「减去全部边权」首次失效于 $N=32$。
- `verify_asymptotics.py`：$\Phi_2$ 在 $N=400,2000$ 为 26, 30，$N\ge10^4$ 全为 0；$\Phi_3/\pi(H)$ 在 $N=10^4\dots10^7$ 最大 0.143。
- `check_N108.py`：$|P|=27,\ I=14,\ U=11,\ \Phi_1=3,\ \sum_{d<e}|F_d\cap F_e|=4$。
- `baseline.py` vs `gpt_experiment.py`：前 300 个偶数的 $A(N),B(N)$ **0 例不一致**。
- `gpt_experiment.py` 内部断言全部通过（`gpt_exp_err_2000.txt` 为空）。

## 数据文件

- `gpt_exp_out_2000.jsonl`：GPT 脚本在 $N\le2000$ 的完整输出（999 行逐偶数记录 + 1 行汇总）。每行含 `N, factors, A, B, T, ratio, norm, filters, pairs, multi_rate, phi1, phi2, phi3, H, W, band_bound, fake_A` 等字段。

> 数值实验只用于发现规律、排除错误猜想和指导理论研究，不能代替一般性证明。
