# Açık Sepet · ECB repricing experiment

**Latest: 2026-12-31 (provisional month-to-date)** · 1205 comparable store-SKU quotes · 100.0% basket-weight coverage.

**Increased:** 31.91% · **Decreased:** 16.10% · **Unchanged:** 51.99%.

**Food-only increase frequency:** 33.41% · decrease frequency: 15.78%.

**Food breadth (categories with ≥10% increasing):** 82.0% of configured food weight.

![Monthly repricing frequency](repricing.svg)

![Food breadth over time](breadth.svg)

**Quality warning:** 223 / 1203 raw matched quotations (18.5%) changed by ≥20%; 0 almost doubled. Promotions and other outliers remain under investigation.

**All-basket matched previous-month same-day change:** +6.93 pp (versus 2026-11-30).


| Category | Quotes | Increases | Decreases | Avg rise | Avg fall |
|---|---:|---:|---:|---:|---:|
| Ekmek, tahıllar ve makarna | 127 | 29.9% | 16.5% | +16.90% | -18.53% |
| Et ve et ürünleri | 67 | 19.4% | 10.4% | +19.66% | -19.27% |
| Balık ve deniz ürünleri | 25 | 20.0% | 20.0% | +15.51% | -23.22% |
| Süt ürünleri ve yumurta | 164 | 52.4% | 12.8% | +11.86% | -14.96% |
| Yağlar | 79 | 32.9% | 24.1% | +16.75% | -17.18% |
| Meyve | 33 | 9.1% | 36.4% | +19.27% | -18.32% |
| Sebze | 44 | 84.1% | 2.3% | +30.88% | -5.56% |
| Şeker, tatlı ve atıştırmalık | 156 | 9.0% | 18.6% | +30.80% | -26.38% |
| Diğer gıda | 145 | 18.6% | 25.5% | +15.63% | -22.18% |
| Alkolsüz içecekler | 120 | 21.7% | 9.2% | +15.01% | -17.75% |
| Ev temizlik sarf malzemeleri | 92 | 23.9% | 15.2% | +31.74% | -22.45% |
| Kişisel bakım ve kağıt ürünleri | 153 | 12.4% | 24.8% | +28.30% | -28.59% |

Method: matched product **and** store, normalized price, same pack size;
fresh source (≤1 day), previous month-end price within seven days,
Sale-like V-shaped reductions suppressed only after an observed rebound;
this heuristic does not prove any promotion. Current sales may remain.
Excludes extreme changes(below −50% or above +100%). Category weighting uses Açık Sepet
**research weights**, not official TÜİK/HICP weights.
Coverage is based on categories with at least five comparable quotes.
This is not official inflation or the ECB Daily Price Dataset.

## Price-return sensitivity (separate event diagnostic)

2026-12-02–2026-12-31: 484 of 815 large increases have sufficient 60-day history.

- Within 7 days: 105 earlier-price returns.
- Within 30 days: 276 earlier-price returns.
- Within 60 days: 284 earlier-price returns.

See [event diagnostic](price_returns.json) and [methods](../README.md). Matches are not proven promotions; nonmatches are not proven permanent increases.
