# Açık Sepet · ECB repricing experiment

**Latest: 2026-12-24 (provisional month-to-date)** · 1245 comparable store-SKU quotes · 100.0% basket-weight coverage.

**Increased:** 28.59% · **Decreased:** 13.21% · **Unchanged:** 58.20%.

**Food-only increase frequency:** 29.60% · decrease frequency: 13.09%.

**Food breadth (categories with ≥10% increasing):** 83.1% of configured food weight.

![Monthly repricing frequency](repricing.svg)

![Food breadth over time](breadth.svg)

**Quality warning:** 219 / 1242 raw matched quotations (17.6%) changed by ≥20%; 0 almost doubled. Promotions and other outliers remain under investigation.

**All-basket matched previous-month same-day change:** +5.11 pp (versus 2026-11-24).


| Category | Quotes | Increases | Decreases | Avg rise | Avg fall |
|---|---:|---:|---:|---:|---:|
| Ekmek, tahıllar ve makarna | 133 | 30.1% | 15.8% | +16.01% | -18.40% |
| Et ve et ürünleri | 71 | 7.0% | 7.0% | +26.03% | -18.03% |
| Balık ve deniz ürünleri | 24 | 20.8% | 20.8% | +15.51% | -19.64% |
| Süt ürünleri ve yumurta | 168 | 53.0% | 11.3% | +11.59% | -18.16% |
| Yağlar | 78 | 26.9% | 30.8% | +16.36% | -20.03% |
| Meyve | 35 | 17.1% | 14.3% | +31.36% | -17.90% |
| Sebze | 46 | 69.6% | 2.2% | +30.09% | -5.56% |
| Şeker, tatlı ve atıştırmalık | 157 | 10.8% | 13.4% | +30.26% | -21.66% |
| Diğer gıda | 156 | 18.6% | 21.2% | +15.25% | -24.42% |
| Alkolsüz içecekler | 121 | 11.6% | 16.5% | +15.19% | -19.60% |
| Ev temizlik sarf malzemeleri | 93 | 23.7% | 8.6% | +27.01% | -22.37% |
| Kişisel bakım ve kağıt ürünleri | 163 | 14.7% | 23.9% | +22.97% | -30.64% |

Method: matched product **and** store, normalized price, same pack size;
fresh source (≤1 day), previous month-end price within seven days,
Sale-like V-shaped reductions suppressed only after an observed rebound;
this heuristic does not prove any promotion. Current sales may remain.
Excludes extreme changes(below −50% or above +100%). Category weighting uses Açık Sepet
**research weights**, not official TÜİK/HICP weights.
Coverage is based on categories with at least five comparable quotes.
This is not official inflation or the ECB Daily Price Dataset.

## Price-return sensitivity (separate event diagnostic)

2026-11-25–2026-12-24: 555 of 935 large increases have sufficient 60-day history.

- Within 7 days: 121 earlier-price returns.
- Within 30 days: 330 earlier-price returns.
- Within 60 days: 340 earlier-price returns.

See [event diagnostic](price_returns.json) and [methods](../README.md). Matches are not proven promotions; nonmatches are not proven permanent increases.
