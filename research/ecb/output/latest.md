# Açık Sepet · ECB repricing experiment

**Latest: 2027-01-01 (provisional month-to-date)** · 2072 comparable store-SKU quotes · 100.0% basket-weight coverage.

**Increased:** 2.03% · **Decreased:** 0.55% · **Unchanged:** 97.43%.

**Food-only increase frequency:** 2.16% · decrease frequency: 0.54%.

**Food breadth (categories with ≥10% increasing):** 0.0% of configured food weight.

![Monthly repricing frequency](repricing.svg)

![Food breadth over time](breadth.svg)

**Quality warning:** 47 / 2073 raw matched quotations (2.3%) changed by ≥20%; 0 almost doubled. Promotions and other outliers remain under investigation.

**All-basket matched previous-month same-day change:** -3.76 pp (versus 2026-12-01).


| Category | Quotes | Increases | Decreases | Avg rise | Avg fall |
|---|---:|---:|---:|---:|---:|
| Ekmek, tahıllar ve makarna | 219 | 6.4% | 1.8% | +29.46% | -10.37% |
| Et ve et ürünleri | 126 | 1.6% | 0.0% | +20.44% | — |
| Balık ve deniz ürünleri | 40 | 0.0% | 0.0% | — | — |
| Süt ürünleri ve yumurta | 264 | 1.9% | 0.8% | +18.92% | -11.98% |
| Yağlar | 120 | 2.5% | 1.7% | +37.08% | -2.63% |
| Meyve | 38 | 0.0% | 0.0% | — | — |
| Sebze | 58 | 0.0% | 0.0% | — | — |
| Şeker, tatlı ve atıştırmalık | 245 | 3.7% | 0.0% | +31.14% | — |
| Diğer gıda | 215 | 1.4% | 0.5% | +18.24% | -10.79% |
| Alkolsüz içecekler | 248 | 0.4% | 0.0% | +14.29% | — |
| Ev temizlik sarf malzemeleri | 208 | 1.0% | 1.0% | +33.34% | -32.13% |
| Kişisel bakım ve kağıt ürünleri | 291 | 1.0% | 0.0% | +18.15% | — |

Method: matched product **and** store, normalized price, same pack size;
fresh source (≤1 day), previous month-end price within seven days,
Sale-like V-shaped reductions suppressed only after an observed rebound;
this heuristic does not prove any promotion. Current sales may remain.
Excludes extreme changes(below −50% or above +100%). Category weighting uses Açık Sepet
**research weights**, not official TÜİK/HICP weights.
Coverage is based on categories with at least five comparable quotes.
This is not official inflation or the ECB Daily Price Dataset.

## Price-return sensitivity (separate event diagnostic)

2026-12-03–2027-01-01: 463 of 801 large increases have sufficient 60-day history.

- Within 7 days: 94 earlier-price returns.
- Within 30 days: 267 earlier-price returns.
- Within 60 days: 284 earlier-price returns.

See [event diagnostic](price_returns.json) and [methods](../README.md). Matches are not proven promotions; nonmatches are not proven permanent increases.
