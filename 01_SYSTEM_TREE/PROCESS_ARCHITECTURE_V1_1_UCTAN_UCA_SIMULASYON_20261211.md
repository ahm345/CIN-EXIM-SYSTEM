# CIN EXIM — Uçtan uca proje/süreç mimarisi simülasyonu ve devir haritası
Tarih: 11.12.2026
Hazırlayan: ChatGPT GPT-6
Kapsam: Salt okunur canlı Baserow + Git + kullanıcı yüklemesi. Mimari onay veya uygulama izni değildir.

## 1. Yönetici özeti
CIN EXIM'in yönü doğru: proje türü/ticari model; düğüm/kalıp/gerçek adım; firma/proje rolü; süreç/finans hareketi birbirinden ayrılmaya çalışılıyor. Ancak canlı yapı henüz bu hedefi çalıştırmıyor. Bugünkü durum, süreç kütüphanesi ile eski proje adımlarının yan yana durduğu hazırlık aşamasıdır. Proje oluşturma motoru, dal önizlemesi, kalıptan idempotent adım üretimi, kanıt kapısı, senaryo hesaplama ve Dashbot'a uçtan uca akış kanıtlanmış değildir.

İ1–İ8 hazırlık kapısı tamamlanmadan Baserow operasyonel şeması uygulanmamalıdır. İ1 ve İ2 Git'te belgeli; İ3–İ7 sonuçları SYS-008/SYS-010 özetlerinde var ama asıl belgeleri çalışma dalında yok; İ8 tamamlanmamıştır. İ4 ve İ5 masa başı pilotları gerçek sistem testi değildir.

## 2. Canlı durum — 11.12.2026
Baserow DB 263856 tablo listesi yeniden sayıldı: **55 tablo**. Git main MASTER_SYSTEM_ARCHITECTURE.md v0.5 (03.12.2026) envanteri 50 tablo gösteriyor; Git envanteri canlıdan geride. Önceki ChatGPT SYS-010 ID72 ve denetim dosyasında geçen 56 tablo ifadesi hatalıdır; doğru canlı sayı 55'tir.

Canlı süreç yapısı:
- Projeler: 11 kayıt.
- Proje Türleri: 2 kayıt; ikisi de Taslak.
- Süreç Düğümleri: 46 kayıt; hepsi Taslak; Süreç Modülü bağı 0/46.
- Süreç Kalıpları: 52 kayıt; hepsi Taslak; Düğüm bağı 52/52, Proje Türü bağı 52/52; Önceki Adım bağı 0/52.
- Proje Dalları: 0 kayıt.
- Proje Tarafları: 0 kayıt.
- Süreç Adımları: 78 kayıt; Proje bağı 78/78; Kalıp Satırı, Proje Dalı ve Sorumlu Taraf bağları 0/78.
- Proje Türleri → Projeler bağı 0/2.
- Senaryolar: 0 kayıt; senaryo alt tabloları da boş.

Bu sayılar canlı satır okumalarından gelir. Kalıp ve düğüm kayıtlarının tümü Taslak olduğundan gerçek projede kullanılabilecek yayımlanmış süreç kalıbı yoktur.

## 3. Sistem parçaları
- Baserow DB 263856: operasyonel kayıtların tek doğruluk kaynağı; SYS/KNW hafızası da burada.
- Git ahm345/CIN-EXIM-SYSTEM: kod, şema envanteri ve teknik/mimari belgelerin sürümlü asıl yeri.
- Google Drive SURECYONETIM: sözleşme, fatura, taşıma, sigorta, hukuk ve diğer evrak deposu; bağlantılar Baserow'da.
- Apps Script: Baserow-Drive köprüsü ve deterministik otomasyon hedefi; bu denetimde çalışan uçtan uca süreç motoru kanıtlanmadı.
- Dashboard/Panel: Git main'deki 03.12 tarihli mimari belge prototip olarak tarif ediyor; güncel panel kodu/çalışma durumu ayrıca doğrulanmadı.
- SYS: SYS-009 protokol, SYS-001 indeks, SYS-010 oturum/devir, SYS-008 görev, SYS-005 karar, SYS-004 değişiklik, SYS-006 test, KNW-005/006 ilişki grafı.
- CHAT fikir ve AI görüşleri içindir; SYS kararı veya operasyonel kaydın yerine geçmez.

## 4. Hedef akışın uçtan uca masa başı simülasyonu
Bu akış hedef tasarım simülasyonudur; canlı sistemde çalıştırılmış değildir.

