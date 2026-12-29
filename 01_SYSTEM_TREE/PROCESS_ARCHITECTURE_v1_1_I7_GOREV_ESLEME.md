# V1.1 İ7: Açık SYS-008 görevlerinin İ1–İ8 ile eşlenmesi

11.12.2026 · CLAUDE-20261211-006 · SYS-010 ID 69 · **ÖNERİ. Karar değil, test edilmedi.**

## Kapsam ve sınırlar

- SYS-008'de 98 satır var. Durumu "Tamamlandı" olmayan **93 satırın** hepsi aşağıda; İ ile ilişkili 32, ilişkisiz 61.
- Yeni görev açılmadı; başka görev değiştirilmedi veya kapatılmadı. "Birleştir/kapat" ifadeleri kullanıcı onayı bekleyen öneridir.
- Eşleme görev başlıkları ve açıklamaların baş kısmına dayanır; uzun metinler tam okunmadı. Operasyonel tablolar bu oturumda okunmadı.
- MCP aracında durum filtresi olmadığı için SYS-008 tek çağrıyla dosyaya alındı; yalnız kısa alanlar işlendi.

## Sonuç

1. İ1–İ6 çıktılarıyla birebir aynı işi isteyen görev görülmedi.
2. Büyük örtüşme: **31, 32, 33, 87** (süreç çekirdeği) ve **40**'ın finans kısmı.
3. İ8 kabul edilmeden bu görevlerde ayrı tasarım yapılmaması önerilir; aynı şey iki kez tasarlanabilir.
4. Yeni görev ihtiyacı görülmedi; İ işleri ID 98’de izlenmeye devam edebilir.

## İ bazında görünüm

| İ | Konu | İlişkili görev ID'leri (98 çatı hariç) |
|---|---|---|
| İ1 | Alan eşleme | 26, 31, 87, 91 |
| İ2 | Tasarım düzeltmeleri | 24, 26, 31, 32, 38, 39, 40, 50, 65, 71, 72, 73, 74, 87, 94, 96 |
| İ3 | Motor kural/test | 11, 13, 22, 33, 84, 88, 94 |
| İ4 | Buğday pilotu | 23, 25, 33, 73, 88, 89 |
| İ5 | Çin pilotu | 11, 12, 13, 14, 15, 22, 25, 33, 65, 71, 74, 88, 90 |
| İ6 | 6 tablo adayı | 23, 31, 38, 40, 50, 72, 89, 96 |
| İ8 | Tek belge + karar listesi | 12, 24, 71, 74, 94, 95 |

## A) İ işleriyle ilişkili görevler

