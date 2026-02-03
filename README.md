# 📊 BMI Tracking System (Vücut Kitle İndeksi Takip Sistemi)

Bu uygulama, kullanıcıların fiziksel verilerini analiz ederek sağlık takibi yapmalarına olanak tanıyan, Python tabanlı bir masaüstü yazılımıdır. Modern bir arayüz ve kalıcı veri depolama çözümü ile entegre bir kullanıcı deneyimi sunar.

## ✨ Temel Özellikler
* **Etkileşimli Kullanıcı Arayüzü:** Python `Tkinter` framework'ü ile tasarlanmış, kullanımı kolay ve hızlı arayüz.
* **Kalıcı Veri Depolama (SQL):** Tüm kullanıcı ölçümleri yerel bir `SQLite` veritabanında, zaman damgalarıyla birlikte güvenli bir şekilde saklanır.
* **Dinamik Raporlama:** "Geçmişi Görüntüle" özelliği sayesinde tüm eski kayıtlara anında erişim ve karşılaştırma imkanı.
* **Gelişmiş Hata Yönetimi:** Geçersiz veri girişlerini (string girişleri, matematiksel hatalar vb.) denetleyen sağlam bir altyapı.

## 🛠️ Teknik Altyapı
* **Geliştirme Dili:** Python 3.10+
* **Arayüz Kütüphanesi:** Tkinter (GUI)
* **Veritabanı:** SQLite3 (RDBMS)
* **Mimari:** Modüler Fonksiyonel Yapı

## 🚀 Kurulum ve Kullanım
1. Bu depoyu (repository) bilgisayarınıza indirin veya klonlayın.
2. `main.py` dosyasını Python ile çalıştırın.
3. Uygulama ilk açılışta gerekli veritabanı dosyalarını (`bmi_kayitlari.db`) otomatik olarak yapılandıracaktır.

## 📂 Proje Yapısı
* `main.py`: Uygulamanın tüm mantığını ve arayüzünü içeren ana dosya.
* `bmi_kayitlari.db`: Kullanıcı verilerinin tutulduğu ilişkisel veritabanı.
* `README.md`: Proje dokümantasyonu.