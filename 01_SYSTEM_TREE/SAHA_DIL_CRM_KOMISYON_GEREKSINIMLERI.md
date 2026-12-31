# Saha, çok dil, dış katılımcı, CRM, tedarik, finans ve komisyon gereksinimleri

**Durum: TASLAK. Kullanıcı onaylamadı.** 31.12.2026, Claude. Oturum: CLAUDE-20261231-001 (SYS-010).
Platformun adı: Çoklu Süreç Proje Yönetim Sistemi (kullanıcı beyanı, 31.12). CIN EXIM bunun içinde bir proje ailesidir.
Bu belge tablo tasarımı kararı değildir. Finans ve miktar tasarımının kaynağı `PROCESS_ARCHITECTURE_v1_1_I6_ALTI_ADAY_TABLO.md` ve `..._ANA_BELGE.md`'dir; burada tekrarlanmaz.

Durum etiketleri: **KULLANICI GEREKSİNİMİ · CANLIDA DOĞRULANDI · GİT'TE TASARLANDI · ÖNERİ · ONAY BEKLİYOR · ONAYLANDI · UYGULANDI · TEST EDİLDİ**.
Genel mimarideki yeri: `MASTER_SYSTEM_ARCHITECTURE.md`; süreç kavramları (modül, düğüm, kalıp, dal, adım): `PROCESS_ARCHITECTURE_v1_1_ANA_BELGE.md`. Burada tekrarlanmaz.

## A. Kullanıcının bildirdiği iş gereksinimleri
Durum: gereksinim. Bu işler için UYGULANDI yok, TEST EDİLDİ yok.

| No | Gereksinim | Kaynak |
|---|---|---|
| G1 | EMT (KZ/RU hububat), MEK (Çin makinesi, kiralama), GRM (Astana otel) | 31.12 beyanı |
| G2 | Aynı firma farklı proje ve dönemde farklı rolde | DEC-SYS-012, 018 |
| G3 | Projede çok sayıda tedarikçi, ihracatçı, depo, nakliyeci | DEC-SYS-034 |
| G4 | Süreçleri anlık yönetmek, kâr/zararı görmek | DEC-SYS-035 |
| G5 | Gümrük ayrı modül; projede birden çok Incoterm | 31.12 beyanı |
| G6 | Saha, çok dil, dış katılımcı, CRM, tedarik, finans, komisyon; birden fazla sevkiyat, saha gözetimi, dış kullanıcı yetkisi, gerçek ödeme/tahsilat, birden fazla komisyoncu | 31.12 kullanıcı mesajı |

Ayrıntılar (4 dil TR/RU/EN/ZH; fotoğraf, video, belge, GPS; beyan, uzaktan kontrol ve bağımsız doğrulama ayrımı; aday kaydı ve tanıştıran; çevrimdışı; kişisel veri) kullanıcının ilettiği GPT görev metninden gelir; tek tek onaylanmadı. Aynı metinden: UUID, okunur kod, takma ad, onaylı çeviri; malın uzaktan gösterilmesi; tedarikçi ve müşteri adayı, kaynak bulma; ticari anlaşma; fiziki yükleme, sevk, teslim alma.

## B. Canlı sistemde doğrulanan durum
Durum: CANLIDA DOĞRULANDI (31.12 okuması). Yapının varlığı doğrulandı; davranışı çalıştırılarak test edilmedi.