| ID | Görev | İ | Örtüşme / mükerrerlik | Önerilen işlem |
|---|---|---|---|---|
| 11 | TASK-ASSET-001: Varlık Yaşam Döngüsü Kontrolü formülünü düzelt ve uçtan uca… | İ5, İ3 | Girdi | Açık kalsın; Varlıklar ERTELE olduğu için formül Makineler'de ele alınır. |
| 12 | TASK-ASSET-002: Kazakistan geri alma ve zilyetlik prosedürünü hukuk… | İ5, İ8 | Girdi | Açık kalsın; hukuk görüşünü İ8 listesinde 'uzman' kalemi yap. |
| 13 | TASK-ASSET-003: Varlık olayları için kanıt belge kontrolünü tamamla | İ3, İ5 | Kısmi | Açık kalsın; İ3 kanıt zorunluluğu (K4) ile aynı testte sınansın. |
| 14 | TASK-FIN-001: Seller's Credit için 12 ay anapara ertelemesi ve 5 yıl vade… | İ5 | Girdi | Açık kalsın; İ5 nakit açığıyla birlikte değerlendirilsin. |
| 15 | TASK-FIN-002: Kullandırım ve ödeme tarihlerini gerçek term sheet ile… | İ5 | Girdi | Açık kalsın; İ5'te vade tarihleri boş bulundu. |
| 22 | TASK-SEV-001: Sevkiyat Kontrolü: belgesi hiç bağlanmamış sevkiyat OK… | İ3, İ5 | Kısmi | Önce canlı doğrulama; kanıt kuralıyla birlikte test. |
| 23 | TASK-BIRIM-001: Emtiaya bağımsız miktar: Birim alanı ve 'Otobüs Adedi'… | İ4, İ6 | Girdi | Açık kalsın; Ticari Dağılımlar açılmadan miktar birimi netleşmeli. |
| 24 | TASK-INC-001: Incoterm Kuralları referans tablosu ve Geçerli Incoterm… | İ2, İ8 | Kısmi | Açık kalsın; Incoterm'in asıl kaynağı İ8 kararından sonra. |
| 25 | TASK-BEL-001: Belgeler: Drive Linki, Format, Örnek alanları ve eksik… | İ4, İ5 | Kısmi | Açık kalsın; Belgeler tutar/para birimi önerisi aynı onay paketinde sorulsun. |
| 26 | TASK-PRJ-001: Proje türü, tarafların proje bazında rolü,… | İ1, İ2 | Kısmi | 31, 32 ve 87 ile çakışıyor; yalnız örnek veri/kur kalemleri bırakılıp daraltma adayı. |
| 31 | TASK-MULTI-001: Projeler tablosunu çoklu proje ve Incoterm için genelleştir | İ1, İ2, İ6 | Büyük | İ8'e kadar ayrı yürütme. Kalan alan işleri ID 98 adım 6'ya birleştirme adayı (onayla). |
| 32 | TASK-MULTI-002: Proje Tarafları tablosu ve Firmalar rollerini genelleştir | İ2 | Büyük | Proje Tarafları tablosu açılmış, boş (ID 98 notu). Kalan veri taşıma = ID 98 adım 6; birleştirme adayı. |
| 33 | TASK-MULTI-003: Süreç Kalıpları: proje türü × Incoterm | İ3, İ4, İ5 | Büyük | CN ve TAHIL kalıpları var (İ4/İ5 notu). Doğrulanınca ID 98'e birleştirip kapatma adayı. |
| 38 | TASK-REF-001: Referans (sabit veri) tabloları: Vergi Oranları, Kur,… | İ2, İ6 | Kısmi | 50 ve 89 ile tek küme. Mevzuat Oranları ERTELE; tablo açma yok. |
| 39 | TASK-CRM-001: CRM katmanı: Firmalar ayrışması (Kişiler, Banka Hesapları),… | İ2 | Kısmi | Taraf kısmı 32'de kalsın; CRM kapsamı süreç dışı, açık. |
| 40 | TASK-MUH-001: Yönetim muhasebesi: Faturalar, Ödeme/Tahsilatlar, Banka… | İ2, İ6 | Büyük (finans kısmı) | 'Ödeme/Tahsilatlar, Banka Hareketleri' ayrıca tasarlanmasın; tek tasarım İ6 Finansal Hareketler. Fatura/cari kapsamı kalsın. |
| 50 | TASK-ARCH-002: Referans (ana veri) tabloları, firma ayışımı, muhasebe ve… | İ2, İ6 | Kısmi | 38, 39, 40 ile mükerrerlik adayı; çatı görev olarak daraltma veya birleştirme (onayla). |
| 65 | TASK-ROL-001: Rol modeli: aynı firma farklı rollerde (proje, sözleşme,… | İ2, İ5 | Kısmi | 32 ile birleştirme adayı (görev metni de bunu söylüyor). |
| 71 | TASK-ROL-003: Yapı B açık soruları (kullanıcıya) | İ2, İ5, İ8 | Girdi | Açık soruları İ8 tek karar listesine al. |
| 72 | TASK-SYS-BULGU-001: Canlı şema/kod bulguları: Proje Türü, Incoterm, panel regex | İ2, İ6 | Kısmi | 'Proje Türü yok' bulgusu eskimiş olabilir (Proje Türleri tablosu var); Sözleşmeler'de Incoterm yokluğu İ6 ile aynı. Canlı doğrula. |
| 73 | TASK-ROL-004: Ruhsat/izin TÜRÜ seçilebilir model tasarımı (DEC-SYS-023) | İ2, İ4 | Girdi | Açık kalsın; ithalat izni kontrol adımı İ4 boşluğuyla ilişkili. |
| 74 | TASK-ROL-005: İthalatçı/finansör yapısı seçim modeli (DEC-SYS-024) | İ2, İ5, İ8 | Girdi | Yapı seçimi sorularını İ8 listesine al. |
| 84 | TASK-TEST-001: Kademeli sağlık/test zinciri ve Test Günlüğü: mevcut… | İ3 | Girdi | Açık kalsın; İ3 BT testlerinin sonucu SYS-006'ya yazılacaksa önce bu alanlar doğrulanmalı. |
| 87 | TASK-PROC-001: Süreç kütüphanesi + tedarik paketi + proje-taraf modeli:… | İ1, İ2 | Büyük | Analiz taslağı yazılmış, kabul bekliyor. İ8'e girdi; İ8 kabul edilince 'yerine geçti' adayı. |
| 88 | TASK-DEMO-001: Demo projeden gerçek proje oluşturma (kopyala-eşle-aktif… | İ4, İ5, İ3 | Girdi | Açık kalsın; ID 98 adım 5 pilotunda kullanılır. |
| 89 | TASK-REG-001: Ülke ve mevzuat referans veri merkezi: kur, KDV/vergi,… | İ4, İ6 | Girdi | Açık kalsın; gerçek veri öncesi gerekli. 38'i genişletir. |
| 90 | TASK-DSCR-001: DSCR tanımını tek hale getir (CFADS / Net Nakit Akışı… | İ5 | Girdi | Açık kalsın; İ5 DSCR sonucu kesinleşmeden önce formül tanımı doğrulansın. |
| 91 | TASK-ALAN-001: Alan iş-anlamı katmanı: 1.043 alan için… | İ1 | Kısmi | Açık kalsın; İ1 öneri eşlemesidir, alan sözlüğü değildir. |
| 94 | TASK-TASARIM-001: Harici YZ incelemesinden tasarım ilkeleri: PROC-001,… | İ2, İ3, İ8 | Kısmi | Maddelerini İ8 hazırlanırken değerlendir; sonra kapatma adayı. |
| 95 | TASK-TEMIZ-BASLANGIC-001: YAMASIZ TEMİZ BAŞLANGIÇ: 'son çalışan sürüm' tanımı, test,… | İ8 | Kısmi | Kapsamı tüm sistem; İ8 yalnız süreç. Ayrı kalsın, İ8 belgesine atıf versin. |
| 96 | TASK-MIMARI-SAGLIK-001: Mimari sağlık incelemesi bulguları: rol alanı çoğalışı,… | İ2, İ6 | Kısmi | Rol bulgusu 32/65'te, şablon bulgusu 33/98'de izlensin; kalan bulgular açık. |
| 98 | TASK-PROC-002: Proje/süreç mimarisini uygulama: Çin kalıbı, ikiz emekli… | İ1–İ8 | Çatı | Bu işlerin sahibi; açık kalsın. Adım 1 metni İ4/İ5'teki kalıp durumuyla eskimiş olabilir, doğrula. |

## B) İ işleriyle ilişkisiz görevler

Buradaki mükerrerlik notları İ7 sırasında görülen yan bulgulardır; ayrıca doğrulanmalıdır.

| ID | Görev | İ | Örtüşme / mükerrerlik | Önerilen işlem |
|---|---|---|---|---|
| 1 | TASK-SYS-001: İkinci Baserow çalışma alanını hazırlama | — | Yok | Açık kalsın (yedek/klon zinciri 1→2→3). |
| 2 | TASK-SYS-002: Boş demo mimari yedek paketini oluşturma | — | Yok | Açık kalsın (yedek/klon zinciri 1→2→3). |
| 3 | TASK-SYS-003: Klonlama ve geri yükleme testi | — | Yok | Açık kalsın (yedek/klon zinciri 1→2→3). |
| 4 | TASK-SYS-004: SYS alanları ve bağlantılarının ikinci kontrolü | — | Yok | Açık kalsın (SYS/AI/CHAT/KNW işleri). |
| 5 | TASK-AI-BOOT-001: AI başlangıç yönergesini bağlantı ortamlarına yerleştirme | — | Yok | Açık kalsın (SYS/AI/CHAT/KNW işleri). |
| 6 | TASK-AI-HANDOVER-002: İkinci AI ile oturum devri testi | — | Yok | Açık kalsın (SYS/AI/CHAT/KNW işleri). |
| 7 | TASK-AI-AUTOLOG-003: Oturum kayıtlarının otomatikleştirilme imkânını… | — | Yok | Açık kalsın (SYS/AI/CHAT/KNW işleri). |
| 8 | TASK-SYS-005: Çift ilişki alanlarını eşleştirme ve sadeleştirme | — | Yok | Açık kalsın (SYS/AI/CHAT/KNW işleri). |
| 9 | TASK-SYS-006: Durum/öncelik alanlarını seçmeli yapma ve hedef tarih… | — | Yok | Açık kalsın (SYS/AI/CHAT/KNW işleri). |
| 10 | TASK-SYS-007: Zaman damgası standardı ve olay kaydı ayrıntısı | — | Yok | Açık kalsın (SYS/AI/CHAT/KNW işleri). |
| 16 | TASK-CHAT-001: CHAT sistemini Git'e ve protokole işle (Claude Code uygular) | — | Yok | Açık kalsın (SYS/AI/CHAT/KNW işleri). |
| 17 | TASK-CHAT-002: CHAT protokolünü platform ayarlarına koy ve sına | — | Yok | Açık kalsın (SYS/AI/CHAT/KNW işleri). |
| 18 | TASK-DASH-001: Kontrol paneli dosyasını Git'e ekle | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 19 | TASK-DASH-002: Paneli Apps Script + Google Sites'a taşı (otomatik güncel… | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 21 | TASK-AKTIF-001: Aktif alanı gerçek etki: görünümler ve formüller | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 27 | TASK-WEB-001: Paneli Google Sites'ta çalıştırma ve canlı Baserow… | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 28 | TASK-DRIVE-001: Drive klasör ağacı, kalıplar ve Belgeler Drive Linki akışı | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 29 | TASK-ORNEK-001: Örnek alanı ile Gerçek Veri bayrağı çakışması | — | Mükerrer adayı: 36 | 36 ile birleştirme önerisi (36'nın metni de söylüyor). |
| 30 | TASK-LOI-001: LOI ve Teklif adımları tüm süreç şablonlarında | — | Kapanış adayı | Metinde TAMAMLANDI, durum boş; bağımsız doğrulayıp R12 ile kapat (onayla). |
| 34 | TASK-MULTI-004: Panel: Baserow projeleri seçilsin, tüm sayfalar seçili… | — | Mükerrer adayı: 52 | Tek proje seçici görevine birleştirme önerisi. |
| 35 | TASK-MULTI-005: Dosya arama sayfası ve Dosya Kontrolü Drive linkini saysın | — | Küme: dosya arama (25, 41) | Süreç dışı; birlikte ele al. |
| 36 | TASK-ORNEK-002: Demo satır standardı ve demo işaretlerinin sadeleşmesi | — | Mükerrer adayı: 29 | 29 ile birlikte. |
| 37 | TASK-LOG-001: Kayıt boşlukları ve çoklu oturum çakışması | — | Küme: kayıt çakışması (78, 93) | Birlikte ele al. |
| 41 | TASK-DOSYAKAYIT-001: Dosya Kaydı tablosu: gerçek dosya, sürüm, Drive ID | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 42 | TASK-ARSIV-001: Proje arşivleme ve geri çağırma + sabit iş kodları | — | Küme: arşiv/proje kimliği (42, 44, 51) | 51 çatı olacak şekilde birleştirme değerlendirilebilir. |
| 43 | TASK-YETKI-001: Çok kullanıcılı yetkilendirme ve onaylı yazma akışı | — | Mükerrer adayı: 49 | 49'a (DEC-SYS-012) birleştirme önerisi. |
| 44 | TASK-SEC-001: Proje seçici: filtreli/aranabilir seçim ve proje kimlik… | — | Küme: arşiv/proje kimliği (42, 44, 51) | 51 çatı olacak şekilde birleştirme değerlendirilebilir. |
| 45 | TASK-DASH-003: Panel sadeleştirme: hayalet sayfalar, tek ekran düzeni,… | — | Yerine geçmiş (DASH-004) | İşlem yok; durum alanı boş. |
| 46 | TASK-YEDEK-002: Zamanlı yedek ve bütünlük kontrolü (Baserow → Git/Drive,… | — | Küme: yedek/otomasyon (46, 83, 97) | Örtüşme incelemesi; İ3 çalıştırıcı (K7) kararı 83'ü etkileyebilir. |
| 47 | TASK-AI-OPS-001: AI-opsiyonel işletme modu: sınırlı fonksiyonlu istek kutusu | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 48 | TASK-ARCH-001: Mimari: Baserow veri, Drive dosya, Sheets arşiv, Git… | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 49 | TASK-AUTH-001: Çoklu kullanıcı yetkilendirme: demo-yalnız, operatör,… | — | Mükerrer adayı: 43 | Ana görev olarak kalsın. |
| 51 | TASK-ARCH-003: Proje kimliği (UUID, kod, filtre alanları) ve arşiv/geri… | — | Küme: arşiv/proje kimliği (42, 44, 51) | 51 çatı olacak şekilde birleştirme değerlendirilebilir. |
| 52 | TASK-DASH-003: Panel v26: filtreli proje seçici ve kapsam kilidi (Git ve… | — | Mükerrer adayı: 34 | 34 ile birlikte; hangisi kalacak kullanıcı onayıyla. |
| 53 | TASK-DASH-004: Panel sadeleşme ve hayalet (gömülü eski) veri bloklarının… | — | Küme: panel (34, 52) | Süreç dışı. |
| 54 | TASK-KNW-001: KNW devir sistemi: UUID, Drive Dosya ID, ilişkili MD ve AI… | — | Yok | Açık kalsın (SYS/AI/CHAT/KNW işleri). |
| 55 | TASK-PANEL-NAV-001: Panel: sol açılır menü, üst hızlı erişim, Portföyüm ana… | — | Yok | Süreç İ işleri dışı (panel). |
| 56 | TASK-PANEL-EGT-001: Panel: Eğitim / Gerçek / Referans proje filtresi ve… | — | Yok | Süreç İ işleri dışı (panel). |
| 57 | TASK-PANEL-KNW-001: Panel: KNW konu/ilişki görünümü (Obsidian tarzı graf veya… | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 58 | TASK-PANEL-CFG-001: Panel yapılandırmayı Baserow'dan okusun (menü, modül, proje… | — | Yok | Süreç İ işleri dışı (panel). |
| 59 | TASK-KNW-002: Sistem Gelişim Tarihçesi MD'si ve KNW'ye tüm… | — | Yok | Açık kalsın (SYS/AI/CHAT/KNW işleri). |
| 60 | TASK-AI-TEST-001: AI devir testi (ChatGPT, Gemini, yeni Claude) – kullanıcı… | — | Yok | Açık kalsın (SYS/AI/CHAT/KNW işleri). |
| 62 | TASK-GRAF-001: Apps Script senkron betiği: Baserow'dan graf düğüm/kenar… | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 63 | TASK-GRAF-002: Alan ve formül düzeyi graf JSON'unu canlıdan yenile | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 64 | TASK-GRAF-003: Graf doğrulaması: eksik kenarları tamamla, 'Table' (620460)… | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 66 | TASK-DOC-001: MASTER_SYSTEM_ARCHITECTURE tanıtım belgesi | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 69 | TASK-GRAF-006: Graf soru seti ve bozukluk kontrolü | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 70 | TASK-ROL-002: Rol sözlüğü v0.2: ruhsat/izin veren kurum rolü | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 76 | TASK-SYS-KALITE-001: SYS kayıt kalitesi: durum alanları, SYS-010 ID 24, UUID… | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 77 | TASK-GRAF-007: 28.11 kabul testi bulgularının düzeltilmesi (B1, B3-B8) | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 78 | TASK-KIMLIK-001: Kalıcı kimlik (UUID) tasarımı ve tüm tablolarda denetimi | — | Küme: 37, 93 | Açık kalsın. |
| 79 | TASK-SIRA-001: GÜNCEL SIRALI AÇIK İŞLER LİSTESİ (tüm YZ'ler bunu okur ve… | — | Kılavuz satır | Kapatılmaz. |
| 80 | TASK-SYS-KALITE-002: Test dosyasındaki 'beş sistem' ifadesi ve SYS-010 ID 23/24… | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 81 | TASK-TEK-KAYNAK-001: Tek kaynak kuralını uygula: Git belgesi, Drive… | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 82 | TASK-ZAMAN-001: Oluşturulma ve Son Değişiklik Zamanı alanları: 45 tabloda… | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 83 | TASK-APPS-001: Apps Script kararı: yedek (A), Git anlık görüntüsü (B),… | — | Küme: yedek/otomasyon (46, 83, 97) | Örtüşme incelemesi; İ3 çalıştırıcı (K7) kararı 83'ü etkileyebilir. |
| 85 | TASK-KNW-003: KNW-005/006/007 yeterlilik ve boşluk analizi (yeni… | — | Küme: 91 | Açık kalsın. |
| 86 | TASK-GIT-YEDEK-001: Git'te yedek kuralını DEC-SYS-031 kademelerine uydur | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 92 | TASK-GEMINI-001: Apps Script + Gemini Flash üç aşamalı bilgi motoru… | — | Yok | Süreç İ işleri dışı; kendi akışında. |
| 93 | TASK-KOD-GUVENCE-001: Kayıt kodu çakışmasına teknik güvence ve R6 zaman… | — | Küme: 37, 78 | Açık kalsın. |
| 97 | TASK-OTOMATIK-KONTROL-001: Rutin kontrolleri YZ'siz çalıştır: günlük Seviye 0,… | — | Küme: yedek/otomasyon (46, 83, 97) | Örtüşme incelemesi; İ3 çalıştırıcı (K7) kararı 83'ü etkileyebilir. |

## Kullanıcıya sorulacaklar (İ8 tek listesine)

- **S9:** 31, 32, 33 ve 87, İ8 sonrasında ID 98 altında birleştirilsin mi?
- **S10:** MUH-001'in (40) ödeme/banka hareketi kısmı Finansal Hareketler tasarımına bırakılsın mı?
- **S11:** Yan mükerrer adayları (43/49, 34/52, 29/36) birleştirilsin, ID 30 doğrulanıp kapatılsın mı?

## Kalan iş

- İ8: v4.2 + V1.1 tek ana belge ve tek karar listesi.
- [Git yazma] Bu dosya `01_SYSTEM_TREE/PROCESS_ARCHITECTURE_v1_1_I7_GOREV_ESLEME.md` olarak `ai/claude/TASK-PROC-002-v1-1-plan` dalına (main'e değil). İ3–İ6 dosyaları da bekliyor.