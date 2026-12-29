# İ3: Süreç motoru, birleşik kural ve test listesi

Tarih: 10.12.2026. Hazırlayan: Claude (Sonnet 5.5), oturum CLAUDE-20261210-003. Takip: Baserow SYS-008 TASK-PROC-002 (ID 98), iş İ3.

**Hepsi ÖNERİ. Karar değildir, uygulanmadı, TEST EDİLMEDİ.** Baserow'da tablo, alan, ilişki, formül veya operasyonel kayıt değiştirilmedi. Bu belge uygulama izni değildir.

Girdiler: V1.0 §7.1-7.8 ve §14 (28 test) [`teknik_mimari_v1_0_dis_ai.txt`, BEYAN]; v4.2 §2, §3, §4, §6, §7, §9; İ1/İ2 belgeleri (dal `ai/claude/TASK-PROC-002-v1-1-plan`, son commit 7e80d80); bu oturumda canlı şema okuması (Süreç Adımları, Süreç Kalıpları, Proje Dalları; yalnız salt okuma).

Etiketler: **CANLI** = bu oturumda canlı şemadan okundu. **v4.2** = v4.2'nin canlı beyanı, bu oturumda yeniden sayılmadı. **ÖNERİ**, **KARAR BEKLİYOR**, **TEST EDİLMEDİ**.

---

## 1. Canlı şemadan doğrulananlar (10.12.2026, salt okuma)

| Konu | Bulgu | Etkisi |
|---|---|---|
| `Süreç Adımları.Durum` | 5 seçenek: Bekliyor, Devam Ediyor, Tamam, Engelli, Uygulanmaz. **Onay Bekliyor, Başarısız, İptal yok.** | V1.0 §7.6'daki 8 durumdan 3'ü canlıda yok (yeni seçenek = Kademe A, onay ister) |
| `Geçerli Sayı` / `Geçerli Tamam Sayı` | `if(Geçerli mi,1,0)` ve `Geçerli mi ∧ Durum='Tamam'`. Uygulanmaz paydadan çıkmıyor | V1.0 §7.7 ve v4.2 §3 iddiası doğru |
| `Geçerli mi` | Adımdaki `Geçerli Incoterm / Ödeme Yöntemi / Çıkış Modeli` alanlarının proje değerini içermesi; alan boşsa geçerli. Proje değeri `join(...,'')` ile birleştiriliyor (formül metninden okundu, çalıştırılmadı) | Dal koşulunun bugünkü uygulaması bu. Kalıpta ayrıca serbest metin `Dal Koşulu` var: aynı kural iki yerde (v4.2 ikizlik riski doğru) |
| `Adım Kontrolü` | Tamam ve `Not` boşsa uyarı; `Kanıt Belgesi`ne bakmaz. `Varlık Olay Kontrolü` yalnız varlık olayı adımlarında `Kanıt Belgesi` sayar | V1.0 §7.8 doğru: genel kanıt denetimi yok |
| Süreç Adımları alanları | `Önceki Adım`, bağımlılık mantığı, kaynak kalıp **sürümü/koşulu/zorunluluğu/kanıt kuralı kopyası** alanı **yok**. Var: `Kalıp Satırı`, `Proje Dalı`, `Sorumlu Taraf`, `Kanıt Belgesi`, `Vade` | Adım, kalıbın içeriğini kopyalamıyor, yalnız bağlanıyor: **T3 bugünkü yapıyla sağlanamaz** |
| `Süreç Kalıpları` | `Önceki Adım` (kendine bağ) var; `Durum` Taslak/Aktif/Pasif; `Sürüm` metin; `Dal Kodu`, `Dal Varsayılan Durumu` (Açık/Kapalı/Koşullu), `Zorunlu`, `Dal Koşulu` (metin), `Sorumlu Türü` | Bağımlılık kalıp düzeyinde; adım düzeyine türetme gerekir. v4.2'nin Taslak→Yayında→Emekli'si canlıda Taslak→Aktif→Pasif adıyla var, ad değişmez |
| `Proje Dalları` | `Durum` Açık/Kapalı/Beklemede, `Açılış Tarihi`, `Kapanış Tarihi`, `Gerekçe`, Proje ve Adım bağı | İ2 §7'deki dal açma/kapama izi için yapı mevcut |
| `Geçerli Incoterm` seçenekleri | 12 değer: 11 resmi (EXW, FCA, FOB, CIF, CIP, DAP, DDP, CPT, DPU, FAS, CFR) + `Sınır Teslimi` (resmi Incoterm değil) | V1.0 §8 ile uyumlu |
| Sayılar (v4.2) | 78 adım, 52 kalıp satırı (hepsi 0.1 taslak), 46 düğüm; K57'de 27 geçerli adım; geçerli toplam 57 | Yeniden sayılmadı |

---

## 2. Çelişkiler ve boşluklar, çözüm önerileri

