# Süreç mimarisi: tasarım önerisi v3 (08-09.12.2026, CLAUDE-20261208-005)

v3 (09.12 02:xx): dış inceleme (d6e1af90) canlı şemayla karşılaştırıldı. Doğrulananlar §4 (rename önerim YANLIŞTI), §2 (AND/OR eksik), Uygulanmaz formül etkisi §2b, §7 (kalıp paketi sürümü), §3 (CN-13 üç iş), §14 (canlı kanıt). Tablo sayısı: canlı 55 (bir dış rapor 56 dedi; sıra numaraları 56'ya çıkıyor, 2 numara boş, kayıt sayısı 55).

v2 değişiklikleri: dış AI incelemeleri (beyan) canlı şemayla karşılaştırılıp şu düzeltmeler eklendi: §4 silme yerine yeniden adlandırma, §7 Proje Türleri'nde Sürüm alanı YOK, §3 CN-13 ikiye bölme seçeneği, §2 dal çakışması, §11 bayat kilit kuralı, §12 devir durumu.

Durum etiketleri: MEVCUT = canlı Baserow'da var; ÖNERİ = tasarım, uygulanmadı; ONAY BEKLİYOR = kullanıcı kararı lazım. Hiçbir madde TEST EDİLDİ değildir.
Bu belge dış AI analizlerini (beyan) ve canlı okumaları birleştirir. Hiçbir şema veya kayıt değişikliği içermez.

## 0. Mevcut yapı (MEVCUT)
- Süreç Düğümleri 1368934: 46 düğüm (SDG-001..046), hepsi Taslak. Ortak kütüphane.
- Süreç Kalıpları 1368910: 52 yerleşim satırı (TAHIL-01..12, CN-01..40). Satır = düğüm + dal kodu (metin) + sıra + dal koşulu (metin) + sorumlu rol (metin).
- Proje Dalları 1368935: 0 kayıt. Süreç Adımları 1299137: 78 eski satır, Kalıp Satırı/Proje Dalı bağı boş.
- Eşzamanlı -007 oturumu ekledi: Süreç Düğümleri.Süreç Modülü (13 seçenek), Proje Türleri.Etkin Süreç Modülleri, Süreç Kalıpları.Sorumlu Türü, Süreç Adımları.Sorumlu Taraf. Hepsi boş.

## 1. Düğüm, kalıp satırı, dal, adım ilişkisi
Düğüm = ne yapılır (bir kez tanımlı). Kalıp satırı = bu tür projede o düğüm nerede durur. Proje dalı = bu projede dal açık mı. Süreç adımı = projenin canlı kopyası.
Sorun: dal kodu iki yerde metin (Kalıp.Dal Kodu, Proje Dalları.Dal Kodu); eşleşme yazım hatasına açık, dal koşulu her satırda tekrar yazılıyor (ikiz riski).
Seçenekler (ONAY BEKLİYOR):
- A) Metin anahtarı kalır, kural: kod büyük harf sabit liste, proje oluştururken eşleştirme. Ek tablo yok; hataya açık.
- B) Dal Tanımları küçük referans tablosu (kod, ad, koşul, varsayılan durum). Kalıp satırları ve Proje Dalları buna bağlanır; koşul tek yerde. Gerekçe: INCOTERM-CIF-CIP gibi dallar birden çok proje türünde ortak olacak (kütüphane mantığı).
- C) Dal = Paket tipli düğüm (Alt Düğümler). Yeni tablo yok ama dal ile düğüm kavramı karışır.
Öneri: B, yalnızca iki pilot A ile denenip yetmediği görülürse (DEC-SYS-013: yeni tablo ancak kanıtlı ihtiyaçta).

