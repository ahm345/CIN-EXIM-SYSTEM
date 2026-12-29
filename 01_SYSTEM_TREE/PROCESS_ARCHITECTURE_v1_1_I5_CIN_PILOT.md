# V1.1 İ5 – Çin makine/leasing pilotu, kayıt bazında masa başı

**Tarih:** 11.12.2026 · **Oturum:** CLAUDE-20261211-004 (SYS-010 ID 67) · **Görev:** TASK-PROC-002 (SYS-008 ID 98)
**Statü:** ÖNERİ. TEST EDİLMEDİ. Operasyonel tabloya yazılmadı. Veriler DEMO (Gerçek Veri = hayır).
**Pilot:** Projeler ID 1, Kazakistan 57 Otobüs – ÖMG, 3.990.000 USD, DAP Khorgos, Seller’s Credit, SPC → TOO finans leasing.

## 1. Kayıt zinciri

| Halka | Canlı kayıt | Durum |
|---|---|---|
| Sipariş | PO-001..003 | Teslim edildi / sevkiyata hazır / üretimde %55 |
| Lot | 25 + 20 + 12 otobüs, birim 70.000 | Toplam 3.990.000 |
| Makine | BUS-001..057 | Seri bazında bağlı |
| Sevkiyat | SHP-001..003 | Teslim edildi / gümrükte / hazırlanıyor |
| Gümrük | 3 Çin ihracat + 3 KZ ithalat | Vergi 869.820 (gümrük 199.500, KDV 670.320) |
| Finansman | Bridge 598.500 + Seller’s Credit/Eximbank 3.391.500 | Başvuru / onay bekliyor |
| Kira | SPC → TOO-1, 60 dönem x 63.240 | Sözleşme “Aktif”; plan “Planlandı” |
| Hizmet | TOO-1 ↔ ÖMG | Sözleşme “Aktif” |
| Alt kiralama | TOO-1 → TOO-2, Lot-3 | Taslak; sistem “izin yok” uyarısı veriyor |

Mal zinciri mevcut tablolarda kurulabiliyor. 1 lot = 1 sevkiyat olduğu için bölme gerekmedi.

## 2. Para zinciri

| Kalem (USD) | Tutar |
|---|---|
| Kira planı, SPC payı (60 x 63.240) | 3.794.400 |
| Stopaj %15 sonrası (CFADS, 60 x 53.754) | 3.225.240 |
| Kira planına bağlı borç servisi | 4.384.387 |
| Açık, stopajlı | **1.159.147** |
| Açık, stopaj 0 varsayımıyla | 589.987 |

- Stopajlı durumda 60 dönemin 60’ında DSCR 1’in altında.
- Stopaj 0 olsa bile Seller’s Credit taksiti 1–29. dönemlerde kirayı aşıyor (yalnız bu kredide birikimli açık yaklaşık 88.000). Bridge balonu (598.500 + faiz) 2. döneme düşüyor.
- Bridge D1–D4 faizi (12.968) hiçbir kira dönemine bağlı değil.
- Kira planında vade tarihi yok; eşleme dönem numarasıyla yapılmış.
- “Toplam Maliyet” 5.149.665 = mal + gider + vergi + bakım. Planlanan faiz (407.354) bu toplamda yok.
- Vergiye henüz kapanmamış iki ithalat beyannamesi de dahil. KDV’nin tamamı maliyet sayılıyor (indirilebilir KDV 0).

Stopajın bu finans leasing ödemesine uygulanıp uygulanmadığı hukuk/vergi sorusudur; burada yalnız sistemdeki varsayım hesaplandı.

## 3. Kayıt yeri olmayanlar

| İhtiyaç | Bugün |
|---|---|
| Tedarikçiye (SINOMACH) ödeme, peşinat dahil | Ödeme kaydı yeri görülmedi; Gidere yazılırsa maliyet mükerrer olur |
| Fatura tutarı ve para birimi | Belgeler’de alan yok |
| Kredi taksitinde kısmi ödeme | Geri Ödeme’de ödenen tutar alanı yok (Durum, tarih, referans var) |
| Kira kısmi tahsilat | “Tahsil Edilen USD” var, ama yalnız birikimli; tarihli hareket yok |
| İki kredi verenin payı ve rolü | Tek kredi kaydında SINOMACH ve Eximbank birlikte |

