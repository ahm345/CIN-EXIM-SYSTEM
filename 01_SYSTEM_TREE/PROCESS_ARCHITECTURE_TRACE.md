# Süreç mimarisi izlenebilirlik matrisi (yeni revizyon)

> Bu dosya **işaretçidir, kaynak değildir** (DEC-SYS-030). Gereksinimin metni ve kararlar Baserow'dadır; burada yalnız "nerede kayıtlı, bugün modelde karşılığı var mı" tutulur.
> Durum kaynağı: SYS-008 TASK-PROC-001 (ID 87) 1. tur eşleme (06.12.2026, **alan adı düzeyi, satır okunmadı**) + 07.12.2026 CLAUDE-20261207-010 okuması. Canlı Baserow ile doğrula; tarihli anlık görüntüdür.
> Kaynak gereksinimler: SYS-005 **DEC-SYS-034** (madde 1-8) ve **DEC-SYS-035** (madde 9-14). İkisi de "kullanıcı yönü, tasarım bekliyor"; **hiçbir tablo karar olmadan açılmamıştır**.

## Terim uyarısı
"Düğüm" iki ayrı anlamda geçer: (a) **süreç düğümü** = süreç kütüphanesindeki adım (ön koşul, sonraki düğüm, belge, sorumlu...), henüz tabloda YOK; (b) **bilgi grafı düğümü** = KNW-005 (sistemin kendi hafızası). Karıştırma.

## Gereksinim → kayıt → bugünkü model

| # | Gereksinim (kısa) | Kayıt | Bugün modelde | Durum |
|---|---|---|---|---|
| 1 | Proje yarın başka aracı/şirketle devam edebilmeli, eski kayıt silinmez | DEC-SYS-034 (1) | Tarihli rol tutan yapı yok; Projeler'de tek firma bağı | EKSİK (Proje Tarafları önerildi, karar bekliyor) |
| 2 | Çoklu taraf/rol (ihracatçı, depo, nakliyeci...) | DEC-SYS-034 (2), DEC-SYS-012/018 | Rol sütunlara gömülü: Projeler 6, Makineler 8, Senaryolar 3-4 | KISMEN (gömülü, ölçeklenmez) |
| 3 | Çok dilimli finansman ve lojistik | DEC-SYS-034 (3) | Krediler+Geri Ödeme yeterli; tür listesi 3; Sevkiyatlar tek bacak | KISMEN (seçenek/alan eklemesi) |
| 4 | **Süreç/düğüm kütüphanesi**, onaylı, sürümlü | DEC-SYS-034 (4), TASK-PROC-001 C3 | Süreç Kalıpları YOK. Süreç Adımları (78 satır) proje başına, şablondan türemiyor | EKSİK (en büyük boşluk) |
| 5 | Demo→gerçek proje kopyalama | DEC-SYS-034 (5), TASK-DEMO-001 | "Kaynak Demo Proje" alanı yok | EKSİK |
| 6 | Sektörler: emtia, gayrimenkul, makine/ağır ekipman | DEC-SYS-034 (6) | Proje Türü yok; Ekipman Lotları'nda birim yok; Makineler makine odaklı (47 alan) | EKSİK/KISMEN |
| 7 | Ülke/vergi/kur referans verisi | DEC-SYS-034 (7), TASK-REG-001/REF-001 | Kur Takibi 6 alan; ülke/oran tablosu yok | EKSİK |
| 8 | Tablo disiplini (her dal için tablo açma) | DEC-SYS-034 (8) | İlke geçerli | İLKE |
| 9 | Anlık yönetim, kâr-zarar, simülasyon | DEC-SYS-035 (9) | Senaryo ailesi 6 tablo, 0 satır; panel/ klasörü Git'te | TEMEL VAR, VERİ YOK |
| 10 | "Mikser" senaryo/dashboard, hesap YZ'siz | DEC-SYS-035 (10) | DSCR tanımı tutarsız olabilir (TASK-DSCR-001) | TEMEL VAR |
| 11 | Açılır-kapanır dallar, modül gibi hazır | DEC-SYS-035 (11) | "Üst Proje" alanı yok (hiyerarşi yok) | EKSİK |
| 12 | Yol gösteren proje/süreç oluşturucu | DEC-SYS-035 (12) | Ayrı tasarım kaydı bulunamadı (07.12) | TASARIM YOK |
| 13 | YZ'siz çalışan sistem, rutin testler | DEC-SYS-035 (13) | TASK-OTOMATIK-KONTROL-001 (SYS-008 ID 97); Yedek.gs; hepsi gerçek ortamda denenmedi | YOLDA |
| 14 | Yeni YZ kabul testi kuralları | DEC-SYS-035 (14) | SYS-006 TEST-AI satırı sonucu UNKNOWN | ÖLÇÜLMEDİ |

## Kullanıcı kararları (tek liste)
Claude önerisi **karar değildir**; karar SYS-005'e yazılana kadar tablo açılmaz. Kaynak: SYS-008 TASK-PROC-001 (ID 87) D-1..D-5 ve 08.12 eki (D-6..D-11).

**Düzeltme (08.12, canlı doğrulandı):** D-1 "açık karar" değildir. DEC-SYS-012 (21.11) Proje Tarafları ve Proje Türleri tablolarını, DEC-SYS-013 (22.11) Süreç Kalıpları ve Adımları'nı çekirdeğe koymuştur ("Kabul edildi"; yapı sayısı teyit bekliyor). Bekleyen şey karar değil, **tablo açma onayıdır** (her biri ayrı onay). DEC-SYS-013 ayrıca çekirdekte Varlıklar'ı sayar: D-3 için dayanak.

1. **Tablo açma onayı:** Proje Türleri, Proje Tarafları, Süreç Kalıpları (sırayla, pilot veriyle dolu). Bunların dışındaki her tablo önerisi (Belge Kalıpları, Geçerlilik Profili, Referans Listeleri, Özellik) DEC-SYS-013 gereği **soru** olarak ele alınır, plan olarak değil.
2. Krediler ile Senaryo Finansman Dilimleri ayrı mı kalsın (öneri: ayrı, ortak tür listesi).
3. Makineler "Varlıklar" olarak mı genişlesin (DEC-SYS-013 çekirdeğinde Varlıklar var), tür-özgü alanlar nereye.
4. Emtia kalite parametreleri: sabit sütun mu, anahtar-değer mi (anahtar-değer = yeni tablo → ilk emtia demosuyla birlikte, ayrı onay).
5. Proje türü ve modül listesi (kullanıcıdan).
6. D-6 dal temsili (alt proje satırı / grup alanı / ayrı tablo); D-7 geçerlilik mantığı tek yerde mi; D-8 ortak liste ve alan/bağ bütçesi; D-9 rapor para birimi ve kur türü kuralı; D-10 süreç oluşturucunun platformu (Apps Script kararına bağlı); D-11 demodan gerçeğe kopya kuralları. Kaynak: 08.12 Hedef Mimari Tasarım Raporu (Claude Doc), TASK-PROC-001 08.12 ekinde özetli.

## Küçük başlangıç paketi (karar sonrası, Kademe A)
Projeler'e "Üst Proje" ve "Kaynak Demo Proje" alanları + seçenek eklemeleri; yeni tablolar boş açılır, her biri ayrı CHG ile ve kullanıcı onayıyla. TASK-DEMO-001 bu kararlardan sonra.
