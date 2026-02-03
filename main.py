import tkinter as tk
from tkinter import messagebox
import sqlite3
from datetime import datetime

# =================================================================
# 1. VERİTABANI İŞLEMLERİ (DATABASE LAYER)
# =================================================================

def veritabani_hazirla():
    """
    Uygulama ilk kez çalıştırıldığında SQLite veritabanını oluşturur.
    'kayitlar' tablosu; tarih, kilo, boy, bmi ve durum sütunlarını içerir.
    """
    conn = sqlite3.connect("bmi_kayitlari.db")
    cursor = conn.cursor()
    # SQL tablosu oluşturma (DBMS dersi pratiği için önemli)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS kayitlar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tarih TEXT,
            kilo REAL,
            boy REAL,
            bmi REAL,
            durum TEXT
        )
    """)
    conn.commit()
    conn.close()

def veriyi_kaydet(kilo, boy, bmi, durum):
    """
    Hesaplanan sonuçları zaman damgasıyla (timestamp) veritabanına işler.
    Parametreler: kilo(float), boy(float), bmi(float), durum(str)
    """
    conn = sqlite3.connect("bmi_kayitlari.db")
    cursor = conn.cursor()
    # Şu anki tarihi Yıl-Ay-Gün Saat:Dakika:Saniye formatında alır
    su_an = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # SQL INSERT komutu ile veriyi güvenli bir şekilde kaydeder
    cursor.execute("INSERT INTO kayitlar (tarih, kilo, boy, bmi, durum) VALUES (?, ?, ?, ?, ?)",
                   (su_an, kilo, boy, bmi, durum))
    conn.commit()
    conn.close()

def gecmisi_goster():
    """
    Veritabanındaki tüm kayıtları SELECT sorgusu ile çeker ve
    yeni bir pencerede liste şeklinde kullanıcıya sunar.
    """
    gecmis_pencere = tk.Toplevel(pencere)
    gecmis_pencere.title("Ölçüm Geçmişi")
    gecmis_pencere.geometry("500x400")

    conn = sqlite3.connect("bmi_kayitlari.db")
    cursor = conn.cursor()
    # SQL SELECT komutu ile verileri tersten (en yeni üste) çekiyoruz
    cursor.execute("SELECT tarih, kilo, boy, bmi, durum FROM kayitlar ORDER BY id DESC")
    kayitlar = cursor.fetchall()
    conn.close()

    tk.Label(gecmis_pencere, text="Kayıtlı BMI Geçmişiniz", font=("Arial", 12, "bold")).pack(pady=10)

    frame = tk.Frame(gecmis_pencere)
    frame.pack(fill="both", expand=True, padx=10, pady=5)

    scrollbar = tk.Scrollbar(frame)
    scrollbar.pack(side="right", fill="y")

    liste = tk.Listbox(frame, width=60, height=15, yscrollcommand=scrollbar.set, font=("Courier New", 9))
    liste.pack(side="left", fill="both", expand=True)
    scrollbar.config(command=liste.yview)

    if not kayitlar:
        liste.insert(tk.END, "Henüz kayıt bulunamadı.")
    else:
        liste.insert(tk.END, f"{'Tarih':<20} | {'BMI':<6} | {'Durum'}")
        liste.insert(tk.END, "-" * 50)
        for satir in kayitlar:
            tarih, kilo, boy, bmi, durum = satir
            liste.insert(tk.END, f"{tarih:<20} | {bmi:<6} | {durum}")

# =================================================================
# 2. HESAPLAMA MANTIĞI (BUSINESS LOGIC)
# =================================================================

def bmi_hesapla(kilo, boy):
    """
    Standart BMI formülünü (kg / m^2) uygular ve virgülden sonra 2 basamak döner.
    """
    return round(kilo / (boy ** 2), 2)

def durum_belirle(bmi):
    """
    Dünya Sağlık Örgütü standartlarına göre BMI değerini kategorize eder.
    """
    if bmi < 18.5: return "Zayıf"
    elif 18.5 <= bmi < 24.9: return "Normal"
    elif 25 <= bmi < 29.9: return "Fazla Kilolu"
    else: return "Obez"

# =================================================================
# 3. KULLANICI ETKİLEŞİMİ (CONTROLLER)
# =================================================================

def calistir():
    """
    Arayüzdeki butona tıklandığında tetiklenir. Girişleri kontrol eder,
    hesaplamaları başlatır ve sonucu hem ekrana basar hem de SQL'e kaydeder.
    """
    try:
        # Arayüzdeki (Entry) kutucuklardan verileri alıp sayıya çevirir
        kilo = float(entry_kilo.get())
        boy = float(entry_boy.get())
        
        # Mantık fonksiyonlarını çağırır
        skor = bmi_hesapla(kilo, boy)
        durum = durum_belirle(skor)
        
        # Sonucu arayüzdeki etikete (label) yazdırır
        label_sonuc.config(text=f"BMI: {skor}\nDurum: {durum}", fg="#1a73e8")
        
        # Veriyi kalıcı olarak SQL veritabanına saklar
        veriyi_kaydet(kilo, boy, skor, durum)
        print(f"Sistem: {skor} değeri başarıyla veritabanına işlendi.")
        
    except ValueError:
        # Sayı yerine harf girilmesi durumunda hata penceresi gösterir
        messagebox.showerror("Giriş Hatası", "Lütfen sadece sayısal değerler girin (Örn: 70, 1.75)")
    except ZeroDivisionError:
        # Boyun 0 girilmesi durumunda matematiksel hatayı önler
        messagebox.showerror("Matematik Hatası", "Boy değeri 0 olamaz!")

# =================================================================
# 4. ARAYÜZ TASARIMI (UI LAYER)
# =================================================================

# Uygulama ayağa kalkarken veritabanı kontrolünü yapar
veritabani_hazirla()

pencere = tk.Tk()
pencere.title("BMI Takip Sistemi - Mühendislik Portfolyosu")
pencere.geometry("350x480")
pencere.configure(padx=20, pady=20)

# Başlık ve Giriş Alanları
tk.Label(pencere, text="Kilo (kg):", font=("Arial", 10, "bold")).pack(pady=5)
entry_kilo = tk.Entry(pencere, font=("Arial", 12), justify='center')
entry_kilo.pack(pady=5)

tk.Label(pencere, text="Boy (metre, örn: 1.75):", font=("Arial", 10, "bold")).pack(pady=5)
entry_boy = tk.Entry(pencere, font=("Arial", 12), justify='center')
entry_boy.pack(pady=5)

# İşlem Butonu
btn_hesapla = tk.Button(pencere, text="HESAPLA VE KAYDET", command=calistir, 
                        bg="#2ecc71", fg="white", font=("Arial", 11, "bold"), 
                        padx=10, pady=10, cursor="hand2")
btn_hesapla.pack(pady=30)

# Sonuç Gösterge Alanı
label_sonuc = tk.Label(pencere, text="Veri bekleniyor...", font=("Arial", 12, "italic"), fg="gray")
label_sonuc.pack(pady=10)

# Geçmişi Göster Butonu
btn_gecmis = tk.Button(pencere, text="GEÇMİŞİ GÖRÜNTÜLE", command=gecmisi_goster, 
                        bg="#3498db", fg="white", font=("Arial", 10, "bold"), 
                        padx=5, pady=5, cursor="hand2")
btn_gecmis.pack(pady=10)

# Uygulamanın çalışır kalmasını sağlayan döngü
pencere.mainloop()