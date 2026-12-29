# İ2: V1.0 tasarım hataları, boşluklar ve öneriler

Tarih: 10.12.2026. Hazırlayan: Claude (CLAUDE-20261210-002, SYS-010 ID 61; SYS-008 TASK-PROC-002 ID 98).
Girdi: DEC-SYS-039, İ1 eşlemesi, V1.0, iki inceleme, canlı şema.
**Hepsi ÖNERİ. Karar değildir, uygulanmadı, test edilmedi.** v4.2'ye ek olarak okunur.

## 1. İlişki yönleri ve kardinalite
| İlişki | Öneri |
|---|---|
| Proje Türü - Proje | Bir tür, çok proje. Bir projede tek başlangıç türü (V1.0 §11 ters yazmış). Bağlantı alanında birden çok seçim kalırsa kontrol formülüyle yakalanır |
| "Link to Firmalar veya Proje Tarafları" | Yapılamaz. Tek alan: `Karşı Taraf` → Proje Tarafları; firma oradan lookup ile gelir. Projeye taraf olmayan karşı taraf da önce taraf kaydı olur |
| Sözleşme - Ticaret bacağı | Çoka çok (V1.0 §6.2 doğru) |
| Süreç adımı - finans hareketi | Zorunlu değil, otomatik üretim yok. Bağ gerekirse pilotta tek mi çoklu mu görülür |

## 2. Ticaret bacağı x proje tarafı x rol
V1.0 her rol için ayrı alan açıyor (11 alan). Yeni rol = yeni alan olur.
- **Öneri A:** `Proje Tarafları` satırına isteğe bağlı `Ticaret Bacağı` bağı. Satır = firma + rol + (bacak) + başlangıç/bitiş. Bacak boşsa rol proje genelidir. Ek tablo gerekmez; `Rol`, `Başlangıç`, `Bitiş` alanları zaten var.
- Seçenek B: ayrı bağlantı tablosu. Yalnız A'da satır tekrarı yönetilemez çıkarsa.
- Pilotta sınanacak: aynı firmanın iki bacakta farklı rolü; bir bacakta iki taşıyıcı.

## 3. Ticari dağılım türleri
Her satırın tek türü vardır; türe göre zorunlu alan ve mutabakat farklıdır.
| Tür | Kaynak → Hedef | Zorunlu | Mutabakat kuralı |
|---|---|---|---|
| Fatura kalemi → Lot | Belge + kalem no → Lot | belge, kalem, lot, miktar, tutar, para birimi | Toplam ≤ kalem miktarı ve tutarı |
| Lot → Sevkiyat | Lot → Sevkiyat | lot, sevkiyat, miktar, birim | Toplam ≤ lot miktarı |
| Lot/Sevkiyat → Gümrük | Lot (+sevkiyat) → Gümrük İşlemi | lot, işlem, miktar, tutar | Beyan toplamı = satırların toplamı |
| Fatura → Sevkiyat | Belge → Sevkiyat | belge, sevkiyat, tutar | Yalnız mal olmayan faturalar (navlun, hizmet). Mal faturasında ilk iki türden türetilir |

**Boşluk:** V1.0'da fatura kalemi yalnız metin numarasıdır; kalemin miktar ve tutarı hiçbir yerde kayıtlı değil, bu yüzden "toplam ≤ kalem" otomatik denetlenemez. Ya kalem kayıtları gerekir ya da mutabakat fatura başlığı düzeyinde yapılır. Açık soru S2.

## 4. Finans: ödeme/tahsilat ve mutabakat
- Muhasebe defteri değildir; yalnız gerçekleşen ödeme ve tahsilatı tutar.
- **Bugün** gerçekleşen bilgi plan tablolarındadır: Geri Ödeme Planı (Fiili Ödeme Tarihi, Ödeme Referansı), Kira ve Tahsilat Planı (Tahsil Edilen USD), Giderler ve Vergiler (Ödeme Durumu).
- **Kural:** tablo açılana kadar plan tabloları tek kaynaktır. Açılırsa aynı onay paketinde geçiş yapılır: eski değerler harekete taşınır, plan alanları türetilmiş olur. İki yere elle yazma dönemi olmaz. Alan türü değişirse Kademe C: onay ve taze yedek.
- Bir transfer birden çok faturayı kapatıyorsa: V1.0 satırı çoğaltıp `Banka İşlem Grubu` kullanıyor. Pilotta önce bu denenir; toplam transfer tutarı mutabık tutulamazsa dağıtım satırları ayrılır. Açık soru S4.
- Mükerrer kontrolü (Harici İşlem ID + sıra) otomasyon ister; yazılmadı, test edilmedi.