### A. AI oturumu ve devralma
1. AI SYS-009'u, SYS-001'i, SYS-010 son oturumları, SYS-008 görevleri, SYS-005 kararları ve ilgili KNW konularını okur.
2. Devam ediyor oturumları ve Git main dışı commitleri kontrol eder; canlı kanıtla tamamlanmamış işleri ayırır.
3. SYS-008 TASK-PROC-002 ID98'deki ilk açık İ işini alır; yapılmış işi tekrarlamaz.
4. Sadece yeteneği ve daha önce onaylanmış kapsam içindeki işi yürütür. Yapısal değişiklik için ayrıca kullanıcı onayı gerekir.
5. Her oturum tek İ işi yürütür; çıktı, kaynak, dosya/commit, test ve kalan iş SYS-010/SYS-008'e kaydedilir.

### B. Proje açılışı
1. Proje Türleri kütüphanesinden RU-KZ-TAHIL veya CN-MAK-KIRA seçilir.
2. Türün etkin süreç modülleri belirlenir.
3. Yalnız Yayında durumundaki kalıp sürümü seçilir; mevcut 0.1-taslak kalıplar gerçek proje için uygun değildir.
4. Ülkeler, ticari işlem modeli, Incoterm varsayılanı, ödeme yöntemi, çıkış/mülkiyet modeli, firmalar ve proje içi roller girilir.
5. Sistem açık/kapalı operasyonel dalları önizler; kullanıcı onaylamadan gerçek adım üretmez.
6. Zorunlu taraf, parametre, belge veya hukuki teyit eksikse proje Hazır olamaz.

### C. Kalıptan gerçek adım üretimi
1. Yayımlanmış kalıp satırları düğüm ve modül kütüphanesinden seçilir.
2. Her gerçek adım kaynak kalıp UUID'si, sürüm, koşul, dal, zorunluluk, bağımlılık, kanıt politikası ve sorumlu fonksiyonun o andaki görüntüsünü saklar.
3. Aynı proje + kalıp sürümü + kalıp satırı + dal için tekrar çalıştırma ikinci adım üretmez (idempotency).
4. Ön koşullar tamamlanmadan sonraki adım hazır olmaz; VE/VEYA birleşmeleri tanımlı kurala göre işler.
5. Koşul değişince geçmiş sessizce yeniden yazılmaz; yeniden açma/istisna izi tutulur.
6. Kapalı dalın adımları hiç üretilmeyecek mi, Uygulanmaz mı olacak sorusu kararlaştırılıp test edilir.

### D. İş yürütme
1. Sorumlu fonksiyon, gerçek sorumlu taraf/firma ve onay sahibi ayrılır.
2. Sözleşme, belge, sevkiyat, gümrük, sigorta, vergi, teslimat ve bakım kayıtları kendi asıl tablolarında tutulur.
3. Süreç adımının Tamam olması finansal hareket yaratmaz. Ödeme/tahsilat ayrı finans kaydıdır; gerekirse süreç adımı kaynak olarak bağlanır.
4. Kanıt zorunlu adımda belge yoksa Tamam engellenir; yalnız not yeterli değildir.
5. Kısmi ödeme/tahsilat, tek transferin çoklu faturaya dağıtımı ve lot-sevkiyat-satış miktar mutabakatı tek kaynaktan kontrol edilir.
6. Hata sonrası motor güvenli devam eder; başarılı adımlar ikinci kez üretilmez.

### E. Senaryo ve Dashbot
1. Gerçek proje ile senaryo verisi ayrı kalır; senaryo kaynak proje ve veri sınıfını açıkça belirtir.
2. Kullanıcı finansman, mülkiyet, vergi, lojistik ve kiralama varsayımlarını alternatif olarak tanımlar.
3. Senaryo katmanı nakit akışı, borç servisi, DSCR, NPV/IRR ve risk metriklerini hesaplar; formüller bağımsız beklenen değerle test edilir.
4. Sonuçlar Senaryo Değerlendirme'ye kaydolur; seçilme/reddedilme kullanıcı kararıdır.
5. Dashbot doğrulanmış hesap sonuçlarını gösterir; hesap motorunun veya Baserow'un yerine geçmez.

