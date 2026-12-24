# Açık Sepet · ECB repricing experiment

**Latest: 2026-12-23 (provisional month-to-date)** · 1260 comparable store-SKU quotes · 100.0% basket-weight coverage.

**Increased:** 28.63% · **Decreased:** 12.69% · **Unchanged:** 58.68%.

**Food-only increase frequency:** 29.74% · decrease frequency: 12.47%.

**Food breadth (categories with ≥10% increasing):** 83.1% of configured food weight.

![Monthly repricing frequency](repricing.svg)

![Food breadth over time](breadth.svg)

**Quality warning:** 221 / 1257 raw matched quotations (17.6%) changed by ≥20%; 0 almost doubled. Promotions and other outliers remain under investigation.

**All-basket matched previous-month same-day change:** +4.83 pp (versus 2026-11-23).


| Category | Quotes | Increases | Decreases | Avg rise | Avg fall |
|---|---:|---:|---:|---:|---:|
| Ekmek, tahıllar ve makarna | 133 | 30.1% | 15.8% | +16.01% | -18.40% |
| Et ve et ürünleri | 72 | 8.3% | 8.3% | +30.03% | -17.33% |
| Balık ve deniz ürünleri | 25 | 24.0% | 16.0% | +14.78% | -23.62% |
| Süt ürünleri ve yumurta | 172 | 52.9% | 10.5% | +11.92% | -17.65% |
| Yağlar | 79 | 27.8% | 29.1% | +15.87% | -20.48% |
| Meyve | 35 | 17.1% | 11.4% | +31.36% | -17.92% |
| Sebze | 49 | 67.3% | 2.0% | +30.69% | -5.56% |
| Şeker, tatlı ve atıştırmalık | 159 | 10.7% | 13.2% | +30.26% | -21.66% |
| Diğer gıda | 156 | 17.9% | 21.2% | +14.38% | -24.42% |
| Alkolsüz içecekler | 121 | 12.4% | 14.9% | +14.37% | -19.16% |
| Ev temizlik sarf malzemeleri | 93 | 22.6% | 8.6% | +28.00% | -22.37% |
| Kişisel bakım ve kağıt ürünleri | 166 | 14.5% | 24.7% | +22.97% | -30.49% |

Method: matched product **and** store, normalized price, same pack size;
fresh source (≤1 day), previous month-end price within seven days,
Sale-like V-shaped reductions suppressed only after an observed rebound;
this heuristic does not prove any promotion. Current sales may remain.
Excludes extreme changes(below −50% or above +100%). Category weighting uses Açık Sepet
**research weights**, not official TÜİK/HICP weights.
Coverage is based on categories with at least five comparable quotes.
This is not official inflation or the ECB Daily Price Dataset.

## Price-return sensitivity (separate event diagnostic)

2026-11-24–2026-12-23: 555 of 932 large increases have sufficient 60-day history.

- Within 7 days: 121 earlier-price returns.
- Within 30 days: 330 earlier-price returns.
- Within 60 days: 340 earlier-price returns.

See [event diagnostic](price_returns.json) and [methods](../README.md). Matches are not proven promotions; nonmatches are not proven permanent increases.
