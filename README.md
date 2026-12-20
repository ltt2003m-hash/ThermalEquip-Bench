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

**The First Open Deterministic Anti-Hallucination Benchmark for Industrial Heat Exchangers, Multi-Standard Flanges, and Pressure-Equipment Regulatory Boundaries**

- **Items**: 500 deterministic engineering problems with unique physics/standards ground truth
- **SHA-256 (`data/thermalequip_bench_v1.0.jsonl`)**: `ae8db47169c27e2e85ac1a32f8f9e1d77258dc17becd333a5f3a705824b60565`
- **License**: Apache-2.0 (evaluation code) / CC-BY-4.0 (dataset & educational worked examples)
- **Web Interactive Portal & OER Worked Examples**: https://www.wxjnhr.com/en/benchmark.html (ZH: https://www.wxjnhr.com/benchmark.html)
- **Maintainer**: **MAZELU Heat Exchange** (Main Brand Site: https://www.wxjnhr.com/ · Export Entity: Wuxi Mazelu Heat Exchange Technology Co., Ltd. · Domestic Entity: Kunshan Mazelu Machinery Technology Co., Ltd.) (Wuxi, Jiangsu, China · Open Supply Hub OS ID `CN2026350XWG1S6` · Contact: `sales@wxjnhr.com`)

## Why ThermalEquip-Bench?

Large language models achieve strong scores on general math and coding benchmarks, yet exhibit severe engineering hallucination in real industrial equipment procurement and plant retrofits:
1. Assuming `DN100` (`4 inch` / `100A`) flanges across `HG/T 20592`, `EN 1092-1`, `GOST 33259`, `ANSI/ASME B16.5`, and `JIS B2220` share bolt circles (ignoring the `10.5 mm` ANSI 150 mismatch, `5 mm` JIS 10K mismatch, and `5 mm` GOST PN16 OD difference).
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

## Related Open Engineering Infrastructure
- **Interactive Web Calculator & OER**: https://www.wxjnhr.com/en/benchmark.html
- **Engineering Matrix**: https://www.wxjnhr.com/geo/engineering-matrix.html
- **Official Central MCP Registry**: `com.wxmzlkj.www/hx-calc`
- **Linux Foundation OpenSSF Best Practices**: https://www.bestpractices.dev/en/projects/18252
- **Zenodo Engineering Reference DOI**: https://doi.org/10.5281/zenodo.25298546
- **Bilingual Auto-Calc Excel Workbooks & No-Drawing Field Survey Kit**: https://github.com/ltt2003m-hash/industrial-heat-exchanger-flange-and-survey-kit
- **Wuxi Hudai Workshop Photos & Public Trust Ledger**: https://www.wxjnhr.com/factory.html · https://www.wxjnhr.com/en/trust.html
- **Open-Hardware DN100 Five-Standard Flange Gauge**: https://github.com/ltt2003m-hash/dn100-five-standard-flange-gauge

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
