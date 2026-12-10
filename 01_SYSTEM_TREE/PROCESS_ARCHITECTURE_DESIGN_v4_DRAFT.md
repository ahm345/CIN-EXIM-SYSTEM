# CIN EXIM — Süreç Mimarisi Tasarım Raporu v4.0 (TASLAK)

- Tarih: 10.12.2026
- Hazırlayan: ChatGPT GPT-6
- Durum: TASLAK — kullanıcı kararları ve pilot kabul testleri bekliyor
- Baserow veritabanı: 263856
- Dayanak: canlı SYS-009 v2.0; SYS-005 DEC-SYS-034/035/037/038; SYS-008 TASK-PROC-001/002; SYS-004 CHG-SYS-054..059; SYS-010 ID 56/58/59; canlı süreç tabloları.
- Sınırlama: Önceki v3 tasarım dosyası ve `envanter_78_52.md` bu oturumda erişilebilir değildi. Bu belge, v3'e satır satır revizyon iddiası taşımaz; canlı kaynaklardan ve test raporunun erişilebilen içeriğinden yeniden kurulmuş v4 taslağıdır.

## 1. Amaç ve karar disiplini

CIN EXIM tek bir iş türüne göre tasarlanmış kiralama takip aracı olarak kalmamalıdır. Ortak çekirdek; makine/ekipman, emtia, gayrimenkul ve gelecekteki diğer iş kollarını birbirine karıştırmadan taşımalıdır. Bir proje birden çok ülke operasyonu, şirket, tedarikçi, finansman dilimi, lojistik bacağı ve süreç dalı içerebilir.

Bu raporda üç statü birbirinden ayrılır:

- **CANLI / DOĞRULANDI:** Baserow'dan bu oturumda okunan bilgi.
- **ÖNERİ:** Mimari değerlendirme; kullanıcı kararı değildir.
- **KULLANICI KARARI BEKLİYOR:** Uygulamaya geçmeden önce açık karar gerekir.

SYS-005 DEC-SYS-037 kullanıcı yönünü ve genel mimari beklentileri kaydeder. DEC-SYS-038 ise Claude'un tasarım önerisidir; kullanıcı kararı değildir. DEC-SYS-034/035 iş gereksinimlerini tanımlar. Hukuk, vergi, gümrük, lisans ve finansal uygunluk yetkili insan onayı olmadan onaylanmış sayılmaz.

## 2. Canlı başlangıç durumu

10.12.2026 canlı Baserow kontrolü:

| Bileşen | Satır | İlişki / durum |
|---|---:|---|
| Projeler | 11 (önceki canlı sayım) | Çoklu proje örnekleri |
| Süreç Adımları | 78 | 0/78 Kalıp Satırı; 0/78 Proje Dalı |
| Süreç Kalıpları | 52 | 52/52 Düğüm bağlı; 0/52 Önceki Adım; 0/52 Sorumlu Türü |
| Süreç Düğümleri | 46 | 0/46 Süreç Modülü |
| Proje Türleri | 2 | Taslak tür kayıtları |
| Proje Tarafları | 0 | Henüz gerçek proje tarafı ataması yok |
| Proje Dalları | 0 | Henüz proje dalı örneği yok |

Ek canlı bulgular:
- 11 kalıp satırında Sorumlu Rol (bu kalıpta) metni içinde SINOMACH veya SPC firma adı bulunuyor; Sorumlu Türü boş.
- CN-08 ve CN-15 aynı Gümrük düğümüne bağlıdır, ancak iş açıklaması, dal koşulu ve Zorunlu değeri farklıdır. Bu nedenle otomatik olarak mükerrer/ikiz kabul edilmemelidir.
- CN-13 ANA dalında ve Zorunlu=true iken Dal Koşulu “Çıkış Modeli = D” şeklindedir. Bu bir mantık çelişkisi veya yanlış kapsam işaretidir; kullanıcı kararı olmadan değiştirilmemelidir.
- CN-19 alıcı sigortası koşulunda EXW/FCA/FOB/DAP/Sınır Teslimi bulunur.
- CN-20 teslim koşulunda DAP/Sınır Teslimi/DDP bulunur.
- “Sınır Teslimi” Incoterms 2020'nin resmi 11 kuralından biri değildir; yerel ticari tanım olarak kullanılıyorsa resmi Incoterm alanından ayrı tutulmalıdır.

