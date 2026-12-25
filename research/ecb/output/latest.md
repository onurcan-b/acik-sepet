# Açık Sepet · ECB repricing experiment

**Latest: 2026-12-25 (provisional month-to-date)** · 1245 comparable store-SKU quotes · 100.0% basket-weight coverage.

**Increased:** 28.95% · **Decreased:** 15.83% · **Unchanged:** 55.22%.

**Food-only increase frequency:** 30.25% · decrease frequency: 15.63%.

**Food breadth (categories with ≥10% increasing):** 74.2% of configured food weight.

![Monthly repricing frequency](repricing.svg)

![Food breadth over time](breadth.svg)

**Quality warning:** 223 / 1242 raw matched quotations (18.0%) changed by ≥20%; 0 almost doubled. Promotions and other outliers remain under investigation.

**All-basket matched previous-month same-day change:** +3.45 pp (versus 2026-11-25).


| Category | Quotes | Increases | Decreases | Avg rise | Avg fall |
|---|---:|---:|---:|---:|---:|
| Ekmek, tahıllar ve makarna | 135 | 30.4% | 14.1% | +16.24% | -18.43% |
| Et ve et ürünleri | 71 | 7.0% | 12.7% | +26.03% | -16.82% |
| Balık ve deniz ürünleri | 23 | 21.7% | 17.4% | +15.51% | -17.92% |
| Süt ürünleri ve yumurta | 167 | 50.9% | 13.8% | +11.62% | -15.56% |
| Yağlar | 80 | 26.2% | 33.8% | +16.36% | -20.41% |
| Meyve | 35 | 17.1% | 25.7% | +31.36% | -18.99% |
| Sebze | 49 | 77.6% | 2.0% | +31.85% | -5.56% |
| Şeker, tatlı ve atıştırmalık | 154 | 9.7% | 18.2% | +29.63% | -23.78% |
| Diğer gıda | 155 | 18.7% | 23.9% | +15.25% | -22.90% |
| Alkolsüz içecekler | 122 | 12.3% | 13.9% | +14.79% | -18.75% |
| Ev temizlik sarf malzemeleri | 93 | 20.4% | 15.1% | +30.26% | -22.51% |
| Kişisel bakım ve kağıt ürünleri | 161 | 14.9% | 21.7% | +22.97% | -27.49% |

Method: matched product **and** store, normalized price, same pack size;
fresh source (≤1 day), previous month-end price within seven days,
Sale-like V-shaped reductions suppressed only after an observed rebound;
this heuristic does not prove any promotion. Current sales may remain.
Excludes extreme changes(below −50% or above +100%). Category weighting uses Açık Sepet
**research weights**, not official TÜİK/HICP weights.
Coverage is based on categories with at least five comparable quotes.
This is not official inflation or the ECB Daily Price Dataset.

## Price-return sensitivity (separate event diagnostic)

2026-11-26–2026-12-25: 513 of 888 large increases have sufficient 60-day history.

- Within 7 days: 104 earlier-price returns.
- Within 30 days: 297 earlier-price returns.
- Within 60 days: 307 earlier-price returns.

See [event diagnostic](price_returns.json) and [methods](../README.md). Matches are not proven promotions; nonmatches are not proven permanent increases.