| İhtiyaç | Karşılayan tablo ve ilişki | Eksik |
|---|---|---|
| Firma ve rol | Firmalar; Proje Tarafları (Proje, Firma, Rol, Pay Oranı, Başlangıç, Bitiş). Rol: Aracı, Tedarikçi, Depo İşletmecisi vb. Tablo boş | Gözetim rolü yok |
| Kişi | yok | Kişi ve temsil kaydı |
| Tedarik | Ekipman Lotları (Tedarikçi → Firmalar); Sözleşmeler (tür: Alım) | Aday durumu, kaynak, tanıştıran |
| Birden fazla sevkiyat | Sevkiyatlar ↔ Ekipman Lotları; Bacak Sırası | Lot–sevkiyat miktarı |
| Ticari anlaşma, yükleme ve teslim | Sözleşmeler; Sevkiyatlar (Teslim Alım Tarihi) | Uzaktan mal gösterimi, yükleme kanıtı |
| Gözetim ve adım | Süreç Adımları (Sorumlu Taraf, Sorumlu Firma, Kanıt Belgesi) | Adım ↔ sevkiyat bağı |
| Belge ve kanıt | Belgeler (Dosya, Drive; Proje, Sevkiyat; türler arasında Ekspertiz, FAT, Teklif, LOI) | Gönderen, çekim zamanı, GPS, doğrulama düzeyi |
| CRM | Yazışmalar (Kimden/Kime Firma, Proje, Yanıt Durumu) | Fırsat, aktivite, kişi. "Yön" seçenekleri sabit firma çiftleri |
| Ödeme ve tahsilat | Geri Ödeme Planı (Fiili Ödeme Tarihi, Dekont No); Kira ve Tahsilat Planı (Tahsil Edilen USD); Giderler (Ödeme Durumu) | Tek tek para hareketi, kısmi ödeme, avans |
| Komisyon | Proje Tarafları'nda Aracı (birden çok satır olabilir) | Anlaşma, oran, matrah, hak ediş |
| Dil | yok | Dil ve çeviri |
| Dış kullanıcı yetkisi | yok | Giriş ve erişim sınırı |

### B1. Yalnız Git'te tasarlanan finans yapıları GİT'TE TASARLANDI
| Yapı | Git belgesi | Baserow'da canlı tablo | Test |
|---|---|---|---|
| Finansal Hareketler | `01_SYSTEM_TREE/PROCESS_ARCHITECTURE_v1_1_I6_ALTI_ADAY_TABLO.md` §1; `..._ANA_BELGE.md` §3.7 | **Yok** | Yok (masa başı pilot yalnız ihtiyacı gösterdi) |
| Ticari Dağılımlar | aynı belge §2; `..._ANA_BELGE.md` §3.7 | **Yok** | Yok |

Bunlar sistemin özelliği değildir.

### B2. Saha kanıtı zinciri
| Bağlantı | Durum |
|---|---|
| Süreç Adımı → Sorumlu Taraf → Proje Tarafları → Firma | Yapı CANLIDA DOĞRULANDI; veri yok (0/78, tablo boş), çalıştığı gösterilmedi |
| Süreç Adımı → Sorumlu Firma | CANLIDA DOĞRULANDI, 8/78 dolu |
| Süreç Adımı → görevli kişi | Kayıt bağı YOK; yalnız "Sorumlu" metni |
| Kişi → temsil ettiği firma | YOK |
| Süreç Adımı → sevkiyat veya lot | YOK |
| Sevkiyat ↔ Lot | CANLIDA DOĞRULANDI, 33/33 dolu; miktar YOK |
| Süreç Adımı → Kanıt Belgesi → Belgeler | CANLIDA DOĞRULANDI, 5/78 dolu |
| Belgeler → Sevkiyat | CANLIDA DOĞRULANDI; "Sevkiyat" 49/121. İkinci alan "Sevkiyatlar" (1/121) büyük olasılıkla devir dayanağı ters bağı (doğrulanmadı) |
| Belgeler → Lot | Doğrudan bağ YOK |
| Fotoğraf, belge | Dosya alanı CANLIDA DOĞRULANDI ama 0/121 dolu; Drive Linki 45/121 |
| GPS, çekim zamanı, gönderen | YOK |
| Doğrulama düzeyi | YOK; "Durum" tamamlanmayı gösterir, doğrulamayı değil |

Ek bulgu: "Adım Kontrolü" formülü Tamam adımda yalnız Not arar; kanıt belgesi olmadan adım geçer. Saha kanıtı Belgeler'e satır olarak eklenirse "Geçerli mi" doğru olan her satır gerekli belge sayacına girer.

