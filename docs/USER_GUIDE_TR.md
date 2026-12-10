# GraviTech Suite | Kullanım kılavuzu

[Canlı uygulama](https://gravitech-suite.onrender.com/) · [English](USER_GUIDE_EN.md)

## 1. Başlangıç
Siteyi açın. Ücretsiz sunucu ilk istekte geç yanıt verebilir. Üst menüden EN/TR ile dil seçin; dil değişimi sayfayı yeniler.

## 2. Hareket
Dünya, Mars veya Ay seçin. Kütle (kg), yukarı yönlü kuvvet (N), başlangıç yüksekliği (m), hız (m/s) ve süreyi (s) girin. Simülasyonu çalıştırın. Net ivme, son hız ve yükseklik ile zaman grafiklerini inceleyin.
Örnek: Dünya, 100 kg, 981 N, 10 m, 0 m/s, 10 s → 0 m/s², 0 m/s, 10 m. Model a=F/m−g bağıntısını kullanır.

## 3. Termal
Güç, ısı kayıp oranı, ısıl kapasite, soğutma katsayısı, ortam ve başlangıç sıcaklığı ile süreyi girin. Termal hesapla düğmesine basın.
Örnek: 10000 W, 0.2, 10000 J/K, 0 W/K, 20 °C, 20 °C, 60 s → 32 °C, 0.1667 kWh, 120 kJ ısı. Güç ile itki bağımsız varsayılır.

## 4. 3D Lab
Önce hareket simülasyonu çalıştırın, sonra 3D Lab sekmesine geçin. Oynat/duraklat, zaman kaydırıcısı ve başa dön düğmelerini kullanın. Görsel ölçek gerçek araç boyutunu temsil etmez. WebGL ve internet bağlantısı gerekir.

## 5. Veri ve AI
1–1000 deney ve bir seed seçip CSV indirin. Aynı seed aynı veri setini üretir. AI tahmini için hareket ve termal formlarındaki kütle, kuvvet, gezegen, güç, kayıp, soğutma ve hareket süresi kullanılır. Örnek: 100 kg, 981 N, 10000 W, 0.2, 50 W/K, 10 s. Eğitim aralığı dışındaki değerler reddedilir. MAE ve RMSE düşük, R² yüksek olduğunda sentetik referansa uyum daha iyidir; gerçek donanım doğrulaması değildir.

## 6. Analiz ve rapor
Gezegen ve zemin teması filtrelerini seçin, Analiz et düğmesine basın. İki deney seçerek farkları karşılaştırın. PDF veya CSV indirin. Son 100 hareket deneyi kapsanır; rapor başlıkları İngilizcedir.

## 7. Sorun giderme ve veri güvenliği
API hatasında giriş sınırlarını kontrol edin. 3D açılmazsa WebGL ve CDN erişimini kontrol edin. Ücretsiz sunucuda AI işlemi yavaş olabilir. Kayıtlar ortak ve geçicidir; gizli veri girmeyin, önemli sonuçları dışa aktarın. Dil değişiminden önce tamamlanmamış girişleri not edin.

Bu platform klasik mekanik ve varsayımsal termal modeller kullanır; antigravite, yörünge veya gerçek donanım doğrulaması değildir.