### F. Kapanış ve arşiv
1. Zorunlu adımlar, kanıtlar, sözleşme/teslim belgeleri, ödeme mutabakatı, mülkiyet/tescil ve açık riskler kontrol edilir.
2. İsteğe bağlı adımlar kapanışı engellemez; Uygulanmaz doğru paydadan çıkarılır.
3. Proje ve kullandığı kalıp sürümü korunur; proje silinmez, arşivlenir.
4. Aynı veri kaynağından aktif ve arşiv raporları alınır.

## 5. Bugünkü sistemde simülasyonun durduğu kapılar
- Proje Türleri-Projeler bağı 0/2; tür seçerek proje açılışı kanıtlanamıyor.
- Proje Tarafları boş; firma x proje rolü canlı pilotta kurulmamış.
- Proje Dalları boş; dal önizleme/aç-kapat izi çalıştırılamıyor.
- Kalıplar Taslak; yayımlanmış sürüm yok.
- Süreç Adımları 0/78 kalıp satırına bağlı; eski adımlar yeni motorla bağlı değil.
- Önceki Adım 0/52; modül bağı 0/46; bağımlılık ve modül aktivasyonu yapılandırılmamış.
- Uygulanmaz ilerleme paydasında sayılıyor; İ4 masa başı örneğinde 12 adım %92 görünürken beklenen %100.
- Genel Adım Kontrolü Kanıt Belgesi'ni zorunlu kontrol etmiyor.
- Kalıp sürüm manifesti proje/adımda sabitlenmemiş.
- Senaryo tabloları boş; Dashbot'a doğrulanmış senaryo çıktısı akışı gösterilmedi.
- Finansal Hareketler ve Ticari Dağılımlar yok; kısmi ödeme/tahsilat ve miktar dağılımı pilotlarda açık verdi.
- Incoterm kaynağı çelişkili: V1.0 ticaret bacağı, v4.2 sözleşme; İ2 geçici önerisi proje varsayılanı + sözleşme kanıtı + sevkiyat snapshot'ı. Kullanıcı kararı gerekir.
- Git main 50 tablo, canlı Baserow 55 tablo; senkron farkı açıklanmalı.

## 6. İ1–İ8 ilerleme
| İş | Durum | Kanıt / eksik |
|---|---|---|
| İ1 | Bitti (belge) | Git dalında İ1, commit a6c4403 |
| İ2 | Bitti (öneri) | Git dalında İ2, commit 7e80d80; S1-S4 açık |
| İ3 | İçerik SYS-010 ID62 ve SYS-008 özetinde; TEST EDİLMEDİ | 22 kural, 49 test özeti var; asıl dosya Git'te yok |
| İ4 | RU-KZ buğday masa başı DEMO | SYS-010 ID63/65 ve SYS-008 özeti; asıl dosya Git'te yok; hukuki kısıt teyidi gerekli |
| İ5 | Çin makine/leasing masa başı DEMO | SYS-010 ID67 ve SYS-008 özeti; asıl dosya Git'te yok |
| İ6 | Altı tablo adayı önerisi bitti | SYS-010 ID68 ve SYS-008 özeti; asıl dosya Git'te yok |
| İ7 | Eşleme sonucu SYS-010 ID69'da | Oturum hâlâ Devam ediyor; asıl dosya Git'te yok |
| İ8 | BİTMEDİ | SYS-010 ID70 ön sonuç, ID71 devam ediyor; ana belge ve revizyon kural dosyası yok |

Bir oturumun Tamamlandı yazması dosya/commit/test kanıtı değildir. İ4/İ5 masa başı simülasyonları gerçek sistem testi değildir.

## 7. İ4 ve İ5'in pilot bulguları
### İ4 — RU→KZ buğday DEMO
6.000 ton varsayım: 4.000 t x 205 USD + 2.000 t x 190 USD = 1.200.000 USD; FCA; üç demiryolu sevkiyatı; 2.500 t x 260 USD iç satış. Lot bölme geçici çözümü geçmişi kaybettiriyor. Fatura kalemi, tutar/para birimi, lot-sevkiyat-satış miktarı, teslim alınan miktar/fire, stok ve kısmi ödeme/tahsilat kayıt yerleri eksik. Giderler'e ödeme yazılması mükerrer maliyet doğurabilir. TAHIL-07 gümrük zorunluluğu AEB içi hareket için yanlış olabilir. Kazakistan buğday ithalat kısıtı iddiası hukuk/gümrük uzmanı ve resmî kaynakla teyit edilmeden gerçek süreç kuralı yapılamaz.

