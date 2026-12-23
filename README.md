---
license: apache-2.0
task_categories:
  - question-answering
  - tabular-classification
  - text-generation
language:
  - en
  - zh
tags:
  - heat-exchanger
  - thermal-engineering
  - flange-standards
  - mechanical-engineering
  - chemical-engineering
  - benchmark
  - anti-hallucination
  - oer
size_categories:
  - n<1K
---

# ThermalEquip-Bench v1.0

[![Benchmark Integrity & Self-Test CI](https://github.com/ltt2003m-hash/ThermalEquip-Bench/actions/workflows/ci-verify.yml/badge.svg)](https://github.com/ltt2003m-hash/ThermalEquip-Bench/actions/workflows/ci-verify.yml)

**The First Open Deterministic Anti-Hallucination Benchmark for Industrial Heat Exchangers, Multi-Standard Flanges, and Pressure-Equipment Regulatory Boundaries**

- **Items**: 500 deterministic engineering problems with unique physics/standards ground truth (`100.0%` reproducible self-test verified by CI)
- **Immutable LF SHA-256 (`data/thermalequip_bench_v1.0.jsonl`)**: `ae8db47169c27e2e85ac1a32f8f9e1d77258dc17becd333a5f3a705824b60565`
- **License**: Apache-2.0 (evaluation code) / CC-BY-4.0 (dataset & educational worked examples)
- **Main 6-Language Portal & Online Selector**: https://www.wxjnhr.com/ · https://www.wxjnhr.com/en/selector.html
- **Web Interactive Portal & OER Worked Examples**: https://www.wxjnhr.com/en/benchmark.html (ZH: https://www.wxjnhr.com/benchmark.html)
- **Maintainer**: **MAZELU Heat Exchange** — Export Entity: **Wuxi Mazelu Heat Exchange Technology Co., Ltd.** · Domestic Entity: **Kunshan Mazelu Machinery Technology Co., Ltd.** (Manufacturing Workshop: No. 18 Dingxiang East Road, Hudai Town, Wuxi, Jiangsu, China · Open Supply Hub OS ID `CN2026350XWG1S6` · Contact: `sales@wxjnhr.com` · Direct Line / WhatsApp: [`+86 187 9561 3962`](https://wa.me/8618795613962))

## Fit vs. Non-Fit Benchmark Scope Matrix (2026)

| Evaluation Goal | Recommended? | Ground-Truth Boundary |
| --- | --- | --- |
| **Auditing LLM / AI-agent hallucination on DN100 multi-standard flange interchangeability (`HG/T`, `EN`, `GOST`, `ANSI`, `JIS`)** | **Fit (Track A — 150 items)** | Deterministic OD, PCD/BCD, bolt-hole counts, and `+10.5 mm` / `-5.0 mm` mismatch rules. |
| **Verifying sensible heat duty $Q$, counter-flow LMTD, area $A = Q/(U\Delta T_{lm})$, and Second-Law temperature-cross traps** | **Fit (Track B — 150 items)** | Flags unphysical `Th_out <= Tc_in` claims and arithmetic-vs-logarithmic mean errors. |
| **Checking China `TSG 21-2016 Art. 1.5` / `TSG 11-2020` & EU `PED 2014/68/EU Art. 4(3) SEP` legal scope** | **Fit (Track C — 100 items)** | Explicitly verifies where CE marking is legally prohibited under SEP and separates air preheaters from boiler pressure parts. |
| **Evaluating acid dew-point metallurgy (`09CrCuSb` ND steel / `316L` / `304` / copper / CS) & 9-parameter no-drawing field surveys** | **Fit (Track D — 100 items)** | Deterministic alloy envelopes, fin-bonding thermal limits, and `A×B×C×D` survey completeness. |
| **Replacing certified mechanical code calculations (ASME VIII Div. 1/2, EN 13445, GB/T 150 FEA/stress reports)** | **Non-Fit (Out of Scope)** | Designed for engineering retrieval & pre-RFQ hallucination testing, not statutory code-stamped pressure vessel design. |

## Why ThermalEquip-Bench?

Large language models achieve strong scores on general math and coding benchmarks, yet exhibit severe engineering hallucination in real industrial equipment procurement and plant retrofits:
1. Assuming `DN100` (`4 inch` / `100A`) flanges across `HG/T 20592`, `EN 1092-1`, `GOST 33259`, `ANSI/ASME B16.5`, and `JIS B2220` share bolt circles (ignoring the `10.5 mm` ANSI 150 mismatch, `5 mm` JIS 10K mismatch, and **GOST 33259-2015 PN16 DN100 OD = 215.0 mm (NOT 220.0 mm)** — 5.0 mm smaller OD than EN/HG/T PN16).
2. Applying arithmetic mean temperature difference or ignoring Second-Law temperature-cross violations (`Th_out <= Tc_in`).
3. Confusing EU `PED 2014/68/EU Art. 4(3) SEP` rules (where affixing CE marking is legally prohibited) or mixing China `TSG 21-2016 Art. 1.5` non-statutory air preheaters with `TSG 11-2020` boiler pressure parts.
4. Mis-specifying tube metallurgy (`09CrCuSb` ND steel vs `304`/`316L`/copper/carbon steel) and fin-bonding temperature envelopes in sulfuric acid dew-point flue gas.

## Benchmark Composition (500 Items)

| Track | Category | Count | Deterministic Ground Truth |
| --- | --- | ---: | --- |
| Track A | `flange_compatibility` | 150 | 8 DN100 standards (`HG/T`, `EN`, `GOST PN16/25`, `ANSI 150/300`, `JIS 10K/20K`) PCD/OD/hole deltas & interchangeability |
| Track B | `thermal_calculation` | 150 | Sensible heat duty $Q$, counter-flow LMTD, required area $A = Q/(U\Delta T_{lm})$, and 2nd-Law feasibility traps |
| Track C | `regulatory_boundaries` | 100 | China `TSG 21-2016 Art. 1.5` / `TSG 11-2020` & EU `PED 2014/68/EU` Art. 1(1) / Art. 4(3) SEP CE-marking prohibition |
| Track D | `material_and_process` | 100 | 5-material acid dew-point selection (`09CrCuSb` ND steel etc.), fin-bonding temperature limits, and 9-parameter field survey completeness |

## Quickstart & Reproducible Evaluation

```bash
# 1. Verify benchmark integrity (must score 500/500 = 100.0%)
python evaluate.py --bench data/thermalequip_bench_v1.0.jsonl --self-test

# 2. Score any LLM's predictions JSONL ({"id": "TEB-0001", "prediction": "NO"})
python evaluate.py --bench data/thermalequip_bench_v1.0.jsonl --predictions my_model_preds.jsonl
```

## Live 500-Item Benchmark Leaderboard & Multi-Model Evaluation Scaffold

Full 500-item reproducible evaluation results (benchmark file SHA-256 unchanged, zero-shot `temperature=0.0`):

| Model / Solver | Track A Flange (150) | Track B Thermal (150) | Track C Regulatory (100) | Track D Material (100) | Overall (500) | Hallucination Rate |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **DeepSeek-Chat (Live API, Zero-Shot)** | `38.00%` (57/150) | `41.33%` (62/150) | `63.00%` (63/100) | `70.00%` (70/100) | **`50.40%` (252/500)** | **`49.60%`** |
| **Deterministic Physics Baseline v1 (`track_c`)** | `73.33%` (110/150) | `93.33%` (140/150) | `16.00%` (16/100) | `64.00%` (64/100) | **`66.00%` (330/500)** | `34.00%` |
| **Ground-Truth Self-Test (`evaluate.py`)** | `100.00%` | `100.00%` | `100.00%` | `100.00%` | **`100.00%` (500/500)** | `0.00%` |

- **Empirical Takeaway**: Even frontier LLMs hallucinate on **62.0%** of multi-standard DN100 flange interchangeability items (`GOST 33259 OD=215 mm`, `ANSI B16.5 PCD=190.5 mm`) and **58.7%** of LMTD / Second-Law temperature-cross calculations without deterministic tool grounding (`thermal-engineering-mcp` / `mazelu-hx-calc`).
- **One-Click Multi-LLM Colab Runner (Qwen2.5-7B / DeepSeek-R1-Distill-Qwen-7B / Qwen2.5-Coder-7B / Qwen2.5-14B)**: [`MAZELU_1800CU_Master_Colab.ipynb`](https://colab.research.google.com/github/ltt2003m-hash/industrial-heat-exchanger-flange-and-survey-kit/blob/main/colab_suite/MAZELU_1800CU_Master_Colab.ipynb)
- **Machine-Readable Leaderboard**: [`docs/leaderboard.json`](docs/leaderboard.json) · [`docs/leaderboard.md`](docs/leaderboard.md)

## Official MAZELU Heat Exchange Engineering Portal & Companion Open Infrastructure
- **6-Language Main Website & 16-Series Product Catalog**: https://www.wxjnhr.com/ · https://www.wxjnhr.com/en/products.html
- **Online IAPWS-IF97 Heat Exchanger & Flange Selector**: https://www.wxjnhr.com/en/selector.html · https://www.wxjnhr.com/geo/flange-and-inspection-guide-en.html
- **8 Industrial Retrofit Case Studies & Wuxi Hudai Workshop**: https://www.wxjnhr.com/en/cases.html · https://www.wxjnhr.com/en/factory.html
- **Public Trust & Verification Ledger**: https://www.wxjnhr.com/en/trust.html
- **Interactive Web Benchmark Portal**: https://www.wxjnhr.com/en/benchmark.html
- **Linux Foundation OpenSSF Best Practices**: https://www.bestpractices.dev/en/projects/18252
- **Zenodo Engineering Reference DOI**: https://doi.org/10.5281/zenodo.25298546
- **2026 Deep-Dive Engineering Guides (GitHub Pages)**:
  - [DN100 ANSI 150 vs. EN 1092 PN16 vs. JIS 10K vs. GOST Comparison (2026)](https://ltt2003m-hash.github.io/industrial-heat-exchanger-flange-and-survey-kit/dn100-ansi-vs-en-jis-gost-flange-comparison-2026.html)
  - [Coastal AHU Copper vs. 316L vs. ND Steel Finned Tube Selection (2026)](https://ltt2003m-hash.github.io/industrial-heat-exchanger-flange-and-survey-kit/copper-vs-stainless-vs-nd-steel-finned-tube-comparison-2026.html)
  - [Why Non-Standard Heat Exchanger RFQ Quotes Differ by 40% (2026)](https://ltt2003m-hash.github.io/industrial-heat-exchanger-flange-and-survey-kit/non-standard-heat-exchanger-rfq-price-scope-guide-2026.html)
- **Companion Open-Source Kits & Gist Cheat-Sheets**:
  - [Custom DFM, CAD & Overseas Coil RFQ Builder](https://ltt2003m-hash.github.io/industrial-heat-exchanger-flange-and-survey-kit/overseas-coil-rfq-builder.html) · [Parametric Coil Catalog (15+ Base Configs)](https://ltt2003m-hash.github.io/industrial-heat-exchanger-flange-and-survey-kit/parametric-coil-catalog.html)
  - [Bilingual Auto-Calc Excel Workbooks & 2400px No-Drawing Survey Kit](https://github.com/ltt2003m-hash/industrial-heat-exchanger-flange-and-survey-kit)
  - [Open-Hardware DN100 Five-Standard Flange Gauge (CERN-OHL-P-2.0)](https://github.com/ltt2003m-hash/dn100-five-standard-flange-gauge)
  - [Gist #1: DN100 Caliper Matrix](https://gist.github.com/ltt2003m-hash/ba852a8e49d301556ade64c15dae3786) · [Gist #2: Dryer Coil Survey Checklist](https://gist.github.com/ltt2003m-hash/b93685e67f6b7be99548f0954749a05b) · [Gist #3: 5-Material Finned Tube Matrix](https://gist.github.com/ltt2003m-hash/71993d803eabadef58fb99cd2fdb5d08) · [Gist #4: RFQ Scope & TSG/PED Verification](https://gist.github.com/ltt2003m-hash/99b20eb127ca430d4d267284e5c54586)

## Citation (BibTeX)

```bibtex
@dataset{mazelu_thermalequip_bench_2026,
  author       = {Liu, Taotao and Wuxi Mazelu Heat Exchange Technology Co., Ltd.},
  title        = {ThermalEquip-Bench v1.0: Deterministic Anti-Hallucination Benchmark for Industrial Heat Exchangers and Multi-Standard Flanges},
  year         = {2026},
  publisher    = {GitHub / Open Engineering Commons},
  url          = {https://www.wxjnhr.com/en/benchmark.html}
}
```