## 3. Hedef kavramsal mimari

### 3.1 Ortak iş çekirdeği

Projeler, Firmalar, Sözleşmeler, Giderler ve Vergiler, Krediler, Geri Ödeme Planı, Belgeler, Sevkiyatlar, Gümrük İşlemleri, Kur Takibi, varlık ve tahsis kayıtları ortak iş verisi katmanını oluşturur.

Ortak çekirdek, her proje türünü aynı iş sürecine zorlamaz. Ortak alanlar yalnız gerçekten ortak olan anlamları taşır. Makineye özgü şasi/plaka/motor alanları emtia veya gayrimenkul kayıtlarına zorla uygulanmamalıdır.

### 3.2 Proje türü ve süreç modülü

- **Proje Türleri:** Bir projenin hangi iş ailesine ait olduğunu ve hangi süreç modüllerini kullanabileceğini tanımlar.
- **Süreç Modülü:** Finansman, Tedarik, Gümrük, Lojistik, Sigorta, Vergi, Belge, Varlık ve Tescil, Operasyon/Kiralama gibi tekrar kullanılabilir yetenek gruplarıdır.
- Modüller için ayrı tablo açılması şu aşamada önerilmez; mevcut Proje Türleri.Etkin Süreç Modülleri ve Süreç Düğümleri.Süreç Modülü alanları pilotta sınanmalıdır.
- Git'teki MODULES.md tablo/teknik modül haritasıdır; Baserow'daki Süreç Modülü ile aynı kavram değildir.

### 3.3 Süreç düğümü kütüphanesi

**Süreç Düğümleri** bir kez tanımlanan, tekrar kullanılabilir iş yeteneklerini temsil eder. Düğüm tanımı; amaç, kapsam, beklenen belge/kanıt, varsayılan görev fonksiyonu, modül ve sürüm bilgisini taşımalıdır.

Bir düğümün birden fazla proje türü ve süreç kalıbında kullanılması mümkündür. Ancak düğümün paylaşılması, tüm projelerde aynı koşul, aynı sorumlu veya aynı teslim noktasının geçerli olduğu anlamına gelmez. Bu parametreler kalıp satırı veya proje adımı bağlamında belirlenir.

KNW-005/006 bilgi grafı düğüm/kenarları ile Süreç Düğümleri karıştırılmamalıdır. KNW sistemin bilgi ve bağımlılık haritasıdır; Süreç Düğümleri işletme sürecinin kütüphanesidir.

### 3.4 Süreç kalıbı satırı

**Süreç Kalıpları** tablosunda her satır, belirli bir proje türü ve kalıp sürümü için belirli bir düğümün belirli sırada ve belirli dal koşuluyla kullanılmasını ifade eder.

Kalıp satırında bulunması gereken anlamlar:
- Proje türü ve kalıp/sürüm kimliği
- Süreç düğümü
- Sıra / ön koşul
- Dal kodu ve koşulu
- Zorunluluk veya koşula bağlı zorunluluk
- Görev fonksiyonu
- Sorumlu türü (görev fonksiyonu veya proje tarafı rolü)
- Beklenen belge/kanıt ve onay kapısı

Mevcut Önceki Adım çoklu bağlantısı tek başına AND/OR, paralel çalışma, birleşme ve koşullu geçiş semantiğini tam tanımlamaz. Bu semantik pilotta test edilmeden alanın doldurulması önerilmez.

### 3.5 Proje dalı ve proje süreci adımı

- **Proje Dalları:** Belirli bir projede açılan, beklemeye alınan, kapatılan veya tamamlanan süreç dalının gerçekleşen örneğidir.
- **Süreç Adımları:** Projede gerçekten yapılacak/ yapılan iş kayıtlarıdır. Kalıp satırından türetilir; fakat kalıp güncellenince geçmiş veya aktif proje adımlarının anlamı geriye dönük değişmemelidir.
- Bir dalın kapanması, o dala bağlı adımları silmek anlamına gelmez. Geçmiş ve kanıt korunur.
- Uygulanmaz durumu, ilerleme formülleri bu durumu paydadan çıkardığı ve bağımsız test edildiği zamana kadar kullanılmamalıdır.

### 3.6 Taraf, rol ve gerçek sorumlu

Üç ayrı kavram korunmalıdır:

