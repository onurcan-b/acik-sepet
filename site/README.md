# Açık Sepet web paneli

Mevcut v0.4 sonuçlarını gösteren, sunucusuz ve bağımlılıksız bir statik panel.
Veri toplama, panel, ağırlık veya tarihsel endeks hesabına müdahale etmez.

## Yerel önizleme

```sh
python -m unittest discover -s site/tests -v
python site/build.py --output /tmp/acik-sepet-site
python -m http.server 8000 --directory /tmp/acik-sepet-site
```

http://localhost:8000 adresini açın. Derleme bir kez mevcut çıktılardan yapılır;
yeni veri toplamaz. Site `data.json` içinde yalnızca yayımlanmış toplulaştırılmış
endeksleri, son gün kategori/ürün istatistiklerini ve seçilmiş kalite alanlarını
barındırır; snapshot, ham market fiyatları ve depot kimlikleri siteye kopyalanmaz.

## GitHub Pages

PR birleştirildikten önce veya sonra, GitHub **Settings → Pages → Build and
deployment → Source: GitHub Actions** seçilmelidir. Varsa mevcut Pages ayarlarını
değiştirmeden önce kontrol edin. Ardından **Açık Sepet Pages** iş akışı elle
başlatılabilir. Adres: https://onurcan-b.github.io/acik-sepet/

Site daha sonra başarılı günlük yayınlar ve başarısız taramalardan sonra
kaydedilmiş durum raporlarını, toplayıcının tamamlanması üzerine tekrar derler.
Bot'un `GITHUB_TOKEN` ile yaptığı veri commitleri sıradan push tetikleyicisine
güvenilerek yayımlanmaz; workflow_run bunu sağlar. PR'lar derlenip test edilir,
yayımlanmaz. Site yayını ayrı bir iş akışıdır; depo verileri veya toplayıcının
sonuçları değiştirilmez.

Kaynak veri koşullarını ve [NOTICE](../NOTICE.md) notunu koruyun. Başlık endeksinin
%90 kapsam ve güncellik eşikleri operasyoneldir, ulusal temsiliyet garantisi değildir.

## ECB-esinli araştırma bölümü

Web paneli, üretim endeksinden ayrı bir deneysel gösterge bölümü içerir. Kaynak
`research/ecb-repricing` dalının `research/ecb/output` dizinindeki **yalnızca**
türetilmiş CSV/JSON metrikleridir. Üretim metodolojisi veya araştırma kodu
birleştirilmez ve ek API çağrısı yapılmaz. Ayrı araştırma iş akışı
`ECB Repricing Research (offline)` tamamlanınca Pages yeniden yayınlanır.
Araştırma çıktısı eksik/uyumsuzsa ana endeks yayınlanır ve araştırma bölümü veri
yok uyarısı gösterir.

Yerelde gerçek araştırma sonuçlarıyla derlemek için:

```sh
python site/build.py --research-dir /path/to/research/ecb/output --output /tmp/acik-sepet-site
```

Her iki veri setinin gözlem tarihi ayrı gösterilir; araştırma payları önceki ay
sonuna göre hesaplanan deneysel fiyat değiştirme sıklığıdır, TÜFE tahmini değildir.