## 4. Gerçek veriden önce kontrol edilecekler

1. **DAP ve navlun:** Incoterms 2020’de DAP’ta adlandırılan yere taşıma satıcıya aittir. Projede 96.280 USD demiryolu navlunu proje gideri. Ya gider SINOMACH’ındır ya teslim şekli yanlıştır.
2. **ÖMG hizmet bedeli:** Sözleşme tutarı 1.140.000 (süre 5 yıl); kira planındaki hizmet geliri 60 x 95.000 = 5.700.000. 1.140.000 yıllık tutara eşit; hangisi kastedildiği yazmıyor.
3. **Alım bacağı:** SINOMACH → SPC satışı yalnız belge olarak var; Sözleşmeler’de kaydı yok.
4. **İthalat rolleri:** İthalatçı Firma, Gümrük Beyan Sahibi, Fatura Alıcısı boş.
5. **Belgeler:** Gerekli 38 belgenin 38’i eksik; SHP-001 yine de teslim edilmiş ve mülkiyet SPC’ye geçmiş görünüyor.
6. **Süreç:** 27 gerekli adımın 1’i tamam (%4); fiziksel kayıtlar daha ileride.
7. **Nakit rehni:** 3.391.500’lük kredide 10.000.000 USD karşılığı üçüncü taraf rehni kayıtlı; oranı teyit edin.
8. **Navlun tarihi:** SHP-001 18.09.2026’da teslim, navlun gideri 20.03.2027 tarihli ve “Bekliyor”.

Bilinen kalıp çelişkileri (CN-13, CN-08/15, CN-19, CN-20, SINOMACH/SPC) SYS-010 ID 56 ve 59’dadır; yeniden incelenmedi.

## 5. İ4 (buğday) ile karşılaştırma

| Boşluk | Buğday | Çin |
|---|---|---|
| Belgede tutar yok | Var | Var |
| Tedarikçiye kısmi ödeme yok | Var | Var |
| Kısmi tahsilat | Yer yok | Birikimli alan var |
| Lot–sevkiyat miktar bağı | Gerekli | Bu senaryoda gerekmedi |
| Teslim alınan miktar (fire) | Gerekli | Seri takip büyük ölçüde karşılıyor |
| Satış/alım bacağı | Orta-güçlü kanıt | Sözleşmeler yeter görünüyor |

İ4 karşılaştırması, belgenin kendisinden değil ID 98’deki özetinden yapıldı.

## 6. İ6 girdisi (öneri; tablo açılmaz)

| Aday | Çin pilotunun etkisi |
|---|---|
| Finansal Hareketler | Güçlü kanıt (iki pilot da) |
| Ticari Dağılımlar | Burada zayıf; buğday kanıtı nedeniyle yine gerekli |
| Ticaret Bacakları | Ertele. Önce alım sözleşmesi Sözleşmeler’de denenmeli |
| Proje Olay Günlüğü, Varlıklar, Mevzuat Oranları | Bu pilot yeni kanıt üretmedi |

Ayrıca bacak x taraf x rol (İ2) için bir örnek: tek kredide iki kredi veren.

**Kullanıcıya sorular (İ8 listesine; şimdi cevap gerekmez):**
- S7: Kira geliri Bridge kredisini de ödeyecek mi, yoksa Bridge başka kaynaktan mı kapanacak?
- S8: ÖMG hizmet bedeli 1.140.000 yıllık mı, toplam mı?

## 7. Kapsam sınırı ve KALAN İŞ

**Okunan:** Projeler ID 1; lot, sevkiyat, gümrük, sipariş, kredi, kira (60 dönem), gider, sözleşme kayıtları; Belgeler ve Geri Ödeme’den örnek satır.
**Okunmayan:** Teminat, sigorta, tahsis, makine, süreç adımı ve kalıp satırlarının kendisi; Gelir Gider Dengesi.
İ3 dosyasına erişilmedi; SM/BT test kodlarıyla eşleme yapılmadı.

**KALAN İŞ [Git yazma]:** Bu dosya `ai/claude/TASK-PROC-002-v1-1-plan` dalında `01_SYSTEM_TREE/` altına konacak (main’e değil). İ3 ve İ4 dosyaları da bekliyor. Geri alma: daldan dosyayı silmek.