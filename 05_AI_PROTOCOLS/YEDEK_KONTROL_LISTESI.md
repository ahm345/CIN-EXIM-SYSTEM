# Yedek ve Yapısal Değişiklik Kontrol Listesi (SYS-009 v1.12, DEC-SYS-031)

> Bu dosya SYS-009 `Yasaklar ve Yetki Sınırları` sonundaki v1.12 kuralının özetidir; çelişkide SYS-009 geçerlidir. Eski sürüm (v1.11'e kadar) her yapısal değişiklikten önce taze yedek istiyordu; bu SYS-009 metninde yoktu, DEC-SYS-014 ve bu dosyadan genişletilerek uygulanıyordu. DEC-SYS-031 ile kademeli hale geldi (TASK-GIT-YEDEK-001).

## Hangi işte yedek gerekir?
| Kademe | İş türü | Yedek | Şart |
|---|---|---|---|
| A | Yeni alan (formülsüz, mevcut veriyi değiştirmeyen), yeni boş tablo, yeni görünüm, seçenek ekleme, yeni kayıt | Gerekmez | Kullanıcı onayı; SYS-004'e TEK toplu CHG (ne eklendi, tablo/alan ID'leri, geri alma: eklenen alanı/tabloyu sil); şema belgeleri araçlarla yenilenir |
| B | Yeniden adlandırma, formül metni değişikliği, seçenek yeniden adlandırma, ilişki alanı ekleme, görünüm filtre/sıralama değişikliği | Yeni yedek gerekmez | Kullanıcı onayı; eski ad / eski formül metni / eski seçenek listesi CHG `Önceki Durum`a TAM yazılır; formül değişikliğinde bağımlı formüller `02_DATABASE_SCHEMA/IMPACT.md` ve `FORMULAS.md` ile kontrol edilir |
| C | Alan veya tablo silme, alan türü değiştirme, ilişki alanı silme, toplu veri silme/üzerine yazma (50'den fazla satır), gerçek ticari veride toplu değişiklik, geri yükleme/klonlama | **Taze tam yedek zorunlu** | "Taze" = son 7 gün içinde alınmış, manifest sağlama toplamı doğrulanmış tam dışa aktarma ve ondan sonra başka bir C işi yapılmamış |

Rutin: tam yedek haftada bir (Apps Script A kurulana kadar kullanıcı elle). YZ her işte yedek istemez; yalnız Kademe C'de son yedeğin yaşına bakar, 7 günden eskiyse ister. Aynı oturumda aynı amaçlı toplu değişiklik TEK CHG kaydıdır. Kademe sınırları ve 7 gün eşiği Claude önerisidir, kullanıcı itiraz ederse değişir.

## Yedek nasıl alınır ve nereye konur?
1. Baserow'da DB 263856 için tam dışa aktarma (export) al.
2. Dosyayı Drive'da `SURECYONETIM › 03_YEDEK` altına `YYYY-MM-DD_baserow-263856_tam` adıyla koy (yedek yalnız `03_YEDEK`'e; tarihi yedeği alan yazar, YZ saat uydurmaz). Eski bu listede yazan `99_YEDEK` klasörü yoktur: `99_DEMO` demo içindir, yedek konmaz.
3. Manifest sağlama toplamını (SHA-256) doğrula; satır ve tablo sayısını canlı ile karşılaştır.
4. Sonucu SYS-003'e yaz: yedek yolu, tarih, doğrulama sonucu. Geri yükleme denemesi yapıldıysa SYS-007.

## Mevcut yedek (05.12.2026 itibarıyla Git'in bildiği)
Drive SURECYONETIM › 03_YEDEK › 2026-12-02_baserow-263856_tam: 50 tablo, 1252 satır, SHA-256 manifestle eşleşti; geri yükleme kullanıcı beyanıdır (SYS-007 `RST-20261202-001`, TASK-BAK-001). 04.12 ve 05.12 itibarıyla 7 günden eski değildir ama CHG-SYS-040'tan önce alınmıştır; Kademe C iş gelirse "taze" şartını sağlar mı diye CHG sırasına ve tarihine bakılır (yedek 02.12 anıdır). Güncel durum için SYS-003.
