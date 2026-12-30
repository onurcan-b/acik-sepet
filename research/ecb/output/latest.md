# Açık Sepet · ECB repricing experiment

**Latest: 2026-12-30 (provisional month-to-date)** · 1218 comparable store-SKU quotes · 100.0% basket-weight coverage.

**Increased:** 31.38% · **Decreased:** 16.53% · **Unchanged:** 52.09%.

**Food-only increase frequency:** 32.82% · decrease frequency: 16.27%.

**Food breadth (categories with ≥10% increasing):** 82.0% of configured food weight.

![Monthly repricing frequency](repricing.svg)

![Food breadth over time](breadth.svg)

**Quality warning:** 231 / 1217 raw matched quotations (19.0%) changed by ≥20%; 0 almost doubled. Promotions and other outliers remain under investigation.

**All-basket matched previous-month same-day change:** +6.40 pp (versus 2026-11-30).


| Category | Quotes | Increases | Decreases | Avg rise | Avg fall |
|---|---:|---:|---:|---:|---:|
| Ekmek, tahıllar ve makarna | 126 | 30.2% | 16.7% | +16.90% | -18.53% |
| Et ve et ürünleri | 68 | 19.1% | 10.3% | +19.66% | -19.27% |
| Balık ve deniz ürünleri | 24 | 20.8% | 20.8% | +15.51% | -23.22% |
| Süt ürünleri ve yumurta | 167 | 51.5% | 13.2% | +11.89% | -14.82% |
| Yağlar | 79 | 27.8% | 29.1% | +18.87% | -18.90% |
| Meyve | 34 | 8.8% | 35.3% | +19.27% | -18.59% |
| Sebze | 44 | 84.1% | 2.3% | +30.34% | -5.56% |
| Şeker, tatlı ve atıştırmalık | 158 | 8.9% | 19.0% | +30.80% | -25.99% |
| Diğer gıda | 150 | 18.0% | 25.3% | +15.63% | -22.31% |
| Alkolsüz içecekler | 122 | 20.5% | 11.5% | +15.50% | -19.72% |
| Ev temizlik sarf malzemeleri | 92 | 23.9% | 15.2% | +31.74% | -22.45% |
| Kişisel bakım ve kağıt ürünleri | 154 | 12.3% | 24.7% | +28.30% | -28.59% |

Method: matched product **and** store, normalized price, same pack size;
fresh source (≤1 day), previous month-end price within seven days,
Sale-like V-shaped reductions suppressed only after an observed rebound;
this heuristic does not prove any promotion. Current sales may remain.
Excludes extreme changes(below −50% or above +100%). Category weighting uses Açık Sepet
**research weights**, not official TÜİK/HICP weights.
Coverage is based on categories with at least five comparable quotes.
This is not official inflation or the ECB Daily Price Dataset.

## Price-return sensitivity (separate event diagnostic)

2026-12-01–2026-12-30: 509 of 877 large increases have sufficient 60-day history.

- Within 7 days: 111 earlier-price returns.
- Within 30 days: 293 earlier-price returns.
- Within 60 days: 302 earlier-price returns.

See [event diagnostic](price_returns.json) and [methods](../README.md). Matches are not proven promotions; nonmatches are not proven permanent increases.
