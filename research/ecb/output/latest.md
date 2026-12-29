# Açık Sepet · ECB repricing experiment

**Latest: 2026-12-29 (provisional month-to-date)** · 1225 comparable store-SKU quotes · 100.0% basket-weight coverage.

**Increased:** 31.35% · **Decreased:** 16.29% · **Unchanged:** 52.36%.

**Food-only increase frequency:** 32.80% · decrease frequency: 15.98%.

**Food breadth (categories with ≥10% increasing):** 82.0% of configured food weight.

![Monthly repricing frequency](repricing.svg)

![Food breadth over time](breadth.svg)

**Quality warning:** 234 / 1223 raw matched quotations (19.1%) changed by ≥20%; 0 almost doubled. Promotions and other outliers remain under investigation.

**All-basket matched previous-month same-day change:** +6.62 pp (versus 2026-11-29).


| Category | Quotes | Increases | Decreases | Avg rise | Avg fall |
|---|---:|---:|---:|---:|---:|
| Ekmek, tahıllar ve makarna | 129 | 32.6% | 15.5% | +16.87% | -18.25% |
| Et ve et ürünleri | 68 | 17.6% | 8.8% | +20.50% | -20.01% |
| Balık ve deniz ürünleri | 24 | 20.8% | 16.7% | +15.51% | -17.92% |
| Süt ürünleri ve yumurta | 165 | 52.7% | 12.7% | +11.74% | -14.23% |
| Yağlar | 79 | 26.6% | 30.4% | +19.50% | -19.00% |
| Meyve | 34 | 5.9% | 38.2% | +14.84% | -19.05% |
| Sebze | 45 | 84.4% | 2.2% | +29.68% | -5.56% |
| Şeker, tatlı ve atıştırmalık | 155 | 9.0% | 19.4% | +30.80% | -26.24% |
| Diğer gıda | 153 | 18.3% | 26.1% | +16.48% | -22.27% |
| Alkolsüz içecekler | 125 | 19.2% | 11.2% | +15.52% | -19.13% |
| Ev temizlik sarf malzemeleri | 92 | 23.9% | 15.2% | +31.74% | -22.45% |
| Kişisel bakım ve kağıt ürünleri | 156 | 12.2% | 25.0% | +28.30% | -28.88% |

Method: matched product **and** store, normalized price, same pack size;
fresh source (≤1 day), previous month-end price within seven days,
Sale-like V-shaped reductions suppressed only after an observed rebound;
this heuristic does not prove any promotion. Current sales may remain.
Excludes extreme changes(below −50% or above +100%). Category weighting uses Açık Sepet
**research weights**, not official TÜİK/HICP weights.
Coverage is based on categories with at least five comparable quotes.
This is not official inflation or the ECB Daily Price Dataset.

## Price-return sensitivity (separate event diagnostic)

2026-11-30–2026-12-29: 514 of 888 large increases have sufficient 60-day history.

- Within 7 days: 116 earlier-price returns.
- Within 30 days: 298 earlier-price returns.
- Within 60 days: 307 earlier-price returns.

See [event diagnostic](price_returns.json) and [methods](../README.md). Matches are not proven promotions; nonmatches are not proven permanent increases.