1. **Proje Tarafı Rolü:** Firmanın proje içindeki ticari/operasyonel sıfatı (üretici, tedarikçi, ihracatçı, ithalatçı, depo işletmecisi, hizmet veren vb.).
2. **Görev Fonksiyonu:** İşi yapan uzmanlık/fonksiyon (Hukuk, Gümrük, Lojistik, Finansman, Muhasebe vb.).
3. **Gerçek Atama:** İlgili proje tarafı kaydına bağlanan gerçek firma/kişi.

Firma adı “Sorumlu Rol” alanına yazılmamalıdır. Mevcut Sorumlu Türü ve Sorumlu Taraf alanları bu ayrımı desteklemek üzere eklenmiştir; fakat canlı sayımda ilgili alanların tümü boş durumdadır. Proje Tarafları tablosu henüz boş olduğu için gerçek atama pilotta doğrulanmamıştır.

Proje Tarafları.Pay Oranı (%) ticari rol ile ortaklık/equity oranını karıştırabilir. Bu alanın anlamı kullanıcı kararıyla netleştirilmeden ortaklık oranı olarak kullanılmamalıdır.

## 4. Akış ve dallanma semantiği

Hedef süreç motoru aşağıdaki akış türlerini açıkça ayırt etmelidir:

- Ardışık: A tamamlanmadan B başlayamaz.
- Paralel: A ve B aynı anda yürüyebilir.
- AND birleşimi: C, A ve B'nin ikisi de tamamlanınca başlar.
- OR seçimi: C, A veya B seçeneklerinden biri seçilince başlar.
- Koşullu dal: Belirli Incoterm, ödeme yöntemi, çıkış modeli, ülke veya varlık türü seçildiğinde açılır.
- İsteğe bağlı kontrol: İş kuralı gereği zorunlu olmayan, fakat proje riskine göre açılabilen adım.

Örnek: (A VE B) VE (C VEYA D). Bu ifade yalnızca metin olarak değil, test edilebilir bir geçiş kuralı olarak tanımlanmalıdır. Mevcut şemada bu mantığın tam temsil edildiği kanıtlanmamıştır. Yeni tablo/alan tasarımı için pilot kanıtı ve ayrıca kullanıcı onayı gerekir.

## 5. Incoterms ve teslim koşulu tasarımı

Incoterm, yalnızca bir adım açma/kapatma anahtarı değildir. Sözleşmede seçilen resmi kural, sürüm (Incoterms 2020) ve tam adlandırılmış yer/nokta ile birlikte değerlendirilmelidir. Proje geneli, sözleşme ve sevkiyat bacağı farklı ticari koşullar taşıyabilir; hangi seviyenin ana kaynak olduğu kararlaştırılmalıdır.

Incoterms 2020 resmi 11 kural: EXW, FCA, CPT, CIP, DAP, DPU, DDP, FAS, FOB, CFR, CIF.

Tasarım önerisi:
- “Sınır Teslimi” resmi Incoterm seçeneği olarak kullanılmamalı; gerekiyorsa ayrı teslim/operasyon terimi olarak tutulmalı.
- CPT, DPU, FAS ve CFR için kullanılan projelerde ilgili koşullu süreç dalları eksiksiz tanımlanmalı.
- EXW'de ihracat gümrük işlemi alıcı sorumluluğuna geçebilir; FCA ve diğer kurallarda ihracat formaliteleri genel olarak satıcı sorumluluğundadır. Uygulama, sözleşmedeki özel düzenlemeler ve yerel zorunlu kurallarla ayrıca doğrulanmalıdır.
- DAP, DPU ve DDP teslim kanıtı aynı şey değildir: adlandırılmış teslim noktası ve DPU'da boşaltma yükümlülüğü süreç adımında açık olmalıdır.
- Taşıma sigortasının hangi tarafça yaptırılacağı yalnızca DAP veya başka bir Incoterm'den otomatik çıkarılmamalıdır; CIF/CIP gibi sigorta yükümlülüğü içeren kurallar ayrı ele alınmalıdır.

CN-08/CN-15 için öneri: aynı Gümrük düğümü paylaşılabilir; fakat ihracat beyanı ve ithalat beyanı ayrı iş/kanıt gerektiriyorsa iki ayrı süreç adımı olarak tanımlanmalıdır. EXW özelinde alıcı tarafından yürütülen ihracat formalitesi açık bir koşullu görev olmalıdır. Kullanıcı kararı ve süreç sahipleri teyidi olmadan mevcut iki satır birleştirilmemeli veya silinmemelidir.

