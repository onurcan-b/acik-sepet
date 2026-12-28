# Açık Sepet · ECB repricing experiment

**Latest: 2026-12-28 (provisional month-to-date)** · 1232 comparable store-SKU quotes · 100.0% basket-weight coverage.

**Increased:** 28.79% · **Decreased:** 17.26% · **Unchanged:** 53.94%.

**Food-only increase frequency:** 30.08% · decrease frequency: 16.85%.

**Food breadth (categories with ≥10% increasing):** 65.2% of configured food weight.

![Monthly repricing frequency](repricing.svg)

![Food breadth over time](breadth.svg)

**Quality warning:** 226 / 1235 raw matched quotations (18.3%) changed by ≥20%; 0 almost doubled. Promotions and other outliers remain under investigation.

**All-basket matched previous-month same-day change:** +3.88 pp (versus 2026-11-28).


| Category | Quotes | Increases | Decreases | Avg rise | Avg fall |
|---|---:|---:|---:|---:|---:|
| Ekmek, tahıllar ve makarna | 132 | 31.8% | 15.2% | +16.87% | -18.25% |
| Et ve et ürünleri | 70 | 8.6% | 12.9% | +30.03% | -16.69% |
| Balık ve deniz ürünleri | 23 | 21.7% | 17.4% | +15.51% | -17.92% |
| Süt ürünleri ve yumurta | 167 | 50.3% | 12.6% | +11.74% | -14.23% |
| Yağlar | 80 | 26.2% | 32.5% | +19.50% | -19.03% |
| Meyve | 34 | 8.8% | 38.2% | +24.51% | -19.05% |
| Sebze | 44 | 79.5% | 2.3% | +29.68% | -5.56% |
| Şeker, tatlı ve atıştırmalık | 156 | 9.0% | 19.9% | +30.80% | -25.96% |
| Diğer gıda | 153 | 18.3% | 26.1% | +16.48% | -22.83% |
| Alkolsüz içecekler | 125 | 12.8% | 12.0% | +16.25% | -19.12% |
| Ev temizlik sarf malzemeleri | 93 | 21.5% | 17.2% | +31.02% | -23.12% |
| Kişisel bakım ve kağıt ürünleri | 155 | 12.9% | 26.5% | +28.69% | -29.58% |

Method: matched product **and** store, normalized price, same pack size;
fresh source (≤1 day), previous month-end price within seven days,
Sale-like V-shaped reductions suppressed only after an observed rebound;
this heuristic does not prove any promotion. Current sales may remain.
Excludes extreme changes(below −50% or above +100%). Category weighting uses Açık Sepet
**research weights**, not official TÜİK/HICP weights.
Coverage is based on categories with at least five comparable quotes.
This is not official inflation or the ECB Daily Price Dataset.

## Price-return sensitivity (separate event diagnostic)

2026-11-29–2026-12-28: 491 of 862 large increases have sufficient 60-day history.

- Within 7 days: 104 earlier-price returns.
- Within 30 days: 283 earlier-price returns.
- Within 60 days: 292 earlier-price returns.

See [event diagnostic](price_returns.json) and [methods](../README.md). Matches are not proven promotions; nonmatches are not proven permanent increases.