### B3. Komisyon: mevcut alanlar yeterli mi
Durum: CANLIDA DOĞRULANDI şema karşılaştırması; TEST EDİLDİ yok.
| Senaryo | Mevcut alanlar | Sonuç |
|---|---|---|
| Birden fazla komisyoncu | Proje Tarafları'nda birden çok "Aracı"; Sözleşmeler'de birden çok satır | Taraf tutulur; Sözleşme türünde komisyon seçeneği yok |
| Sabit tutar | Sözleşmeler: Tutar, Para Birimi | Karşılanır |
| Yüzde, ton başına, kademeli | oran, matrah, birim alanı yok | Karşılanmaz |
| Hak ediş koşulu (tahsilat, yükleme) | Süreç Adımları sözleşmeye bağlanır; koşul ve tutar alanı yok | Karşılanmaz |
| Aşamalı ödeme | Giderler'de tutar, tarih, ödeme durumu var; sözleşme bağı yok | Komisyon anlaşmasına bağlanamaz |
| Kalan tutar | alan ve formül yok | Karşılanmaz |
| Esas alınan satış/alım | "Ana Sözleşme" bağı | Tek dayanak için kullanılabilir; sevkiyat bazlı matrah yok |

Sonuç: Sözleşmeler tek başına **yetersiz**. Ek alan mı, yeni tablo mu olacağı **kararlaştırılmadı**.

## C. Mimari öneriler
Durum: ÖNERİ. Hiçbiri uygulanmadı, test edilmedi.

Önce mevcut yapı: tedarikçiler Lot ve Sözleşme ile, aracılar Proje Tarafları ile, sevkiyatlar mevcut tabloyla tutulur.