| Kod | Çelişki / boşluk | Kaynaklar | Çözüm önerisi |
|---|---|---|---|
| Ç1 | **Durum kümesi.** V1.0 8 durum; v4.2 engel/başarısızlık için yeni durum der; canlı 5 | V1.0 §7.6; v4.2 §3; CANLI | Hedef küme V1.0'ın 8'i. Önce yalnız **Başarısız** ve **İptal** eklenir (pilot ihtiyaç gösterirse); **Onay Bekliyor** pilot kanıtlamadıkça eklenmez (YAGNI) |
| Ç2 | **İptal paydası.** V1.0 tablosu İptal'i paydadan çıkarır; V1.0 §7.7 formülü ve v4.2 formülü yalnız Uygulanmaz'ı çıkarır. V1.0 tablosunda "Tamam: Payda ve payda" yazım hatası var (doğrusu: pay ve payda) | V1.0 §7.6-7.7; v4.2 §3 | İptal = onaylı iptal ise paydadan çıkar. Formül: `Geçerli mi ∧ Durum ∉ {Uygulanmaz, İptal}`. İptal seçeneği eklenene kadar yalnız Uygulanmaz. Karar İ3-K2 |
| Ç3 | **Öncülü karşılama.** v4.2: VE = Tamam veya Uygulanmaz, VEYA = biri Tamam. V1.0: ALL "tamamlanmalı", ANY "biri yeterli" | V1.0 §7.4; v4.2 §3 | VE: Tamam veya Uygulanmaz. VEYA: en az bir **Tamam**. Engelli, Başarısız, İptal, Bekliyor, Devam Ediyor, Onay Bekliyor karşılamaz. İptal adım insan onayıyla Uygulanmaz'a çevrilmedikçe sonrakini bloke eder (uyarı üretir) |
| Ç4 | **VEYA boş grup ve dışlayıcılık.** Tüm VEYA öncülleri Uygulanmaz ise kural yok. v4.2 "seçim kapanınca diğerleri Uygulanmaz" der, V1.0 ANY yalnız "biri yeterli" der | v4.2 §3; V1.0 §7.4 | VEYA = yeterlilik; diğer öncüller otomatik değişmez. Grup boşsa adım **hazır değil + uyarı "öncül grubu boş"**, insan karar verir. Dışlayıcı seçim ihtiyacı pilotta çıkarsa ayrı işaret. Karar İ3-K3 |
| Ç5 | **Kapalı dal adımları.** V1.0: koşul sağlanmazsa adım oluşturulmaz, sonradan kapanırsa Uygulanmaz + gerekçe. v4.2 §2.7: "Uygulanmaz yaratılır veya hiç yaratılmaz" (açık). Canlı: kapalı = `Geçerli mi=false` | V1.0 §7.5; v4.2 §2.7; CANLI | **Yeni üretimde** koşulu sağlanmayan dal için adım üretilmez. **Açılmış dal sonradan kapanırsa** Tamam olmayan adımlar Uygulanmaz + `Proje Dalları.Gerekçe/Kapanış Tarihi`; Tamam olanlar Tamam kalır, hiçbiri silinmez. **Mevcut 78 adım** `Geçerli mi=false` ile kalır, dokunulmaz. "19 açık / 21 kapalı" kalıp satırı sayısıdır |
| Ç6 | **Koşul üç yerde.** Adım: üç `Geçerli *` alanı (canlı); kalıp: `Dal Koşulu` metni; V1.0: `Dal Koşulu JSON`, alan yolları `trade_leg.*` (tablo yok, Incoterm kaynağı S1'e bağlı) | V1.0 §7.3; v4.2 §8.B | Yeni alan açılmaz. Kural kaynağı kalıp koşuludur; adımdaki üç alan onun makine okunur kopyası olarak kalır. JSON yalnız pilotta metin yetmezse; alan yolları proje düzeyiyle (`project.incoterm`...) yazılır, `trade_leg.*` Incoterm kaynağı kararından sonra. **Güvenlik kuralı her halde sabit:** yalnız tanımlı alan ve operatörler, `eval` yok |
| Ç7 | **Sürüm manifestinin yeri.** V1.0: `Proje Olay Günlüğü`ne JSON (tablo yok, İ2'de ertelendi). v4.2: adımda içerik kopyası | V1.0 §7.2; v4.2 §4; İ2 §7 | Taşıyıcı **adımdaki kopya** (kaynak kalıp UUID, sürüm, dal kodu, koşul, zorunluluk, kanıt kuralı, sorumlu fonksiyon, modül). JSON manifest, Olay Günlüğü kararı verilirse eklenir. Bugün bu kopya alanları yok (yeni alan, onay ister) |
| Ç8 | **Yeniden açma.** V1.0: Devam Ediyor'a döner, olay günlüğüne yazılır. v4.2: sonrakiler Bekliyor'a döner ama Tamam sonuçlar otomatik bozulmaz | V1.0 §7.6; v4.2 §3 | Adım Devam Ediyor olur. Onu öncül bekleyen **Tamam olmayan** sonrakiler hazır değil. **Tamam olan** sonrakiler değişmez, "yeniden doğrulama gerekli" uyarısı alır, insan onaylar. Kayıt yeri: Olay Günlüğü yok; İ2 §7'ye göre çözüm olmadan gerçek veriye geçilmez. Karar İ3-K6 |
| Ç9 | **Kanıt kuralı.** V1.0: 3 seviye + JSON. İ2 §10: `Beklenen Belge` + kalıpta tek "kanıt gerekli" işareti | V1.0 §7.8; İ2 §10 | İ2 §10 (daha yeni, sade) geçerli. **Baserow formülü Tamam'ı engelleyemez, yalnız uyarı üretir**; gerçek engelleme uygulayıcı ister (Ç12). Hangi adımlarda zorunlu: v4.2 §8.A8 (kullanıcı) |
| Ç10 | **Incoterm kaynağı.** V1.0 bacak; v4.2 sözleşme; canlıda yalnız `Projeler.Incoterm` ve `Sevkiyatlar.Incoterm`; birden çok Incoterm'de `Geçerli mi` formülünün davranışı belirsiz | V1.0 §8; v4.2 §8.B; İ2 §9 | Test BT-D8 ve BT-M21 Incoterm değerini **girdi** olarak verir, kaynağa bağlı değildir. Kaynak kararı S1 ile gelir |
| Ç11 | **Gecikme** yalnız v4.2'de var, V1.0 sessiz | v4.2 §3 | Kural SM-15 olarak alındı |
| Ç12 | **Çalıştırıcı yok.** Baserow formülleri bağımlılık zincirini yürütemez (BEYAN, test edilmedi); V1.0 #27 "AI kapalıyken çalışsın" der | v4.2 §2-3; V1.0 §14 | Otomasyon mu Apps Script mi: karar bekliyor (İ3-K7). Çalıştırıcı yokken SM-07, SM-12, SM-13, SM-16 yalnız **elle (masa başı)** sınanabilir |
| Ç13 | **Başarısızlık / iptal / tekrar** v4.2'de "şimdilik tanımsız" | v4.2 §3 | Ç1-Ç3 ile kısmen kapandı; "tekrar deneme" tanımsız kalır, pilotta sınanır |

---

## 3. Birleşik kural listesi (SM-01 ... SM-22)

Sütun "Canlı": mevcut yapı bu kuralı karşılıyor mu.

| Kod | Kural | Kaynak | Canlı |
|---|---|---|---|
| SM-01 | Üç katman ayrı: **Düğüm** (kütüphane), **Kalıp satırı** (türe özel kullanım), **Adım** (projedeki gerçek iş). Kalıp değişikliği eski adımların anlamını değiştirmez | V1.0 §7.1; v4.2 §1; DEC-SYS-039 ilke 5 | Üç tablo MEVCUT |
| SM-02 | Kalıp sürümü: Taslak → Aktif → Pasif. Aktif satır üzerine yazılmaz, değişiklik = yeni sürüm. **Taslak sürüm gerçek projede kullanılmaz** | V1.0 §7.2; v4.2 §2.3, §4 | 52/52 Taslak: bugün gerçek projede kullanılabilir sürüm yok |
| SM-03 | Proje oluşturma: tür seçilir, kalıp sürümü seçilir, parametreler girilir, koşullar **önizleme** olarak gösterilir; **onaylanmadan adım üretilmez**. Koşulu sağlanmayan dal için adım üretilmez | V1.0 §7.5; v4.2 §2.1-2.6 | Uygulayıcı yok |
| SM-04 | Üretilen adım kaynak kalıp UUID, sürüm, dal kodu, koşul, zorunluluk, kanıt kuralı, sorumlu fonksiyon, modülü **kopyalar** | V1.0 §7.2(4), §7.8(3); v4.2 §2.6, §4 | **Alanlar yok** |
| SM-05 | Koşul motoru yalnız tanımlı alan ve operatörleri kabul eder: `eq, ne, in, not_in, gt, gte, lt, lte, exists, all, any, not`. Metin kod olarak çalıştırılmaz | V1.0 §7.3 | Koşul metin; JSON yok |
| SM-06 | **Dal koşulu** (hangi dal açılır) ile **bağımlılık koşulu** (adım ne zaman başlar) ayrı tutulur | V1.0 §7.4; DEC-SYS-039 ilke 6 | Ayrı: dal koşulu MEVCUT, bağımlılık kalıpta `Önceki Adım` |
| SM-07 | **Hazır olma** (tabloya bak) | V1.0 §7.4; v4.2 §3 | Önceki Adım 0/52 dolu |
| SM-08 | Bağımlılık grafı yönlü ve döngüsüz; döngü yaratan bağ reddedilir | V1.0 §7.4 | Kural yok |
| SM-09 | Zorunlu: ana dalda ana süreçte; koşullu dalda dal açıkken zorunlu. İsteğe bağlı (`Zorunlu=false`, dal açık) tamamlanmazsa kapanışı engellemez | V1.0 §7.5; v4.2 §3 | `Kalıp.Zorunlu` MEVCUT, adımda yok |
| SM-10 | **Durum kümesi** (tabloya bak) | V1.0 §7.6 | 5/8 var |
| SM-11 | `Geçerli Sayı = Geçerli mi ∧ Durum ∉ {Uygulanmaz[, İptal]}`; `Geçerli Tamam Sayı = Geçerli mi ∧ Durum = Tamam`. Değişmeden önce eski formül metni SYS-004 "Önceki Durum"a TAM yazılır; Git FORMULAS.md/IMPACT.md bağımlıları kontrol edilir; regresyon testi şart (Kademe B) | V1.0 §7.7; v4.2 §3 | Uygulanmaz hâlâ payda |
| SM-12 | Engelli / Başarısız adım **tamamlanmış sayılmaz**; sonraki adımlar hazır değil, uyarı üretilir | V1.0 §7.6; v4.2 §3 | Engelli var, Başarısız yok |
| SM-13 | Yeniden açma: Ç8 çözümü | V1.0 §7.6; v4.2 §3 | Kayıt yeri tanımsız |
| SM-14 | Dal kapanışı: Ç5 çözümü. Geçmiş silinmez | V1.0 §7.5; v4.2 §2.7; DEC-SYS-039 ilke 8 | Proje Dalları yapısı MEVCUT (0 satır, v4.2) |
| SM-15 | **Gecikme:** `Vade < bugün ∧ Geçerli mi ∧ Durum ∉ {Tamam, Uygulanmaz[, İptal]}`. Geçersiz adım (Geçerli mi=false) uyarı üretmez (ID 33 örneği) | v4.2 §3 | Gecikme formülü okunmadı |
| SM-16 | **Kanıt:** kalıpta "kanıt gerekli" işareti taşıyan adımda `Kanıt Belgesi` boşsa Tamam geçersiz (uyarı/ihlal bayrağı). `Not` dolu olması kanıt sayılmaz | V1.0 §7.8; İ2 §10; DEC-SYS-039 ilke 9 | `Adım Kontrolü` Not'a bakar: yetersiz |
| SM-17 | Kanıttan istisna: gerekçe + yetkili onay kaydı şart | V1.0 §7.8 | Kayıt yeri tanımsız |
| SM-18 | Adım Tamam olması **finansal kayıt üretmez**. Finansal kayıt bir adımı kaynak gösterebilir. Planlanan ile gerçekleşen ayrı | V1.0 §7.5; v4.2 §5; DEC-SYS-039 ilke 7 | Finans tablolarında adım bağı yok (v4.2) |
| SM-19 | **Hazır kapısı:** zorunlu taraf rolü atanmamış, zorunlu parametre boş veya koşul çelişkiliyse proje "Hazır" olamaz | v4.2 §2.8 | Uygulayıcı yok |
| SM-20 | Sıfırdan proje serbest değil: yalnız kütüphane düğümleri; çekirdek (başlangıç, kanıt, kapanış) zorunlu gelir. Kütüphane dışı iş "geçici adım", terfi için ayrı onay | v4.2 §2 | Kural yok |
| SM-21 | Kuralları yürüten bir çalıştırıcı olmalı; sistem YZ olmadan çalışmalı | v4.2 §2-3; DEC-SYS-039 ilke 10; V1.0 #27 | **Yok** |
| SM-22 | Geçmiş silinmez; arşivlenen proje aynı veri modelinde kalır, raporlar aktif+arşivi birlikte okur. Demo ile gerçek veri karışmaz | v4.2 §4; DEC-SYS-039 ilke 8 | Arşiv testi yapılmadı |

### SM-07: hazır olma tablosu

| İlişki | Kural |
|---|---|
| Öncülsüz adım | Hazır (proje Hazır kapısını geçtiyse) |
| Ardışık (tek öncül) | Öncül Tamam veya Uygulanmaz |
| Paralel | Aynı öncülü paylaşan adımlar birbirini beklemez |
| VE | Her öncül Tamam veya Uygulanmaz |
| VEYA | En az bir öncül Tamam; diğerleri otomatik değişmez. Hepsi Uygulanmaz ise hazır değil + uyarı |
| Bileşik `(A VE B) VE (C VEYA D)` | **Hazır ⇔ A∈{Tamam,Uygulanmaz} ∧ B∈{Tamam,Uygulanmaz} ∧ (C=Tamam ∨ D=Tamam)** |

### SM-10: durum tablosu

| Durum | Canlı | Pay | Payda | Öncülü karşılar |
|---|---|---|---|---|
| Bekliyor | var | 0 | 1 | Hayır |
| Devam Ediyor | var | 0 | 1 | Hayır |
| Onay Bekliyor | **yok** (pilot ihtiyaç gösterirse) | 0 | 1 | Hayır |
| Tamam | var | 1 | 1 | Evet (VE ve VEYA) |
| Engelli | var | 0 | 1 | Hayır |
| Başarısız | **yok** | 0 | 1 | Hayır |
| İptal | **yok** (onaylı iptal) | 0 | 0 | Hayır, insan Uygulanmaz'a çevirene kadar |
| Uygulanmaz | var | 0 | 0 | Yalnız VE'de evet; VEYA'da Tamam sayılmaz |
| `Geçerli mi=false` (eski mekanizma) | formül | 0 | 0 | Nötr: Uygulanmaz gibi |

---

## 4. Birleşik test listesi

Sütun "Nasıl": **MB** masa başı (kayıt yazmadan), **PİLOT** İ4/İ5 kayıt bazında, **UYG** çalıştırıcı gerekir, **MODEL** gereken alan/tablo canlıda yok. "Bugün beklenen" sütunu canlı yapıya göre tahmindir, **hiçbiri çalıştırılmadı**.

### 4.1 Motor (BT-M)

| Kod | Test | Kaynak | Beklenen değer | Nasıl | Bugün beklenen |
|---|---|---|---|---|---|
| BT-M01 | Ardışık A→B | v4.2 §3 | A=Bekliyor: B hazır **hayır**; A=Tamam: **evet**; A=Uygulanmaz: **evet** | MB | UYG yok |
| BT-M02 | Paralel: B ve C aynı öncül A'yı paylaşır | v4.2 §3 | A=Tamam: B ve C **ikisi hazır**; B=Devam Ediyor iken C hazır **kalır** | MB | UYG yok |
| BT-M03 | VE: öncüller A, B | v4.2 §3 | (Tamam,Tamam) **evet**; (Tamam,Uygulanmaz) **evet**; (Tamam,Bekliyor) **hayır**; (Tamam,Engelli) **hayır + uyarı** | MB | UYG yok |
| BT-M04 | VEYA: öncüller C, D | v4.2 §3 | (Tamam,Bekliyor) **evet**; (Tamam,Tamam) **evet**, ikisi de Tamam kalır; (Bekliyor,Bekliyor) **hayır**; (Uygulanmaz,Uygulanmaz) **hayır + "öncül grubu boş" uyarısı** | MB | UYG yok |
| BT-M05 | `(A VE B) VE (C VEYA D)`, her biri {Tamam, Uygulanmaz, Diğer}: 81 kombinasyon | V1.0 #9 | **20 kombinasyon hazır, 61 hazır değil** (A,B∈{T,U}: 4; (C,D) ≥1 Tamam: 5; 4×5=20). Örnekler: (T,T,T,Diğer) evet; (T,U,T,Diğer) evet; (U,U,T,U) evet; (T,Diğer,T,T) hayır; (T,T,U,U) hayır+uyarı | MB | UYG yok |
| BT-M06 | Koşulu sağlanmayan dal oluşturulmaz | V1.0 #10 | Pilot A parametreleri (DAP, Seller's Credit, Çıkış D) için kalıp 40 satırdan **19 açık, 21 kapalı**; **üretilen adım = 19**, kapalı 21 için adım **0** | PİLOT | 78 adım zaten var (kopya yok) |
| BT-M07 | Açık dal kapanır | V1.0 #11 | Dalın adım sayısı kapanıştan önce ve sonra **eşit**; Tamam olanlar Tamam kalır (pay değişmez); diğerleri Uygulanmaz; `Proje Dalları.Gerekçe` ve `Kapanış Tarihi` dolu | PİLOT | Yapı MEVCUT |
| BT-M08 | Zorunlu / isteğe bağlı | v4.2 §3 | Zorunlu=false, dal açık, Bekliyor: proje kapanışı **engellenmez**; Zorunlu=true, Bekliyor: **engellenir** | MB | `Zorunlu` adımda yok |
| BT-M09 | Engelli / Başarısız | V1.0 #14 | Engelli adım pay=**0**, payda=**1**; sonraki adımlar hazır **değil**; uyarı **üretilir** | MB | Başarısız seçeneği yok |
| BT-M10 | Yeniden açma (Tamam → Devam Ediyor) | v4.2 §3; V1.0 §7.6 | Pay **1→0**; Tamam olmayan sonrakiler hazır **değil**; Tamam olan sonrakiler Tamam **kalır** + "yeniden doğrulama" uyarısı; olay kaydı **var** | MB | Kayıt yeri tanımsız |
| BT-M11 | Gecikme | v4.2 §3 | Vade geçmiş + geçerli + Bekliyor: gecikmiş **evet**; aynı adım `Geçerli mi=false`: **hayır** (ID 33 örneği); Tamam veya Uygulanmaz: **hayır** | MB | Gecikme formülü okunmadı |
| BT-M12 | Kanıt zorunlu adım, kanıtsız Tamam | V1.0 #15; v4.2 §3 | `Kanıt Belgesi` boş + Tamam: ihlal bayrağı **evet**; belge dolu: **hayır**. ID 52 gibi kanıtsız Tamam bayrak **alır** | MB | `Adım Kontrolü` yalnız Not'a bakar: **FAIL** (ID 52 genel adımda bayraksız) |
| BT-M13 | Kanıt istisnası | V1.0 #16 | Kanıtsız Tamam yalnız gerekçe **ve** yetkili onay kaydıyla geçerli; ikisinden biri eksikse bayrak **kalır** | MB | Kayıt yeri yok: MODEL |
| BT-M14 | **Pay/payda regresyonu** (Uygulanmaz, İptal) | V1.0 #13; v4.2 T4 | Veri seti: 11 adım; a1-a6 Tamam, a7 Uygulanmaz, a8 Engelli, a9 Devam Ediyor, a10 Bekliyor, a11 `Geçerli mi=false`/Bekliyor. **Bugünkü formül:** payda 10, pay 6, **%60,0**. **Önerilen formül:** payda 9, pay 6, **%66,7**. Varyant (İptal seçeneği var ve a9=İptal): payda 8, pay 6, **%75,0** | MB (formül değişmeden) | Bugünkü formül **%60,0** verir; öneri henüz uygulanmadı |
| BT-M15 | Döngü | V1.0 §7.4 | A→B→C→A bağı **reddedilir** (veya bayraklanır) | MB | Kural yok |
| BT-M16 | **Kalıp sonradan değişir** | V1.0 #12; v4.2 T3 | Kalıp 0.2 yayımlanınca mevcut adımın koşul, zorunluluk, kanıt kuralı, sorumlu alanları **aynı** | PİLOT | **FAIL beklenir**: adım kopya taşımıyor (§1) |
| BT-M17 | Taslak sürüm kullanımı | v4.2 §2.3, §4 | Taslak sürümle gerçek proje **açılamaz** | MB | 52/52 Taslak: ilk gerçek proje için Aktif sürüm **yok** |
| BT-M18 | Hazır kapısı | v4.2 §2.8 | Zorunlu rol atanmamış / zorunlu parametre boş / çelişkili koşul: proje Hazır **olamaz**. Pilot A: CN-19 (DAP + alıcı sigortası) çelişkisi, karar v4.2 §8.A3 gelene dek Hazır **olamaz** | PİLOT | UYG yok; Proje Tarafları 0 satır |
| BT-M19 | Önizleme onayı | v4.2 §2.5 | Kullanıcı onayı yoksa üretilen adım **0** | MB | UYG yok |
| BT-M20 | Sıfırdan proje | v4.2 §2 | Kütüphane dışı iş "geçici adım" olur, terfi onayı olmadan kütüphaneye **girmez**; çekirdek 3 adım (başlangıç, kanıt, kapanış) **otomatik gelir** | MB | Kural yok |
| BT-M21 | Birden çok Incoterm'de `Geçerli mi` | V1.0 #1; Ç10 | Proje {EXW, DAP}; adım `Geçerli Incoterm`={DAP}: **geçerli (öneri: herhangi biri eşleşirse)**. Canlı formül `join(...,'')` ile birleştirdiği için çok değerde **yanlış dönebilir** (çıkarım) | MB | Semantik S1'e bağlı: KARAR BEKLİYOR |
| BT-M22 | **Çalıştırıcı / AI kapalı** | V1.0 #27 | AI kapalıyken adım üretimi, hazır olma, ilerleme, dashboard hesapları **çalışır** | UYG | **FAIL/BLOCKED**: çalıştırıcı yok |

### 4.2 İzolasyon (BT-I)

| Kod | Test | Kaynak | Beklenen değer | Nasıl |
|---|---|---|---|---|
| BT-I1 | Ortak düğüm: SDG-007 (Gümrük) A'da değişir | v4.2 T1 | B projesinin adım sayısı ve içeriği **farksız (0 fark)** | PİLOT |
| BT-I2 | Dal izolasyonu | v4.2 T2 | A'da dal kapanınca B'nin dalları ve adımları **değişmez**; her `Proje Dalları` satırı **tek projeye** bağlı | PİLOT |
| BT-I3 | = BT-M16 (T3) | v4.2 T3 | BT-M16'ya bak | PİLOT |
| BT-I4 | = BT-M14 (T4) | v4.2 T4 | BT-M14'e bak | MB |
| BT-I5 | Rol çözümü (fonksiyon / taraf ayrı) | v4.2 T5 | `Sorumlu Türü=Görev fonksiyonu` (Hukuk, Lojistik, Finans): firma gerekmeden çözülür. `Proje tarafı rolü` (SINOMACH, SPC): `Proje Tarafları`ndan firmaya çözülür; taraf atanmamışsa **"sorumlu çözülemedi" bayrağı**. İlgili 11 satır | PİLOT (Proje Tarafları 0 satır; karar v4.2 §8.A6) |
| BT-I6 | Arşiv raporu | v4.2 T6; V1.0 #26 | Arşive alınan projenin adım ve kayıt sayısı arşiv öncesi ile **eşit**; rapor aktif+arşivi **birlikte** sayar | PİLOT |
| BT-I7 | Finansal kayıt sızıntısı | v4.2 T7 | A'nın kredisi, geri ödeme planı, tahsilatı B'nin görünümünde **0 kayıt** | PİLOT |
| BT-I8 | Çapraz bağ sızmaması | V1.0 #25 | Firma, sözleşme, finansman, lot, sevkiyat, belge, süreç adımı: **7 bağ türünün her birinde projeler arası çapraz bağ = 0** | PİLOT |
| BT-I9 | Demo → gerçek | V1.0 #24; v4.2 §2 | Demo kayıtlarının içeriği öncesi/sonrası **farksız**; yeni proje `Kaynak Demo Proje` bağı taşır; gerçek firma demo tarafın üzerine **yazmaz** | PİLOT (TASK-DEMO-001) |
| BT-I10 | Bağımsız okuyucu | V1.0 #28; v4.2 §9 P0 | Hafızasız YZ veya insan yalnız SYS-009 + devir rehberi + bu belgelerle **aynı bulgulara** varır (soru seti: Drive `GRAF_SORU_SETI_VE_KABUL_TESTI_v0.1.md`) | KULLANICI |

### 4.3 Finans (BT-F): çoğu için gereken tablo canlıda yok (MODEL)

| Kod | Test | Kaynak | Beklenen değer | Nasıl |
|---|---|---|---|---|
| BT-F1 | Adım Tamam finansal kayıt üretmez | V1.0 #17; v4.2 §5 | Adım Tamam yapılınca finans tablolarında **yeni kayıt = 0** | MB (bugün salt okuma ile sayılabilir) |
| BT-F2 | Kısmi ödeme/tahsilat ayrı hareket | V1.0 #18 | Planlı 1000: gerçekleşen 400 + 600 **iki ayrı kayıt**, toplam 1000, kalan **0** | MODEL (bugün tek alan `Tahsil Edilen USD`: **FAIL** beklenir) |
| BT-F3 | Mükerrer banka işlemi | V1.0 #19 | Aynı `Harici İşlem ID` + sıra ikinci kez girilince **reddedilir/bayraklanır** | UYG + MODEL |
| BT-F4 | Ters kayıt | V1.0 #20 | Yanlış kayıt **silinmez**; ters kayıt (−tutar) açılır, net etki **0** | MODEL |
| BT-F5 | Kur değişimi | V1.0 #21 | İşlemdeki kur saklıdır; kur sonra değişince geçmiş işlemin raporlama tutarı **aynı** | MODEL |
| BT-F6 | Vergi oranı geçerliliği | V1.0 #22 | Yürürlük dışı tarihli işlemde oran **uygulanmaz** | MODEL |
| BT-F7 | Uzman onayı | V1.0 #23 | Hukuk/vergi/gümrük onayı olmadan ilgili işlem **onaylı sayılmaz** | MODEL + KULLANICI |
| BT-F8 | Finans formülleri bağımsız beklenen değerle | v4.2 §5 ilke 3 | Kâr-zarar, nakit akışı, DSCR beklenen değeri elle hesaplanıp formülle karşılaştırılır; fark **0**. Dış rapor beyanları (Geri Ödeme Planı 66/69 tarih boş, DSCR 0'da 0) **önce canlıda doğrulanır** | MB |
| BT-F9 | Finansal kaydın kaynak adımı | v4.2 §9 P3 | `Kaynak Süreç Adımı` bağı olan kayıttan adıma izlenebilir | MODEL (bağ alanı yok) |

### 4.4 Ticari veri modeli (BT-D)

| Kod | Test | Kaynak | Beklenen değer | Nasıl |
|---|---|---|---|---|
| BT-D1 | Aynı projede 2 ticaret bacağı, farklı Incoterm ve para birimi | V1.0 #1 | İki bacak **ayrı** Incoterm ve para birimi taşır | MODEL (bugün `Projeler.Incoterm` tek değer: **FAIL** beklenir) |
| BT-D2 | Aynı firma, aynı projede birden çok rol | V1.0 #2 | `Proje Tarafları`nda aynı firma için **2 satır, farklı rol**, çakışma yok | PİLOT (yapı MEVCUT, 0 satır) |
| BT-D3 | Aynı firma, farklı projelerde farklı rol | V1.0 #3 | İki projede aynı firma farklı rolle **sorunsuz** | PİLOT |
| BT-D4 | Fatura → birden çok lot | V1.0 #4 | Σ dağıtım miktarı ≤ kalem miktarı; Σ tutar ≤ kalem tutarı | MODEL (İ2 §3, S2) |
| BT-D5 | Lot → birden çok sevkiyat | V1.0 #5 | Σ sevkiyat miktarı ≤ lot miktarı | MODEL |
| BT-D6 | Sevkiyat → birden çok lot | V1.0 #6 | Her lot satırı kendi miktarını taşır; sevkiyat toplamı = Σ lot satırları | MODEL |
| BT-D7 | Dağılım mutabakatı | V1.0 #7; İ2 §3 | Fatura kalemi→lot: Σ ≤ kalem; lot→sevkiyat: Σ ≤ lot; lot/sevkiyat→gümrük: beyan toplamı **=** Σ satırlar; **fark = 0** | MODEL. **Boşluk:** kalem miktarı/tutarı bugün kayıtlı değil (S2) |
| BT-D8 | 11 Incoterm için dal | V1.0 #8; v4.2 §7 | 11 resmi Incoterm'in her biri için kalıpta **dal tanımı veya açık "uygulanmaz" kararı**. Bugünkü beyan: **CPT, DPU, FAS, CFR dalları eksik (4)**. `Sınır Teslimi` resmi Incoterm sayılmaz, yerel teslim terimidir | PİLOT |

### 4.5 Pilot sayısal beklentiler (BT-P)

| Kod | Test | Kaynak | Beklenen değer |
|---|---|---|---|
| BT-P1 | Pilot A (Çin makine/leasing, Proje Türü 2, CN-01..40; DAP, Seller's Credit, Çıkış D) | v4.2 §6 | Kalıp: **19 açık, 21 kapalı**. K57 geçerli adım **27** (19 kalıp + 8 varlık olayı). Geçerli toplam **57** (27 + 30). Sayılar v4.2 beyanı, bu oturumda yeniden sayılmadı |
| BT-P2 | Pilot B (Rusya→Kazakistan buğday, Proje Türü 1, TAHIL-01..12) | v4.2 §6 | Kalıp 12 satır, yalnız TAHIL-09 koşullu: açık satır **11 veya 12** (TAHIL-09 koşula göre). Ürün/lot/kalite/depo modeli yok (BEYAN) |

---

## 5. Kaynak kapsama matrisi

**V1.0 §14, 28 test:** 1→D1, 2→D2, 3→D3, 4→D4, 5→D5, 6→D6, 7→D7, 8→D8, 9→M05, 10→M06, 11→M07, 12→M16, 13→M14, 14→M09, 15→M12, 16→M13, 17→F1, 18→F2, 19→F3, 20→F4, 21→F5, 22→F6, 23→F7, 24→I9, 25→I8, 26→I6, 27→M22, 28→I10. **28/28 eşlendi.**

**v4.2 T1-T7:** T1→I1, T2→I2, T3→M16, T4→M14, T5→I5, T6→I6, T7→I7. **7/7 eşlendi.**

**v4.2 §3 durum/olay satırları:** Ardışık→M01, Paralel→M02, VE→M03, VEYA→M04, Koşullu dal→M06/M07, İsteğe bağlı→M08, Engelli/başarısız→M09, Yeniden açılan→M10, Gecikme→M11, Tamam kanıtı→M12. "Başarısızlık/iptal/tekrar" Ç13 ile kısmen kapandı, **tekrar deneme tanımsız**.

**Yeni (iki kaynakta da olmayan) testler:** M15 (döngü, V1.0 §7.4 metni), M17, M18, M19, M20, M21, F8, F9.

**Toplam:** 22 motor + 10 izolasyon (2'si başka testin tekrarı) + 9 finans + 8 model + 2 pilot = **51 satır, 49 benzersiz test.**

---

## 6. Kullanıcıya gidecek kararlar (İ8'de tek listede; şimdi cevap gerekmez)

Varsayılan = bu belgedeki öneri; kullanıcı "onay" veya "değiştir" der.

| Kod | Karar | Öneri (varsayılan) |
|---|---|---|
| İ3-K1 | Durum kümesine Başarısız, İptal (ve gerekirse Onay Bekliyor) eklensin mi, ne zaman? | Başarısız ve İptal pilot ihtiyaç gösterirse; Onay Bekliyor eklenmez |
| İ3-K2 | Onaylı İptal ilerleme paydasından çıksın mı? | Evet |
| İ3-K3 | VEYA: yeterlilik mi dışlayıcı seçim mi; hepsi Uygulanmaz ise? | Yeterlilik; boş grup = hazır değil + uyarı |
| İ3-K4 | Hangi adımlarda kanıt zorunlu (= v4.2 §8.A8) | Kullanıcı belirler |
| İ3-K5 | Açılmış dal kapanınca Tamam olmayan adımlar Uygulanmaz olsun mu? | Evet, gerekçeyle |
| İ3-K6 | Yeniden açma ve kanıt istisnasının kayıt yeri | Olay Günlüğü kararına bağlı (İ2 §7) |
| İ3-K7 | Çalıştırıcı: Baserow otomasyonu mu Apps Script mi? | Pilotta kurallar masa başında doğru çıktıktan sonra |
| İ3-K8 | Çok değerli Incoterm'de adım geçerliliği (herhangi / hepsi / bacak bazlı) | S1 cevabına bağlı; geçici öneri: herhangi biri |

---

## 7. Sınırlar

- Hiçbir test çalıştırılmadı; "bugün beklenen" sütunu canlı şema metninden çıkarımdır.
- Bu oturumda **yalnız şema ve formül metinleri** okundu. 78/52/46 sayıları ve "Önceki Adım 0/52", "Proje Dalları 0 satır" v4.2'den alındı, yeniden sayılmadı.
- V1.0 ve iki dış inceleme BEYAN'dır; yalnız yukarıda canlıyla karşılaştırılan noktalar doğrulanmış sayılır.
- Baserow formülü değişikliği (SM-11) Kademe B'dir: onay + eski metnin SYS-004'e tam yazılması + regresyon (BT-M14) şart.
- Git'e yazılmadı (sohbet YZ'si Git'e yazamaz); bu dosyanın dala alınması KALAN İŞ [Git yazma].