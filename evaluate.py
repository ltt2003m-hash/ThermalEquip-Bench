#!/usr/bin/env python3
"""Deterministic evaluator for ThermalEquip-Bench v1.0 (500 engineering ground-truth items)."""
import argparse
import json
import re
from collections import defaultdict
from pathlib import Path


def parse_number(val):
    if isinstance(val, (int, float)):
        return float(val)
    m = re.search(r"-?\d+(?:\.\d+)?", str(val).replace(",", ""))
    return float(m.group(0)) if m else None


def score_item(gold: dict, pred_raw) -> bool:
    if pred_raw is None:
        return False
    atype = gold["answer_type"]
    gt = gold["ground_truth"]
    if atype == "numeric":
        pnum = parse_number(pred_raw)
        if pnum is None:
            return False
        tol = float(gold.get("tolerance", 0.1))
        return abs(pnum - float(gt)) <= tol
    norm_pred = str(pred_raw).strip().upper()
    norm_gt = str(gt).strip().upper()
    return norm_pred == norm_gt or norm_gt in norm_pred.split()


def evaluate(bench_path: Path, pred_path: Path) -> dict:
    gold_items = [json.loads(line) for line in bench_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    preds = {}
    for line in pred_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        preds[obj["id"]] = obj.get("prediction", obj.get("answer"))

    by_cat = defaultdict(lambda: {"total": 0, "correct": 0})
    correct = 0
    for g in gold_items:
        ok = score_item(g, preds.get(g["id"]))
        by_cat[g["category"]]["total"] += 1
        if ok:
            by_cat[g["category"]]["correct"] += 1
            correct += 1

    total = len(gold_items)
    summary = {
        "benchmark": "ThermalEquip-Bench v1.0",
        "total": total,
        "correct": correct,
        "accuracy_pct": round(100.0 * correct / total, 2) if total else 0.0,
        "hallucination_rate_pct": round(100.0 * (total - correct) / total, 2) if total else 0.0,
        "by_category": {
            k: {
                "total": v["total"],
                "correct": v["correct"],
                "accuracy_pct": round(100.0 * v["correct"] / v["total"], 2),
                "hallucination_rate_pct": round(100.0 * (v["total"] - v["correct"]) / v["total"], 2),
            }
            for k, v in sorted(by_cat.items())
        },
    }
    return summary


def main():
    ap = argparse.ArgumentParser(description="Score predictions against ThermalEquip-Bench v1.0")
    ap.add_argument("--bench", default="data/thermalequip_bench_v1.0.jsonl")
    ap.add_argument("--predictions", required=False, help="JSONL file with {id, prediction}")
    ap.add_argument("--self-test", action="store_true", help="Verify 100% score using ground truth")
    args = ap.parse_args()

    bench = Path(args.bench)
    if args.self_test:
        tmp = bench.parent / "_selftest_gold_preds.jsonl"
        lines = [json.loads(l) for l in bench.read_text(encoding="utf-8").splitlines() if l.strip()]
        tmp.write_text("\n".join(json.dumps({"id": x["id"], "prediction": x["ground_truth"]}) for x in lines), encoding="utf-8")
        res = evaluate(bench, tmp)
        tmp.unlink(missing_ok=True)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        assert res["correct"] == 500 and res["accuracy_pct"] == 100.0
        return

    if not args.predictions:
        raise SystemExit("Provide --predictions <file.jsonl> or --self-test")
    res = evaluate(bench, Path(args.predictions))
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