## 6. Finans, senaryo ve raporlama ayrımı

Gerçek finans kayıtları ile senaryo varsayımları ayrılmalıdır:
- Krediler ve Geri Ödeme Planı gerçekleşen/bağlayıcı finansmanı;
- Senaryo Finansman Dilimleri ve Senaryo Ödeme Planı varsayımsal alternatifleri;
- Gerçek gelir-gider ile senaryo gelir-gider akışı ayrı kayıt setlerini temsil eder.

Dashboard/raporlar AI hesaplamasına bağımlı olmamalı; formüller veya bağımsız hesaplama motoru test edilmiş sonuçlar üretmelidir. Gerçekleşmiş işlem, güncel kur veya vergi oranı değişti diye geçmişte yeniden hesaplanmamalı; işlem tarihinde geçerli oran ve kur saklanmalıdır.

## 7. Sürümleme, klonlama ve geçmişin korunması

Önerilen kural: proje oluşturulduğunda kullanılan kalıp sürümü sabitlenir. Sonradan kalıp güncellendiğinde yalnız yeni projeler veya kullanıcı onayıyla seçilen revizyonlar etkilenir; mevcut proje adımları geriye dönük değişmez.

Pilot öncesinde şu seçenekler karşılaştırılmalıdır:
- Kalıp satırında sürüm numarası + proje üzerinde kullanılan sürüm işaretçisi;
- Proje oluşturulurken adım alanlarının kaynak kalıp sürümüyle birlikte anlık görüntü olarak kopyalanması.

Demo → gerçek proje dönüşümü yeni proje kaydı oluşturarak yapılmalı; demo kayıtları korunmalı, gerçek firmalar ve sözleşmeler demo taraflarının üzerine yazılmamalıdır. Gerçek projeye geçiş için zorunlu alan, belge, yetkili onay ve veri sınıflandırma kontrolü olmalıdır.

Arşivlenen proje silinmez. Aktif ve arşiv projeler aynı veri modelinde kalır; raporlar her ikisini de sorgulayabilir. Yoğun tek projenin ayrı Baserow ortamına taşınması ancak kapasite ölçümü, tek yazma kaynağı, proje UUID'sinin korunması ve geçiş/geri dönüş testiyle değerlendirilmelidir. Şu anda kapasite sınırı hakkında kanıt yoktur.

## 8. Açık bulgular ve kullanıcı kararları

Aşağıdaki maddeler uygulama talimatı değildir; karar bekleyen konulardır:

1. CN-13: A/B/C çıkış modellerinde kira/taksit tahsilatı ve bakım adımı nasıl çalışmalı? Her modelde zorunlu mu, yalnız D modelinde mi?
2. CN-08/CN-15: EXW'de ihracat beyanı tek iş mi, ihracat ve ithalat olarak iki ayrı iş mi? Genel gümrük kapatma adımıyla çakışma nasıl giderilecek?
3. CN-19: DAP dahil hangi koşullarda alıcı/satıcı sigorta yaptıracak? Bu ticari tercih mi, sözleşme yükümlülüğü mü?
4. CN-20 ve teslim kanıtı: DAP/DPU/DDP ve yerel “sınır teslimi” için ayrı teslim/boşaltma kanıtı gerekli mi?
5. “Sınır Teslimi” hangi yerel iş terimini ifade ediyor? Resmi Incoterm listesinden ayrılmalı mı?
6. CPT/DPU/FAS/CFR kullanan mevcut projeler için hangi dallar ve sorumlular açılmalı?
7. 11 kalıptaki SINOMACH/SPC ifadeleri firma mı, proje tarafı rolü mü, görev fonksiyonu mu? Her satır ayrı sınıflandırılmalı.
8. K57'ye özgü Eximbank/SPC/Khorgos gibi adlar genel kütüphane düğümünde mi kalmalı, yoksa proje/ülke parametresi mi olmalı?
9. “Tamam” durumu için hangi adımlarda Kanıt Belgesi zorunlu olmalı? Kanıtsız tamamlamada gerekçe/kişi onayı yeterli mi?
10. Kalıp sürümü proje oluşturulurken nasıl sabitlenecek?
11. Dal modeli proje alt projesi mi, Proje Dalları kaydı mı, yoksa ikisinin farklı amaçla birlikte kullanımı mı?
12. Proje Tarafları.Pay Oranı (%) rol oranı mı, ortaklık payı mı? Ayrıştırılmalı mı?
13. Incoterm'in tek doğruluk kaynağı proje, sözleşme veya sevkiyat bacağı mı? Bir projede birden fazla Incoterm olabilir mi?