## 2. Süreç grafiği
Önceki Adım (Kalıplar, self-link) MEVCUT ama 52/52 boş. Sıra No yalnız görüntü sırası olsun.
Kurallar (ÖNERİ): Önceki Adım boş = başlangıç; bir satırın birden çok öncülü = birleşme (hepsi bitince); iki satırın aynı öncülü = paralel. Kapalı dalın adımı atlanır, yani "Uygulanmaz" sayılır ve sonraki adımın öncülü onun öncülüne geçer.
Çin ana zincir önerisi: CN-01→02→03→04→05→06→07→08→09→10→11→12→13. Dal satırları bağlandığı ana adımdan sonra paralel/ara adım (örn. Incoterm EXW dalı CN-06'dan sonra, CN-07 öncesi). Tam eşleme tablosu onaydan sonra çıkarılır.
Dal çakışması (dış inceleme, doğru): birden çok dal aynı anda açılabilir. Örn. Incoterm = FOB hem INCOTERM-FCA-FOB hem INCOTERM-ALICI-SIGORTA koşulunu sağlar. Dal modeli üst üste binen dallara izin vermeli; Proje Dalları projede birden çok açık dal tutar.
Açık sorular (grafik henüz tam değil): başarısız/bekleyen öncül, tek paralel kolun bitmesi, yeniden açılan adımın sonrakilere etkisi, döngü/tekrar. 'Uygulanmaz' ile 'Tamamlandı' ayrı durumlardır (CIF'te EXW adımı uygulanmaz, tamamlanmış sayılmaz). Kapalı dal atlaması yalnız görünümde değil, bağımlılık hesabında açık kural olmalı. Bunlar tasarlanıp test edilmeden süreç motoru tamamlandı denmez.
Uygulanmaz: ilerleme formülleri bu durumu yok sayıyor (MEVCUT). Önce etki analizi, formül değişikliği ayrı onay.

## 3. CN-13 çelişkisi
CN-13 (aylık kira/taksit tahsilatı) ANA dalında ama koşul "Çıkış Modeli = D". Eski kayıt yalnız D'ye bağlı. İş mantığı: A (iç leasing) taksiti Eximbank'a devrediliyor; B operasyonel kira ve D finance lease'te kira tahsilatı var; C satışta yok. Muhtemel doğru: koşul "Çıkış ∈ {B, D}". DÜZELTME (dış inceleme): satır iki işi birleştiriyor (kira/taksit tahsilatı + bakım/yedek parça takibi). Koşulu {B,D} yapmak A için bakım takibini düşürür. Seçenek 1: satırı ikiye böl (tahsilat: B/D; bakım: koşulsuz veya ayrı dal). Seçenek 2: tek satır, koşul {B,D}. Alternatifleri kullanıcıya bırak.
ONAY BEKLİYOR (iş kararı kullanıcıda); ben değiştirmedim.

## 4. Rol, fonksiyon, atama, ortaklık
Dört ayrı kavram:
1. Proje tarafı rolü (Proje Tarafları.Rol): firma projede ne.
2. Görev fonksiyonu: işi hangi uzmanlık yürütür (Hukuk, Finans, Lojistik...).
3. Gerçek atama (Süreç Adımları.Sorumlu Taraf): hangi firma/kişi.
4. Ortaklık/mülkiyet: kim kaç pay, doğrudan/dolaylı. Proje Tarafları.Pay Oranı (%) bunu rol ile karıştırıyor (MEVCUT sorun). ÖNERİ: ortaklık ayrı modellenir (ayrı karar, şimdi yapılmaz).
Mevcut Sorumlu Rol (bu kalıpta) metni karışık: SINOMACH, SPC (taraf), Hukuk, Finans (fonksiyon), "Hukuk / SPC" (ikisi birden). Tek Sorumlu Türü alanı bileşik değerleri taşıyamaz.
ÖNERİ v3 (ONAY BEKLİYOR, alan değişikliği): v2'deki 'Sorumlu Türü'nü Sorumlu Fonksiyon olarak yeniden adlandır' önerisi YANLIŞTI. Canlı şema: Sorumlu Türü seçenekleri 'Görev fonksiyonu' ve 'Proje tarafı rolü' (alan 12921532), yani atama KATEGORİSİ; Hukuk/Finans gibi değerleri taşımaz. Doğrusu: Sorumlu Türü kalsın (istenirse 'Sorumlu Atama Türü' adı, Kademe B); eklenecek alanlar: Sorumlu Fonksiyon (Hukuk, Finans, Lojistik, Gümrük...), Gerekli Proje Tarafı Rolü (Proje Tarafları.Rol listesiyle aynı), (gerçek firma) Sorumlu Taraf MEVCUT (12921533), Sorumlu Kişi (kişi kaydı sistemi hazır olunca). Tek seçim mi çoklu seçim mi: pilotla karar (bir iş birden çok fonksiyon/taraf isteyebilir). Sorumlu Rol (bu kalıpta) metni veri eşlemesi bitmeden SİLİNMEZ (Kademe C). Yeni alanlar kullanılacağı anda eklenir; kullanılmayan alan açılmaz (hayalet alan riski).
Tablo yok: Roller tablosu açılmaz.

## 5. Modül
13 seçenekli tek seçmeli alan yeterli (düğüm → modül, tür → etkin modüller). Ayrı Modüller tablosu yalnız modül bağımlılığı, sürümü veya alt modülü gerektiğinde. Şimdilik gereksinim kanıtlanmadı: açılmaz. İlk iş: 46 düğümün Süreç Modülü alanını doldurmak (veri işi, Kademe A, onaydan sonra).

## 6. UUID uzlaştırması (UYGULANDI, kayıt: CHG-SYS-059)
Sıra: elle yazılı → -007 (e596114d…, 6984245e…) → -005 (1f3a8c52…, d92e47b0…). Güncel canlı değer sonuncusu.

## 7. Kalıp sürümü ve proje izolasyonu
Proje oluştururken kalıp satırları Süreç Adımları'na kopyalanır (adım adı, rol, belge kopyalanır), böylece kalıp sonradan değişse proje değişmez. Kalıp Satırı bağı yalnız izleme içindir.
ÖNERİ (ONAY BEKLİYOR): DÜZELTME: Proje Türleri tablosunda Sürüm alanı YOK (yalnız Süreç Kalıpları satırlarında Sürüm var). Önce sürümün nerede tutulacağına karar ver: (a) Proje Türleri'ne Sürüm alanı + Projeler'e Kalıp Sürümü, veya (b) satır sürümlerinin birleşimi. Karar verilmeden alan açılmaz. Düğüm düzenlemesi kuralı: kullanımda olan düğüm değiştirilmez; yeni sürüm düğümü açılır, eski Pasif.

## 8. 78 eski adım
Süreç Adımları ID 1-40, Çin K57 projesinin adımları olarak ÜRETİLDİ: CN-01..40 bu ID'lerden çıkarıldı (Açıklama alanında kaynak ID var). NOT: K57 bir DEMO projedir (Gerçek Veri = false); kalıp demodan çıkarıldı. K57 ait olma ve ad/anlam eşleşmesi henüz satır satır DOĞRULANMADI (alt-ajan doğrulaması 09.12 01:20'de kota nedeniyle kesildi). Aynı kaynaktan üretilmiş olmak bugün de aynı anlamı taşıdıklarını kanıtlamaz. ÖNERİ: ID n → CN-n Kalıp Satırı bağı (yalnız bağ alanı yazılır, eski veri değişmez). ID 41-48 (varlık olayı) ve 49-78 (diğer demoların Incoterm adımları) kalıpla eşlenmeden kalır; bilinçli karar.
Ön koşul: ID 1-40'ın gerçekten K57'ye ait olduğunu satır satır yeniden doğrula. Sonra K57 için Proje Dalları kayıtları (ANA + Incoterm/Ödeme/Çıkış değerlerine göre) açılır. Operasyonel tabloya yazı olduğu için onay gerekir.

## 9. Test planı (SYS-006'ya, aynı test kodu aranarak yazılacak)
T1 ortak düğüm: SDG-007 (Gümrük) hem Çin hem tahılda kullanılıyor; birinde proje adımı değişince diğeri etkilenmemeli.
T2 dal izolasyonu: Çin projesinde INCOTERM-CIF-CIP kapatılınca tahıl projesinin dalları aynı kalmalı.
T3 kalıp sonradan değişir: kopyalanmış proje adımı değişmemeli.
T4 Uygulanmaz: kapalı dal adımı ilerleme yüzdesini bozmamalı (şu an bozar; formül etkisi önce analiz).
T5 rol çözümü: fonksiyon ve taraf rolü ayrı okunmalı.
T6 arşiv: tamamlanan proje arşivde raporlanabilmeli.
Her test: beklenen, gerçek sonuç, kanıt (satır ID). Bağımsız doğrulama için ayrı oturum.

## 10. Git ve KNW neden geride
Git şema belgeleri yalnız araçlarla üretilir (tools/build_schema_docs.py → build_xray.py → schema_diff.py → build_field_dictionary.py, skill cin-exim-schema-refresh). 03.12'den beri çalıştırılmadı; yeni 5 tablo ve alanlar sonradan eklendi. KNW-005/006 elle güncellenen graf, yeni tablolar eklenmedi.
Plan (ÖNERİ): ayrı dal ai/claude/<görev-kodu>; skill ile şema yenile; KNW-005/006'ya 5 tablo düğümü + kenarlar (Baserow yazısı, onay); main'e birleştirme ayrı onay. Şimdi Git'e yazılmadı.

## 11. Oturum kuralı (SYS-009'a eklenmesi önerilir, ONAY BEKLİYOR)
Yazmadan önce SYS-010'da başka "Devam ediyor" oturum varsa dur. CHG/DEC/TASK kodundan önce son numarayı yeniden oku. Devam eden oturum kendini "Tamamlandı" yapmaz (başkasının satırını kapatmaz).
DÜZELTME (dış inceleme, doğru): salt 'Devam ediyor varsa dur' kuralı, kesilen oturumun satırı açık kaldığı için her yeni YZ'yi kilitler (ID 58 örneği). Kural: başka 'Devam ediyor' satır VARSA ve Son Değişiklik Zamanı taze (öneri: son 2 saat) ise dur ve kullanıcıya sor; bayatsa kullanıcıya bildir, onayıyla devral, kapatma. SYS-009'a eklemek ONAY BEKLİYOR.

## 12. Devir durumu ve sıradaki işler (09.12.2026 01:3x)
UYGULANDI: düğüm kütüphanesi (46), kalıplar (52, Taslak), UUID uzlaştırma kaydı, SYS-010 ID 56 doldurma. HİÇBİRİ TEST EDİLMEDİ.
Yapılmadı, onay veya doğrulama bekliyor, sırayla:
1. 78 eski adım: ID 1-40 K57 doğrulaması ve ad eşleşme tablosu (salt okunur; yapılacak). ID 41-78 neden ayrı kalır açıklaması.
2. Dal tasarım kararı (§1) ve çakışan dallar; CN-13 kararı (§3), kullanıcıda.
3. Rol alanı: yeniden adlandırma + 1 alan (§4), onay.
4. Önceki Adım doldurma (§2): kural ve Çin zinciri onaylanınca; 52 satıra yazı.
5. Sürüm modeli kararı (§7).
6. Test: T1-T6 gerçek test şartlarına çevrilecek (ön koşul, veri, adım, beklenen, gerçek, kanıt); SYS-006 kaydı yalnız gerçek sonuçla yazılır.
7. Git/KNW: ayrı dalda skill ile şema yenileme; KNW alan düzeyinde bağımlılık bilgisi; Git'teki AI_PLATFORM_TALIMATI.md SYS-001'i anmıyor (çelişki, dış inceleme beyanı, doğrulanmadı); main'e birleştirme onaylı.
8. İkiz emeklilik (Kademe C): taze tam yedek ve ayrı onay olmadan yok.
Dış denetim (zaman/UUID, beyan, doğrulanmadı): 55/55 tabloda UUID alanı var; 36 tabloda zaman alanı yok; SYS-008 'Oluşturma Tarihi' silinmez (4 kayıtta otomatik alandan farklı). Zaman alanı ekleme kararı TASK-ZAMAN-001'de (DEC-SYS-030) bekliyor.
Mevcut tam durum: SYS-010 ID 56 (bu oturum), ID 58 (-007, boş, kapatılmadı).

## 13. v3 ek tasarım notları (ÖNERİ, hiçbiri uygulanmadı)
### 13a. AND/OR birleşme
Önceki Adım (self-link) birden çok kayda bağlanabilir ama AND/OR mantığını taşımaz. Öneri: kalıp satırında tek 'Birleşme Kuralı' alanı (VE = tüm öncüller, VEYA = biri yeter; varsayılan VE). Satır başına tek kural yetmezse (karışık) ara düğüm satırı kullan. Alan ilk gerçek kullanımda eklenir. Engelli/bekleyen öncül: sonraki adım Bekliyor kalır; yeniden açılan adım: sonrakiler Bekliyor'a döner (motor kuralı, otomasyon gerektirir, henüz yok). Döngü/tekrar: ayrı 'tekrarlı' düğüm tipi (şimdilik yok, ihtiyaç kanıtlanınca).
### 13b. Uygulanmaz ve ilerleme formülleri (MEVCUT, canlı formül okundu)
Geçerli mi = Geçerli Incoterm/Ödeme/Çıkış alanlarının projedeki üç sabit eksenle eşleşmesi (isblank ise geçer). Geçerli Sayı = if(Geçerli mi,1,0). Geçerli Tamam Sayı = if(Geçerli mi && Durum='Tamam',1,0). Adım Kontrolü'nde Uygulanmaz dalı yok.
Sonuç: Durum='Uygulanmaz' bir adım Geçerli mi=true ise paydada kalır, paya girmez; ilerleme yüzdesini düşürür. Ayrıca bu üç sabit eksen yeni Dal Koşulu mekanizmasının İKİZİDİR (aynı işi iki yerde yapıyor). Düzeltme seçenekleri (ONAY BEKLİYOR, formül değişikliği, önce etki analizi): payda = Geçerli mi ve Durum<>'Uygulanmaz'; Adım Kontrolü'ne 'UYGULANMAZ – KAYIT KORUNUR' dalı. Uygulanmaz ≠ Tamam ≠ Engelli.
### 13c. CN-13 üç iş
Satırda iki iş var (kira/taksit tahsilatı, bakım/yedek parça); iş mantığına göre üçüncü olarak Eximbank kredi taksiti/tahsilat devri ayrı olabilir (A modeli). Önce dört çıkış modelinin (A iç leasing, B operasyonel kiralama, C satış, D finance lease) finansal ve operasyonel akışları çıkarılır, kullanıcıya sunulur; sonra satır bölünür. İş kararı kullanıcıda.
### 13d. Sürüm: kalıp paketi
Kalıp satırlarının ayrı Sürümü var, Proje Türleri'nin yok. Seçenekler: (1) Proje Türü sürümü, (2) satır sürümlerinin birleşimi (zayıf: paket kimliği yok), (3) Yayın Sürümü + değişmez manifest (proje oluşurken kopyalanan her adım kaynak Kalıp Satırı UUID'sini ve sürümünü taşır; bağımlılık, dal koşulu, zorunluluk, modül, süre de kopyalanır). Öneri: (3) ya da en azından (1) + kaynak UUID kopyası. Karar kullanıcıda; alan açılmaz.
### 13e. Oturum kilidi
2 saat eşiği kanıtlanmış değil, geçici eşik. Birlikte değerlendirilecek: oturum sahibi, başlangıç, son etkinlik, durum, oturum kimliği, devralma kaydı, kullanıcı onayı; ileride heartbeat/lease. YZ başka YZ'nin oturumunu otomatik kapatmaz.
### 13f. Aşırı uydurma riski
Kalıp bir OTOBÜS demo projesinden (K57) çıktı; Incoterm/Ödeme/Çıkış eksenleri Çin makine işine özgü. Tahıl, gayrimenkul, gemi, hisse alım satımı gibi türlere bu eksenler dayatılmamalı. Dal ve koşul tanımları tür bağımsız ortak katman, tür özel dallar ayrı tutulmalı.
## 14. Canlı kanıt (09.12.2026, salt okunur)
- Süreç Adımları ID 40 [Proje: Kazakistan 57 Otobüs – ÖMG Projesi (DEMO), Gerçek Veri=false; Incoterm DAP, Ödeme Seller's Credit, Çıkış D; ad 'Sözleşme sonu devir faturası ve mülkiyet tescil planını hazırla' = CN-40 ile aynı iş]. ID 41 aynı projeye bağlı ama varlık olayı (BUS-001 tahsilat takibi, makine/tahsis/sözleşme bağlı) → CN'ye eşlenmez.
- Örtüşen dal örneği: K57 (DAP) hem INCOTERM-DAP-DDP (CN-20) hem INCOTERM-ALICI-SIGORTA (CN-19) koşulunu sağlar.
- ID 1-40 hepsinin K57'ye bağlı olduğunun satır satır doğrulaması: dış rapor beyan ediyor; ben ID 40 ve 41'i okudum, kalanı HENÜZ okumadım.
- Süreç Kalıpları.Sorumlu Türü seçenekleri 'Görev fonksiyonu'/'Proje tarafı rolü'; Sürüm alanı Proje Türleri'nde yok, Kalıplar'da var.
