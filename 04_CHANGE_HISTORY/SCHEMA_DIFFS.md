# Şema Değişiklik Günlüğü (otomatik)

> `tools/schema_diff.py` üretir; en yeni kayıt en üstte. Kaynak: `02_DATABASE_SCHEMA/history/` altındaki INVENTORY anlık görüntüleri.
> Burası yalnızca **ne değiştiğini** gösterir. Değişikliğin **nedeni ve onayı** Baserow `SYS-004` ve `CHANGELOG.md` içindedir.
> Tablo ve alanlar Baserow ID'siyle eşlenir (yeniden adlandırma, silip yeniden oluşturmadan ayrılır). Formül etkisi regex ile çıkarılır; kaçırma olabilir.

<!-- KAYITLAR (en yeni üstte) -->

## 2026-12-03T08:29:21+03:00 → 2026-12-28T11:00:56+03:00

Şema özeti: `0f3f03db8167` → `d502bee6ec8a`

| Sayı | Önce | Sonra |
|---|---|---|
| Tablo | 50 | 55 |
| Alan | 1018 | 1118 |
| İlişki alanı | 235 | 257 |
| Formül | 91 | 91 |

Özet: 5 tablo eklendi, 4 formül değişti, 42 alan eklendi, 5 seçenek listesi değişti

### Belgeler

- `Dosya Kontrolü`: **formül değişti**
  ```
  önce : if(count(field('Dosya')) = 0, if(totext(field('Durum')) = 'Tamam', 'HATA: Tamam ama dosya yok', 'DOSYA BEKLENİYOR'), if(totext(field('Durum')) = 'Tamam', 'OK', 'DOSYA VAR – DURUM TAMAMLANMADI'))
  sonra: if(count(field('Dosya')) = 0 && isblank(trim(field('Drive Linki'))), if(totext(field('Durum')) = 'Tamam', 'HATA: Tamam ama dosya yok', 'DOSYA BEKLENİYOR'), if(totext(field('Durum')) = 'Tamam', 'OK', 'DOSYA VAR – DURUM TAMAMLANMADI'))
  ```
- `Gerekli Eksik`: **formül değişti**
  ```
  önce : if(field('Geçerli mi') && (totext(field('Durum')) != 'Tamam' || count(field('Dosya')) = 0), 1, 0)
  sonra: if(field('Geçerli mi') && (totext(field('Durum')) != 'Tamam' || (count(field('Dosya')) = 0 && isblank(trim(field('Drive Linki'))))), 1, 0)
  ```
  - Olası etki (1 formül): Projeler.Eksik Belge Sayısı
- `Gerekli Tamam`: **formül değişti**
  ```
  önce : if(field('Geçerli mi') && totext(field('Durum')) = 'Tamam' && count(field('Dosya')) > 0, 1, 0)
  sonra: if(field('Geçerli mi') && totext(field('Durum')) = 'Tamam' && (count(field('Dosya')) > 0 || not(isblank(trim(field('Drive Linki'))))), 1, 0)
  ```

### Ekipman Lotları

- `Birim`: **alan eklendi** — `single_select`

### Firmalar

- `Proje Tarafları`: **alan eklendi** — `link_row` → `Proje Tarafları`

### Gümrük İşlemleri

- `Tür`: **seçenek listesi değişti** — eklenen: `İhracat Beyannamesi (Genel)`, `İthalat Beyannamesi (Genel)`, `Transit Beyannamesi`
- `Ülke`: **alan eklendi** — `text`

### KNW-001 | Konular

- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`
- `Son Değişiklik Zamanı`: **alan eklendi** — `last_modified`

### KNW-002 | AI Görüşleri

- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`
- `Son Değişiklik Zamanı`: **alan eklendi** — `last_modified`

### KNW-003 | İlişkiler

- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`
- `Son Değişiklik Zamanı`: **alan eklendi** — `last_modified`

### KNW-004 | Kaynaklar

- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`
- `Son Değişiklik Zamanı`: **alan eklendi** — `last_modified`

### KNW-005 | Düğümler

- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`
- `Son Değişiklik Zamanı`: **alan eklendi** — `last_modified`

### KNW-006 | Kenarlar

- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`
- `Son Değişiklik Zamanı`: **alan eklendi** — `last_modified`

### KNW-007 | Tarama Kayıtları

- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`

### Krediler

- `Tür`: **seçenek listesi değişti** — eklenen: `LC (Akreditif)`, `SBLC`, `Banka Nakit Kredisi`, `Leasing Finansmanı`, `Özkaynak`

### Kur Takibi

- `Alınma Tarihi`: **alan eklendi** — `date`
- `Geçerlilik Tarihi`: **alan eklendi** — `date`
- `Kaynak`: **alan eklendi** — `text`
- `Kur Türü`: **alan eklendi** — `single_select`
- `Kur Çifti`: **seçenek listesi değişti** — eklenen: `USD/RUB`, `USD/TRY`, `EUR/TRY`

### Proje Dalları

- **tablo eklendi** — 9 alanla eklendi

### Proje Tarafları

- **tablo eklendi** — 10 alanla eklendi

### Proje Türleri

- **tablo eklendi** — 9 alanla eklendi

### Projeler

- `Kaynak Demo Proje`: **alan eklendi** — `link_row` → `Projeler`
- `Proje Dalları`: **alan eklendi** — `link_row` → `Proje Dalları`
- `Proje Tarafları`: **alan eklendi** — `link_row` → `Proje Tarafları`
- `Proje Türleri`: **alan eklendi** — `link_row` → `Proje Türleri`
- `Üst Proje`: **alan eklendi** — `link_row` → `Projeler`

### SYS-002 | Sistem Sürüm Kayıtları

- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`

### SYS-003 | Sistem Yedek Paketleri

- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`

### SYS-004 | Sistem Değişiklik Günlüğü

- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`

### SYS-005 | Sistem Karar Kayıtları

- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`
- `Son Değişiklik Zamanı`: **alan eklendi** — `last_modified`

### SYS-006 | Sistem Denetim ve Testleri

- `Kaynak Sürümü / Parmak İzi`: **alan eklendi** — `text`
- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`
- `Sonuç Durumu`: **alan eklendi** — `single_select`
- `Test Seviyesi`: **alan eklendi** — `single_select`

### SYS-008 | Sistem Görev ve Geliştirme Takibi

- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`
- `Son Değişiklik Zamanı`: **alan eklendi** — `last_modified`

### SYS-009 | AI İşletim Protokolü

- `Son Değişiklik Zamanı`: **alan eklendi** — `last_modified`

### Sevkiyatlar

- `Bacak Sırası`: **alan eklendi** — `number`
- `Sevkiyat Kontrolü`: **formül değişti**
  ```
  önce : if(count(field('Proje')) = 0, 'PROJE BAĞLANTISI EKSİK', if(count(field('Lotlar')) = 0, 'LOT BAĞLANTISI EKSİK', if(count(field('Taşıyıcı')) = 0, 'TAŞIYICI EKSİK', if(totext(field('Durum')) = 'Teslim Edildi' && isblank(field('Teslim Alım Tarihi')), 'TESLİM TARİHİ EKSİK', if(field('Mülkiyet SPC\'ye Geçti') = true && (isblank(field('Mülkiyet Devir Tarihi')) || count(field('Devir Dayanağı Belge')) =...
  sonra: if(count(field('Proje')) = 0, 'PROJE BAĞLANTISI EKSİK', if(count(field('Lotlar')) = 0, 'LOT BAĞLANTISI EKSİK', if(count(field('Taşıyıcı')) = 0, 'TAŞIYICI EKSİK', if(totext(field('Durum')) = 'Teslim Edildi' && isblank(field('Teslim Alım Tarihi')), 'TESLİM TARİHİ EKSİK', if(field('Mülkiyet SPC\'ye Geçti') = true && (isblank(field('Mülkiyet Devir Tarihi')) || count(field('Devir Dayanağı Belge')) =...
  ```

### Sözleşmeler

- `Tür`: **seçenek listesi değişti** — eklenen: `Alım (Tedarik)`, `Elevatör / Depo Kira`, `Vagon Kira`, `Arazi Kira`

### Süreç Adımları

- `Durum`: **seçenek listesi değişti** — eklenen: `Uygulanmaz`
- `Kalıp Satırı`: **alan eklendi** — `link_row` → `Süreç Kalıpları`
- `Proje Dalı`: **alan eklendi** — `link_row` → `Proje Dalları`
- `Sorumlu Taraf`: **alan eklendi** — `link_row` → `Proje Tarafları`

### Süreç Düğümleri

- **tablo eklendi** — 12 alanla eklendi

### Süreç Kalıpları

- **tablo eklendi** — 18 alanla eklendi

### İmalat ve Tedarik

- `Tedarik Türü`: **alan eklendi** — `single_select`

---


## 2026-11-08T16:01:05+03:00 → 2026-12-03T08:29:21+03:00

Şema özeti: `5f2d986ef22c` → `0f3f03db8167`

| Sayı | Önce | Sonra |
|---|---|---|
| Tablo | 44 | 50 |
| Alan | 896 | 1018 |
| İlişki alanı | 223 | 235 |
| Formül | 91 | 91 |

Özet: 7 tablo eklendi, 1 tablo silindi, 53 alan eklendi, 7 seçenek listesi değişti, 1 alan silindi, 2 alan adı değişti

### Bakım ve Yedek Parça

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Belgeler

- `Aktif`: **alan eklendi** — `boolean`
- `Belge Kodu`: **alan eklendi** — `text`
- `Drive Dosya ID`: **alan eklendi** — `text`
- `Drive Linki`: **alan eklendi** — `text`
- `Format`: **alan eklendi** — `single_select`
- `Geçerli Incoterm`: **seçenek listesi değişti** — eklenen: `CPT`, `DPU`, `FAS`, `CFR`
- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`
- `Tür`: **seçenek listesi değişti** — eklenen: `Deniz Konşimentosu (B/L)`, `CMR Karayolu Taşıma Belgesi`, `Hava Konşimentosu (AWB)`, `Niyet Mektubu (LOI)`, `Teklif`
- `Örnek`: **alan eklendi** — `boolean`

### CHAT-001 | Konular

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### CHAT-002 | Notlar

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### CHAT-003 | Sorular

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Ekipman Lotları

- `Aktif`: **alan eklendi** — `boolean`
- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Firmalar

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Gelir Gider Dengesi

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Geri Ödeme Planı

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Giderler ve Vergiler

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Gümrük İşlemleri

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Hizmet Kayıtları

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### KNW-001 | Konular

- **tablo eklendi** — 18 alanla eklendi

### KNW-002 | AI Görüşleri

- **tablo eklendi** — 9 alanla eklendi

### KNW-003 | İlişkiler

- **tablo eklendi** — 6 alanla eklendi

### KNW-004 | Kaynaklar

- **tablo eklendi** — 7 alanla eklendi

### KNW-005 | Düğümler

- **tablo eklendi** — 14 alanla eklendi

### KNW-006 | Kenarlar

- **tablo eklendi** — 12 alanla eklendi

### KNW-007 | Tarama Kayıtları

- **tablo eklendi** — 12 alanla eklendi

### Kira ve Tahsilat Planı

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Krediler

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Kur Takibi

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Makineler

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Muafiyetler ve Teşvikler

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Projeler

- `Aktif`: **alan eklendi** — `boolean`
- `Incoterm`: **seçenek listesi değişti** — eklenen: `CPT`, `DPU`, `FAS`, `CFR`
- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### SYS-001 | Sistem Ana İndeksi

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### SYS-002 | Sistem Sürüm Kayıtları

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### SYS-003 | Sistem Yedek Paketleri

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### SYS-004 | Sistem Değişiklik Günlüğü

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### SYS-005 | Sistem Karar Kayıtları

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### SYS-006 | Sistem Denetim ve Testleri

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`
- `Kaynak Eski Rapor Kaydı`: **alan silindi** — `link_row` silindi

### SYS-007 | Sistem Geri Yükleme ve Klonlama

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### SYS-008 | Sistem Görev ve Geliştirme Takibi

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### SYS-009 | AI İşletim Protokolü

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### SYS-010 | AI Oturum ve Devir Kayıtları

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`
- `Oluşturulma Zamanı`: **alan adı değişti** — `Created on` → `Oluşturulma Zamanı`
- `Son Değişiklik Zamanı`: **alan adı değişti** — `Last modified` → `Son Değişiklik Zamanı`

### SYS-011 | AI Çalışma ve Olay Günlüğü

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Senaryo Değerlendirme

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Senaryo Finansman Dilimleri

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Senaryo Gelir Gider Akışı

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Senaryo Varsayımları

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Senaryo Ödeme Planı

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Senaryolar

- `Incoterm`: **seçenek listesi değişti** — eklenen: `CPT`, `DPU`, `FAS`, `CFR`
- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Sevkiyatlar

- `Aktif`: **alan eklendi** — `boolean`
- `Incoterm`: **seçenek listesi değişti** — eklenen: `CPT`, `DPU`, `FAS`, `CFR`
- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`
- `Taşıma Türü`: **seçenek listesi değişti** — eklenen: `Havayolu`, `Denizyolu`, `Kara + Demiryolu`, `Deniz + Demiryolu`, `Hava + Kara`

### Sigortalar

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Sözleşmeler

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Süreç Adımları

- `Aktif`: **alan eklendi** — `boolean`
- `Geçerli Incoterm`: **seçenek listesi değişti** — eklenen: `CPT`, `DPU`, `FAS`, `CFR`
- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Table

- **tablo silindi** — 8 alanıyla silindi

### Tahsisler

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Teminatlar

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### Yazışmalar

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

### İmalat ve Tedarik

- `Kalıcı Kimlik (UUID)`: **alan eklendi** — `text`

---


## 2026-11-07T21:57:34+03:00 → 2026-11-08T16:01:05+03:00

Şema özeti: `802b670adb80` → `5f2d986ef22c`

| Sayı | Önce | Sonra |
|---|---|---|
| Tablo | 44 | 44 |
| Alan | 893 | 896 |
| İlişki alanı | 223 | 223 |
| Formül | 91 | 91 |

Özet: 3 alan eklendi, 1 seçenek listesi değişti

### CHAT-001 | Konular

- `Bölge`: **alan eklendi** — `single_select`
- `Üst Konu Kodu`: **alan eklendi** — `text`

### CHAT-002 | Notlar

- `Fikir Durumu`: **alan eklendi** — `single_select`
- `Not Türü`: **seçenek listesi değişti** — eklenen: `Fikir`

---


## 2026-11-07T20:44:51+03:00 → 2026-11-07T21:57:34+03:00

Şema özeti: `148555a4be34` → `802b670adb80`

| Sayı | Önce | Sonra |
|---|---|---|
| Tablo | 44 | 44 |
| Alan | 891 | 893 |
| İlişki alanı | 223 | 223 |
| Formül | 91 | 91 |

Özet: 2 alan eklendi

### CHAT-001 | Konular

- `Rapor Satırı`: **alan eklendi** — `text`
- `Sıradaki Adım`: **alan eklendi** — `long_text`

---


## 2026-11-07T15:09:04+03:00 → 2026-11-07T20:44:51+03:00

Şema özeti: `e5a46f04b5d5` → `148555a4be34`

| Sayı | Önce | Sonra |
|---|---|---|
| Tablo | 44 | 44 |
| Alan | 881 | 891 |
| İlişki alanı | 223 | 223 |
| Formül | 91 | 91 |

Özet: 10 alan eklendi

### CHAT-001 | Konular

- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`
- `Son Değişiklik Zamanı`: **alan eklendi** — `last_modified`

### CHAT-002 | Notlar

- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`
- `Son Değişiklik Zamanı`: **alan eklendi** — `last_modified`

### CHAT-003 | Sorular

- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`
- `Son Değişiklik Zamanı`: **alan eklendi** — `last_modified`

### SYS-010 | AI Oturum ve Devir Kayıtları

- `Created on`: **alan eklendi** — `created_on`
- `Last modified`: **alan eklendi** — `last_modified`

### SYS-011 | AI Çalışma ve Olay Günlüğü

- `Oluşturulma Zamanı`: **alan eklendi** — `created_on`
- `Son Değişiklik Zamanı`: **alan eklendi** — `last_modified`

---


## 2026-11-06T08:57:59+03:00 → 2026-11-07T15:09:04+03:00

Şema özeti: `a8068f47e2bc` → `e5a46f04b5d5`

| Sayı | Önce | Sonra |
|---|---|---|
| Tablo | 41 | 44 |
| Alan | 845 | 881 |
| İlişki alanı | 219 | 223 |
| Formül | 91 | 91 |

Özet: 3 tablo eklendi

### CHAT-001 | Konular

- **tablo eklendi** — 14 alanla eklendi

### CHAT-002 | Notlar

- **tablo eklendi** — 8 alanla eklendi

### CHAT-003 | Sorular

- **tablo eklendi** — 14 alanla eklendi

---


## 2026-11-06T08:57:59+03:00 — başlangıç noktası

İlk anlık görüntü (şema özeti `a8068f47e2bc`; 41 tablo / 845 alan / 219 ilişki / 91 formül). Bundan önceki sürümler için fark kaydı yoktur; sonraki şema değişiklikleri bu noktadan itibaren yazılır.

---

