#!/usr/bin/env python3
"""哥猜 1+1 第一轮研究：把任务书原文派发给后台 GPT 通道，保存产出。

用法：python3 run_round1.py
产出：round1/gpt_raw_output.md、round1/run_record.json
"""
from __future__ import annotations
import json, pathlib, sys, time

ROOT = pathlib.Path("/workspace/goldbach-1-plus-1")
sys.path.insert(0, "/workspace/goldbach-solver")
sys.path.insert(0, "/workspace")
sys.path.insert(0, "/workspace/tcars/service")

PROMPT_PATH = ROOT / "research" / "round1" / "task_prompt.md"
OUT_PATH = ROOT / "research" / "round1" / "gpt_raw_output.md"
REC_PATH = ROOT / "research" / "round1" / "run_record.json"

SYSTEM = (
    "你是一名具备顶尖数学研究能力的人工智能研究员。本轮任务由人类负责人直接下达，"
    "要求你实际完成研究并产出可严格验证的数学内容，而不是复述已知结果或只给计划。"
    "严格遵守任务书第九节的十条研究原则：不得把哥德巴赫猜想、黎曼猜想、广义黎曼猜想"
    "当作已知；不得把质数视为独立随机变量；不得把数值实验当作无限范围证明；"
    "不得编造论文、定理或引用；必须明确区分「已知定理 / 严格证明的新结论 / "
    "实验规律 / 未证明猜想」；不得掩盖尚未解决的关键步骤。"
    "输出使用 Markdown，数学公式用 LaTeX（$...$ 或 $$...$$）。"
    "凡是你写的 Python 实验代码，请给出完整可运行脚本（含必要的 import 与输出），"
    "以便执行层在本机实际运行；你没有实际执行过的代码必须明确标注为「未在本机执行」。"
)

def main() -> int:
    import adapters
    prompt = PROMPT_PATH.read_text(encoding="utf-8")
    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": prompt},
    ]
    t0 = time.time()
    reply = adapters.CALLERS["gpt"](messages, timeout=3600)
    elapsed = round(time.time() - t0, 1)
    OUT_PATH.write_text(reply.text, encoding="utf-8")
    rec = {
        "round": 1,
        "channel": "gpt",
        "model": reply.model,
        "effort": adapters.EFFORT,
        "elapsed_sec": elapsed,
        "ttfb_sec": reply.ttfb,
        "attempts": reply.attempts,
        "status": reply.status,
        "usage": reply.usage,
        "chars": len(reply.text),
        "prompt_chars": len(prompt),
        "output_path": str(OUT_PATH),
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    REC_PATH.write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(rec, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