### İ5 — Çin 57 otobüs/leasing DEMO
Proje ID1: 3.990.000 USD, DAP Khorgos, %15 peşinat, %85 seller's credit, 3 lot (25+20+12), 3 sevkiyat, 2 kredi. Mal zinciri mevcut tablolarda temsil ediliyor; finans akışı zayıf. Pilot hesabında CFADS 3.225.240 USD, borç servisi 4.384.387 USD, fark -1.159.147 USD; stopaj sıfır olsa bile -589.987 USD. Bunlar DEMO varsayımlarıdır. Tedarikçiye peşinat/kısmi ödeme ve kredi taksitinde kısmi ödeme için kayıt yeri yok. DAP iken 96.280 USD navlun, 1.140.000 USD hizmet sözleşmesi ile 5.700.000 USD hizmet geliri ve 38/38 eksik belgeye rağmen SHP-001 teslim durumu kontrol edilmeli.

## 8. İ6 tablo değerlendirmesi — uygulama değil
- Ticari Dağılımlar: GEREKLİ önerisi; buğdayda lot-sevkiyat-satış miktarları eksik.
- Finansal Hareketler: GEREKLİ önerisi; iki pilotta kısmi/tarihli ödeme-tahsilat yeri eksik.
- Ticaret Bacakları: ERTELE; sözleşme/Proje Tarafları önce sınanmalı, Incoterm kararı çözülmeli.
- Proje Olay Günlüğü: ERTELE; Proje Dalları ve mevcut SYS ile izleme pilotta sınanmalı.
- Varlıklar: ERTELE; Makineler ile ikizlik riski.
- Mevzuat Oranları: ERTELE; gerçek veri öncesi kaynak/geçerlilik/onay modeli netleşmeli.
Hiçbiri açılmadı; bu kullanıcı onayı değildir.

## 9. Sonraki AI için zorunlu devir sırası
Aktif olabilecek SYS-010 ID71 kontrol edilmeden paralel çalışma başlatma. ID71'i kendi başına kapatma veya kesildi sayma; SYS-009 R4/R5/R11/R12/R13 ve kullanıcı onayı geçerlidir.

1. SYS-009 v2.0, SYS-001, SYS-010 son oturumlar (özellikle ID69–73), SYS-008 ID98, SYS-005 DEC-SYS-039 ve ilgili KNW kayıtlarını oku.
2. Bu dosyayı, İ1/İ2, v4.2, çalışma planı ve kullanıcı yüklemesi Yapıştırılan metin(20261211-113701).txt dosyasını oku.
3. SYS-008 ID98'de İ3–İ7 tam özetlerini al. Yüklemede asıl metin varsa aynen ayıkla; eksik belgeyi uydurma. Asıl kaynak eksikse yalnız eksik dosyayı iste.
4. İ3–İ7 asıl belgelerini aynı çalışma dalına koy; kaynak metin tam değilse yeniden yazılmış özetleri orijinalmiş gibi gösterme.
5. İ8 ana belgeyi v4.2 + İ1–İ7 + bu simülasyonla tamamla; çelişkileri ve karar/test ayrımını koru.
6. PROCESS_REVIZYON_KURALLARI.md yaz. SYS-009 R1–R13 ve DEC-SYS-039'u kopyalama; yalnız mimari geliştirme için eksik kuralları tanımla.
7. İ1–İ8 kanıt matrisi hazırla: dosya, kaynak, commit, Baserow kanıtı, test, kalan iş.
8. SYS-010 ID69/71 durumlarını oturum sahipleriyle uzlaştır; ID71 aktifse paralel yazma yapma.
9. SYS-008 ID98'e dosya yolları, commitler, karar bekleyenler ve bağımsız kabul şartını eski metni silmeden ekle.
10. Başka bir AI'ya yalnız SYS-009 + DEC-SYS-039 + İ8 + revizyon kuralları + kanıt matrisi ver; soğuk başlangıç testini yap. Aynı mimariyi çıkaramazsa hazırlık tamam değildir.
11. İ1–İ8 ve bağımsız kabul tamamlanmadan TASK-PROC-002 kapanmaz. Operasyonel Baserow ve Git main için ayrı kullanıcı onayı gerekir.

## 10. Yetki sınırı
Bu simülasyonda operasyonel Baserow tabloları/alanları/ilişkileri/formülleri ve Git main değiştirilmedi. Bu dosya çalışma dalında kalıcı analiz/devir belgesidir; uygulama izni değildir.