| Öneri | Gerekçe | İlişkiler | Tekrar riski | Geri alma |
|---|---|---|---|---|
| Finansal Hareketler (yeni; İ6 adayı) | Kısmi ödeme ve avans yeri yok | Proje, Firma, Sözleşme, ilgili plan satırı | Ödeme bilgisi bugün 3 tabloda; "ödendi"nin tek kaynağı bu olmalı | Tablo silme Kademe C: taze yedek + onay |
| Ticari Dağılımlar (yeni; İ6 adayı) | Lot–sevkiyat–satış miktarı yok | kaynak, hedef, miktar, birim | Mevcut Lot↔Sevkiyat bağıyla çift bağ | Aynı |
| Komisyon yapısı (KARARSIZ: Sözleşmeler'e alan veya ayrı tablo) | B3: mevcut alanlar yetmiyor | Firma, Proje, Sözleşme, ödeme | Proje Tarafları "Pay Oranı" komisyon oranı sayılmamalı | Karar anında yazılır |
| Hak ediş ve ödeme | Ödeme bilgisi gerekir | Finansal Hareketler'den | Ayrı "ödenen" alanı açılmaz | Finansal Hareketler'den sonra tasarlanır |
| Firmalar'a aday durumu, kaynak, tanıştıran | Aday ≠ onaylı tedarikçi | tanıştıran → Firmalar | TASK-CRM-001 içinde yapılır | Boş alan kaldırma: Kademe C |
| Kişiler (yeni) | Sahadaki kişi ve temsilci | Firma, Proje Tarafları | TASK-CRM-001'in tablosu; ikinci kez açılmaz | Kademe C |
| Saha kanıtı | Denemeden sonra karar | Belgeler'e alan veya ayrı tablo | Belgeler'e eklenirse "Gerekli" sayaçları bozulabilir | Karar anında yazılır |
| Dil | Yalnız saha formu ve talimatı | Baserow'a yapı yok | 55 tablo çevrilmez | Form silinir |
| Dış kullanıcı | Baserow erişimi verilmez | Kayıt "doğrulanmadı" başlar | DEC-SYS-012, TASK-AUTH-001, TASK-YETKI-001 | Hesap kapatılır |

### ODK: çözüm değil, deneme adayı
Üreticiye göre fotoğraf, GPS, çok dil, çevrimdışı ve görev atama var (getodk.org; denenmedi). Collect uygulaması Android içindir. Doğrulanacaklar: Android; iPhone; Çin'den erişim; 4 dil; kişiye görev; fotoğraf/video/belge/GPS; çevrimdışı gönderim; dosya güvenliği ve sunucu yeri; maliyet; Baserow'a aktarımda çift kayıt olmaması; dış kişinin yalnız kendi görevini görmesi.

### Senaryolar (masa başı, denenmedi)
| Durum | EMT | MEK | GRM |
|---|---|---|---|
| Farklı tedarikçiler | lot ve alım sözleşmesi başına | üretici başına lot | danışman, satıcı: taraf satırı |
| Birden fazla sevkiyat | vagon bazında; parti bölünürse miktar eksik | lot–sevkiyat bağı hazır | sevkiyat yok; devir adımları |
| Saha gözetimi | yükleme, tartım | fabrika testi, seri no | otel durum tespiti |
| Dış kullanıcı yetkisi | yükleyici, gözetim: yalnız kendi görevi | fabrika temsilcisi: yalnız kendi lotu | ekspertiz: yalnız kendi raporu |
| Gerçek ödeme/tahsilat | avans, bakiye, satış tahsilatı: eksik | satıcı ödemesi eksik; kredi ve kira kısmen | kapora, taksit: eksik; otel varlığı yok (İ6: Varlıklar ertelendi, otel için yeniden bakılır) |
| Birden fazla komisyoncu | alış ve satış tarafında ayrı sözleşme | tedarik aracısı | emlak danışmanı |

Kişisel veri ve sınır ötesi aktarım İNCELENMEDİ; gerçek kişi verisinden önce KZ, RU, CN, TR mevzuatı incelenir. Git herkese açıktır; kişisel veri konmaz.

## D. Kullanıcı onayı bekleyen kararlar
Durum: ÖNERİ, cevap bekliyor.
1. Bir mal partisi birkaç sevkiyata bölünüyor mu; ödeme avans + bakiye mi? (ilgili bekleyen sorular: ANA BELGE §4 S2, S4, S10)
2. Saha telefonları Android mi, iPhone mu; Çin'de kullanılacak mı?
3. İlk deneme buğday vagon yükleme olsun mu?
4. A bölümündeki GPT kaynaklı ayrıntılar kabul ediliyor mu?

## E. Uygulanmış ve test edilmiş işler
UYGULANDI yok. TEST EDİLDİ yok.
(Proje Tarafları tablosu daha önce kurulmuş, boş.)

## F. Dosya, portal, dil ve doğrulama altyapısı
### F1. Mevcut dayanaklar
Drive dosya deposu, linkleri Baserow'da: ONAYLANDI (DEC-SYS-011, 027). Apps Script köprüsü: ONAYLANDI, kurulu değil. Birden çok HTML sayfa (Sites): ONAY BEKLİYOR (DEC-SYS-016). Belgeler'de Drive Linki, Drive Dosya ID: CANLIDA DOĞRULANDI. Dosya Kaydı tablosu (Drive ID, sürüm, özet): yalnız görev (TASK-DOSYAKAYIT-001), canlıda yok.

### F2. Zincir (ÖNERİ; kurulu değil)
Kullanıcı → yetkili HTML portalı → görev → merkezi yükleme servisi (Apps Script) → Drive → Baserow dosya indeksi ve ilişkileri → doğrulama.

| Hata | Önerilen çözüm |
|---|---|
| Mükerrer dosya | İçerik özeti (hash) aynıysa yeni dosya açılmaz, yeni bağ kurulur |
| Aynı dosyanın iki görevde kullanımı | Hata değildir: tek dosya kaydı, iki bağ |
| Yanlış proje | Proje kullanıcıdan seçtirilmez, görevden gelir |
| Kırık bağlantı | Zamanlanmış Drive–Baserow karşılaştırması |
| Eksik metadata | Görev, gönderen, zaman yoksa kabul edilmez |
| Yetkisiz erişim | Sunucu tarafında görev sahipliği kontrolü; token yalnız serviste |
| Başarısız yükleme | Gönderim kimliği benzersiz; yarım kalan "eksik" işaretlenir, tekrar denemede ikinci kayıt açılmaz |

Sahiplik: TASK-DOSYAKAYIT-001, DRIVE-001, MULTI-005, BEL-001 (dosya); WEB-001, DASH-002, APPS-001 (portal, servis); AUTH-001 (yetki).
Portal mı ODK mi: kararlaştırılmadı; aynı deneme ölçütleriyle karşılaştırılır.

### F3. Dil (ÖNERİ)
Arayüz, görev talimatı, kontrol listesi, form, bildirim, belge, rapor, terim ve süreç adları. Dil başına ayrı kayıt açılmaz; UUID ve kod aynı kalır. Onaysız makine çevirisi hukuk veya finans terimi olarak kesin sayılmaz.

### F4. Doğrulama düzeyleri (ÖNERİ)
Ayrı tutulur: firma beyanı · saha çalışanı bildirimi · fotoğraf/video kanıtı · uzaktan kontrol · bağımsız gözetim · yetkili onayı. GPS, saat ve dosya kaydı tek başına fiziksel durumu doğrulamaz.
Komisyonda ayrı izlenir: kim kazanır, anlaşma, esas alınan alım/satım, yöntem (sabit, yüzde, ton başı, kademeli), hak ediş, ödenen, kalan. Aracı, tanıştıran, satıcı ve komisyon alacaklısı aynı kişi sayılmaz.

## Görev sorumlulukları ve sıradaki iş ÖNERİ
| Görev | Sorumluluğu |
|---|---|
| TASK-CRM-001 | Kişi, banka hesabı, fırsat, aktivite, aday ve kaynak |
| TASK-AUTH-001 | Kullanıcı rolleri, giriş, proje yetkisi (dış katılımcı rolü dahil) |
| TASK-YETKI-001 | Önizle → onayla → yaz akışı ve yetki |
| TASK-ROL-001 | Rol sözlüğü, aracı rolü |
| TASK-MULTI-002 | Proje Tarafları ve Firmalar genel rolleri (tablo kurulu, görev açık) |
| TASK-MUH-001 | Fatura, ödeme/tahsilat, banka hareketi, cari (S10) |
| TASK-BEL-001 | Belge türleri ve belge alanları |
| TASK-DOSYAKAYIT-001 | Dosya kaydı: Drive ID, sürüm, özet |
| TASK-WEB-001, DASH-002, APPS-001 | Portal ve Apps Script servisi |
| TASK-PROC-001 | Süreç kütüphanesi, tedarik paketi |
| TASK-REG-001 | Ülke, mevzuat, gümrük ve GTİP referansı |
| TASK-SAHA-001 | Yalnız ortak iş: 4 dilde tek saha formu denemesi; kanıt zinciri gereksinimi (adım–kişi–firma–sevkiyat–kanıt–GPS–doğrulama); komisyon gereksinim analizi; denemeden önce kişisel veri kontrolü. Diğer görevlerin işini yapmaz, bağlantı noktalarını onlara iletir |

Görevi henüz olmayanlar: lot–sevkiyat miktar dağılımı (yalnız İ6 önerisi; TASK-BIRIM-001 birim alanıdır), otel varlığı.

Sıra: D cevapları; saha denemesi (SAHA-001); para hareketi (MUH-001) ve miktar (İ6); aday ve kaynak (CRM-001); komisyon; otel. Her yapı değişikliği ayrı onay ister.
Devralan AI: `AI_START.md` sırasından sonra bu belge ve SYS-010 CLAUDE-20261231-001.
