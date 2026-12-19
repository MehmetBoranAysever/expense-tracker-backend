# Expense Tracker Backend

Python ve SQLite kullanılarak geliştirilmiş temel bir harcama takip uygulaması (backend). Veriler yerel `expenses.db` dosyasında saklanır ve tüm sorgular SQL Injection'a karşı parametreli (`?`) olarak yazılmıştır.

## Özellikler

- **SQLite Veritabanı Bağlantısı:** `expenses` tablosunun otomatik oluşturulması (`init_db`)
- **CRUD İşlemleri:**
  - `add_expense(title, amount, category)` — Yeni harcama ekleme (`INSERT`)
  - `get_all_expenses()` — Tüm kayıtları listeleme (`SELECT`)
  - `update_expense(expense_id, title, amount, category)` — ID'ye göre harcama güncelleme (`UPDATE`)
  - `delete_expense(expense_id)` — ID'ye göre harcama silme (`DELETE`)
- **SQL Sorgu ve Analiz:**
  - `calculate_total()` — `SUM` ile toplam harcama hesaplama
  - `filter_by_category(category)` — `WHERE` ile kategoriye göre filtreleme

## Kullanılan Teknolojiler

- Python 3
- SQLite (`sqlite3` standart kütüphanesi — ek paket gerekmez)
- Git / GitHub

## Çalıştırma

Projeyi klonladıktan sonra ana klasörde şu komutu çalıştırmanız yeterlidir:

```bash
python main.py
```

*(Not: Yerel veritabanı dosyası `.gitignore` içinde `*.db` kuralıyla hariç tutulmuştur; ilk çalıştırmada otomatik olarak oluşturulur.)*

## Yol Haritası

- [x] SQLite bağlantısı ve temel CRUD işlemleri
- [x] `SUM` ve `WHERE` ile toplam ve kategori sorguları
- [ ] FastAPI ile REST API katmanı eklenmesi
- [ ] PostgreSQL geçişi
- [ ] Docker ile konteynerleştirme