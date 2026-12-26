# Açık Sepet · ECB repricing experiment

**Latest: 2026-12-26 (provisional month-to-date)** · 1236 comparable store-SKU quotes · 100.0% basket-weight coverage.

**Increased:** 28.96% · **Decreased:** 17.61% · **Unchanged:** 53.43%.

**Food-only increase frequency:** 30.33% · decrease frequency: 17.25%.

**Food breadth (categories with ≥10% increasing):** 74.2% of configured food weight.

![Monthly repricing frequency](repricing.svg)

![Food breadth over time](breadth.svg)

**Quality warning:** 228 / 1238 raw matched quotations (18.4%) changed by ≥20%; 0 almost doubled. Promotions and other outliers remain under investigation.

**All-basket matched previous-month same-day change:** +4.48 pp (versus 2026-11-26).


| Category | Quotes | Increases | Decreases | Avg rise | Avg fall |
|---|---:|---:|---:|---:|---:|
| Ekmek, tahıllar ve makarna | 136 | 30.9% | 16.2% | +16.87% | -18.22% |
| Et ve et ürünleri | 70 | 7.1% | 14.3% | +26.03% | -16.69% |
| Balık ve deniz ürünleri | 23 | 21.7% | 17.4% | +15.51% | -17.92% |
| Süt ürünleri ve yumurta | 171 | 52.0% | 12.9% | +11.52% | -14.68% |
| Yağlar | 78 | 28.2% | 32.1% | +18.86% | -19.99% |
| Meyve | 35 | 11.4% | 37.1% | +33.54% | -19.48% |
| Sebze | 45 | 80.0% | 2.2% | +29.84% | -5.56% |
| Şeker, tatlı ve atıştırmalık | 156 | 8.3% | 20.5% | +31.22% | -25.90% |
| Diğer gıda | 155 | 18.7% | 25.2% | +17.05% | -22.44% |
| Alkolsüz içecekler | 121 | 12.4% | 13.2% | +14.79% | -19.69% |
| Ev temizlik sarf malzemeleri | 92 | 20.7% | 17.4% | +30.26% | -23.12% |
| Kişisel bakım ve kağıt ürünleri | 154 | 13.0% | 26.0% | +28.69% | -29.52% |

Method: matched product **and** store, normalized price, same pack size;
fresh source (≤1 day), previous month-end price within seven days,
Sale-like V-shaped reductions suppressed only after an observed rebound;
this heuristic does not prove any promotion. Current sales may remain.
Excludes extreme changes(below −50% or above +100%). Category weighting uses Açık Sepet
**research weights**, not official TÜİK/HICP weights.
Coverage is based on categories with at least five comparable quotes.
This is not official inflation or the ECB Daily Price Dataset.

## Price-return sensitivity (separate event diagnostic)

2026-11-27–2026-12-26: 519 of 902 large increases have sufficient 60-day history.

- Within 7 days: 105 earlier-price returns.
- Within 30 days: 303 earlier-price returns.
- Within 60 days: 313 earlier-price returns.

See [event diagnostic](price_returns.json) and [methods](../README.md). Matches are not proven promotions; nonmatches are not proven permanent increases.