## 9. Güvenli uygulama sırası (tasarım sonrası)

1. **Kararları netleştir:** Bölüm 8'deki kullanıcı seçimleri tek listede alınır; cevaplanmayanlar “Bilinmiyor / Karar bekliyor” kalır.
2. **Pilot tasarımı:** Rusya→Kazakistan buğday ve Çin makine/leasing iki pilot olarak ayrı ayrı modellenir.
3. **Kalıp doğrulama:** 52 kalıp ve 46 düğümün ad, anlam, kapsam, koşul, rol, belge ve modül anlamı pilot örneklerle doğrulanır.
4. **Süreç grafı testi:** Ardışık, paralel, AND, OR, koşullu dal ve birleşme örnekleri sandbox/masa başı testlerle sınanır.
5. **İlerleme formülleri:** Uygulanmaz, zorunlu, koşullu ve paralel adımların payda/pay hesapları bağımsız beklenen değerlerle test edilir.
6. **Kalıp sürümü ve demo kopyalama:** Yeni proje eski kalıp sürümüne sabitlenir; kalıp değişikliği mevcut projeyi değiştirmez; demo korunur.
7. **Proje izolasyonu:** İki pilot arasında firma, finansman, sevkiyat, belge, rol ve adım sızıntısı olmadığı kanıtlanır.
8. **Git senkronu:** Baserow 55 tablo / canlı şema, Git envanter ve bağımlılık belgeleriyle karşılaştırılır. Git main'e doğrudan yazılmaz; ayrı dal ve PR kullanılır.
9. **Bağımsız kabul:** Başka bir AI veya insan, yalnız SYS-009 + devir + mimari belgeleriyle sistemi okuyup aynı bulgulara ulaşabiliyor mu test edilir.

## 10. Uygulama dışı bırakılan işler

Bu taslak kapsamında hiçbir Baserow süreç kaydı değiştirilmedi. Aşağıdakiler yapılmadı ve ayrıca onay gerektirir:
- 78 eski adımın Kalıp Satırı veya Proje Dalı ile eşlenmesi;
- Önceki Adım bağlantılarının doldurulması;
- formül veya koşul değişikliği;
- alan/tablo silme veya ikiz emekliliği;
- “Uygulanmaz” durumunun aktif kullanımı;
- gerçek proje oluşturma veya demo verisini gerçeğe dönüştürme;
- Git main'e commit/merge;
- yedek/restore veya Apps Script canlı çalıştırması.

## 11. Kabul kriterleri

Tasarım ancak aşağıdaki koşullarla uygulamaya hazır sayılabilir:
- Her kalıp satırı bir süreç düğümüne ve geçerli proje türüne bağlıdır.
- Her süreç adımının hangi kalıp sürümünden ve hangi dal koşulundan türediği izlenebilir.
- Eski projeler yeni kalıp sürümünden etkilenmez.
- Paralel/AND/OR/koşullu geçişler örnek testlerle doğru sonuç verir.
- Uygulanmaz adımlar ilerleme paydasından çıkar; toplam ve tamamlanan sayıları bağımsız beklenen değerlerle eşleşir.
- Firma/rol/görev fonksiyonu ayrıdır; her gerçek atama proje tarafına bağlanır.
- Incoterm kuralları resmi 11 kural ve adlandırılmış teslim noktasıyla tutarlıdır.
- Gerçek kayıt ve senaryo kayıtları birbirine karışmaz.
- Her değişiklik için etki analizi, geri alma adımı, test sonucu ve SYS kaydı vardır.
- Bağımsız kabul testi PASS olmadan üretim kullanımı onaylanmaz.

**Sonuç:** Mevcut 52 kalıp ve 46 düğüm, kütüphane iskeletini oluşturuyor; ancak 78 proje adımı henüz kalıplara bağlanmadığı, modül/önceki adım/sorumlu türü alanları boş olduğu ve pilot proje testi yapılmadığı için süreç motoru üretime hazır değildir. İlk iş yeni tablo açmak değil; anlamı ve kararları sabitlemek, iki pilotta davranışı doğrulamak ve sonra kontrollü uygulamaktır.