## 5. Varlıklar ve Makineler
- Makineler'de malik, kullanıcı, konum, ruhsat/tescil, mülkiyet durumu ve başlangıç tarihi zaten var.
- **Öneri: ERTELE.** İki pilot (buğday, makine) makine dışı varlık gerektirmiyor.
- İleride açılırsa: kimlik, mülkiyet, tescil, konum Varlıklar'da; teknik bilgi Makineler'de; aynı bilgi iki yerde değiştirilemez. Taşıma Kademe C'dir.

## 6. Mevzuat oranı veri modeli (tablo sonra)
Alanlar: ülke, oran türü, tarife sistemi ve kodu, menşe, gümrük rejimi, oran, birim, matrah, yürürlük başlangıç/bitiş, yayın tarihi, resmi kaynak ve URL, onay durumu, onaylayan, onay tarihi, kayıt sınıfı.
- V1.0'da `gümrük rejimi` eksik (yalnız İşlem Türü var).
- Tekillik: ülke + tür + sistem + kod + menşe + rejim + başlangıç.
- İşlemde kullanılan oran işlemde saklanır (bugün `Gümrük İşlemleri.KDV Oranı`, `Projeler.Stopaj Oranı`); tablo gelince geçmiş yeniden hesaplanmaz.
- İnsan onayı olmayan oran uygulanmaz.

## 7. Olay geçmişi ile SYS tablolarının farkı
- SYS-004: sistemin yapısal değişiklikleri. SYS-011: AI hata/olay günlüğü (SYS-009 gereği yalnız hata, geri alma, beklenmedik durum, kullanıcı talebi).
- İkisi de ticari süreç geçmişi için değildir.
- **Öneri:** tablo kararını pilota ertele. Pilotta dal açma/kapama `Proje Dalları` tarih ve gerekçe alanlarıyla izlenir. Adım durum geçmişi için çözüm olmadan gerçek veriye geçilmez.
- V1.0'daki olay hash zinciri başlangıç için fazla karmaşık; ertelenmesi önerilir.

## 8. Proje düzeyindeki varsayılan alanlar
İthalatçı, gümrük beyan sahibi, fatura alıcısı, ilk/nihai malik, tescil sahibi, Incoterm, ödeme yöntemi **varsayılan** olarak kalır. Öncelik: bacak değeri varsa o geçerli, yoksa proje varsayılanı. Bu alanları Proje Tarafları'na taşıyıp emekli etmek ayrı iştir (Kademe C).

## 9. Incoterm asıl kaynağı (açık çelişki)
- V1.0: ticaret bacağı. v4.2: sözleşme. Canlıda: yalnız `Projeler.Incoterm` ve `Sevkiyatlar.Incoterm`; `Sözleşmeler`de Incoterm alanı yok, bacak tablosu yok.
- **Öneri:** bacak tablosu açılırsa uygulanan şart bacakta tutulur, sözleşme belgesi kanıttır; proje değeri varsayılan, sevkiyat değeri o anın kopyasıdır. Açılana kadar bugünkü iki alan değişmez.
- Açık soru S1.

## 10. İ1'den gelen ek maddeler
| Konu | Öneri |
|---|---|
| `Sevkiyatlar.Bacak Sırası` | Taşıma sırasıdır; ticaret bacağı değildir. Belgelerde "taşıma bacağı" diye ayrılır |
| Süre | Kaynak: kalıp satırı `Tahmini Süre`. Düğüme ikinci süre alanı açılmaz |
| Sorumlu | Düğüm `Varsayılan Sorumlu Rol` → kalıp satırı geçersiz kılar → adım gerçek tarafı/firmayı tutar. Adıma ek "fonksiyon" alanı açılmadan önce pilot |
| Kanıt | Önce `Beklenen Belge` + kalıpta tek "kanıt gerekli" işareti; JSON kuralı ihtiyaç çıkarsa |
| Proje Durumu | `Aktif` ve `Aşama` ile anlamı ayrılmadan açılmaz |
| Zorunluluk/tekillik | Her yeni tabloda kod ve UUID tekil ve zorunlu; proje bağı zorunlu; diğerleri pilotta belirlenir. Baserow'un bunu kendisinin zorlayıp zorlamadığı doğrulanmadı |

## Kullanıcıya sorulacaklar (İ8'de tek listede; şimdi cevap gerekmez)
- **S1.** Aynı sözleşme içinde farklı sevkiyatlara farklı teslim şartı (Incoterm) uygulanabiliyor mu?
- **S2.** Faturadaki her kalemi ayrı ayrı (miktar, tutar) takip etmek istiyor musunuz?
- **S3.** Yakında makine dışında varlık (arazi, depo, gemi, vagon vb.) takip edilecek mi?
- **S4.** Tek banka transferiyle birden çok faturanın ödenmesi sık oluyor mu?
