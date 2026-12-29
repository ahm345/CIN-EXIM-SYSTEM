# Süreç Mimarisi v4.2: Birleşik hedef mimari (TASLAK, salt tasarım)

Tarih: 10.12.2026. Hazırlayan: Claude (SYS-010 ID 56, CLAUDE-20261208-005).
Durum: TASLAK. **Baserow'da hiçbir tablo, alan, ilişki, formül veya kayıt değiştirilmedi.** Git main'e yazılmadı. Kullanıcı kararı yerine geçmez.
Girdi: GPT v4 (dal `ai/gpt/surec-mimari-v4-20261210`, 0121ab6), Claude v4.1 ekleri (dal `ai/claude/surec-mimari-v4-1-devir-20261210`), kullanıcının getirdiği bağımsız denetim analizi (BEYAN, aşağıda iddia iddia kontrol edildi) ve bu oturumdaki canlı okumalar.
Etiketler: DOĞRULANDI-CANLI / ÖNERİ / KARAR BEKLİYOR / BEYAN / TEST EDİLMEDİ. Hiçbir madde "TEST EDİLDİ" değildir.

## 0. Getirilen analizin kontrolü: neresi doğru, neresi değil

| İddia | Kontrol | Sonuç |
|---|---|---|
| v4.1 dalı 4 dosya, 417 satır; GPT dalı 1 dosya 207 satır; ikisi main'e alınmamış, ayrı dallar | GitHub compare (62+195+110+50 = 417) | DOĞRULANDI-CANLI |
| Git main INVENTORY 50 tablo, canlı Baserow 55 | main 920d247; canlı tablo listesi 55 | DOĞRULANDI-CANLI |
| Claude 3 boş alan sildi (Kalıplar.Adım Türü, Kalıplar.Sorumlu Rol, Sözleşmeler.Incoterm), Kademe C kuralı atlandı | SYS-004 ID 70 (CHG-SYS-058) okundu; kayıt bunu zaten dürüstçe yazıyor | DOĞRULANDI-CANLI. Veri kaybı yok (alanlar boştu), ama kural ihlali. Çöp kutusu kontrol edilmedi |
| 5 yeni tablo mevcut (1368909/10/11/34/35) | Tablo listesi | DOĞRULANDI-CANLI |
| 0/52 Önceki Adım, 0/78 Kalıp Satırı, 0/46 Süreç Modülü | Önceki envanter | DOĞRULANDI-CANLI |
| Finansal olay ile süreç adımı arasında bağlantı tasarlanmamış | Şema okundu: Krediler, Geri Ödeme Planı, Kira ve Tahsilat Planı, Giderler ve Vergiler, Sevkiyatlar, Gümrük İşlemleri tablolarında **Süreç Adımları bağı yok**; yalnız Sözleşmeler ve Proje Tarafları'nda var | DOĞRULANDI-CANLI (yeni bulgu) |
| Proje oluşturma motoru, çalışma zamanı kuralları, iki dal kavramı ayrımı eksik | v3/v4.1 metinleri | DOĞRU, kabul. TASK-PROC-001 kapsamı "mevcut tabloya eşleme ve öneri" idi; hedef sistemin tamamı değildi |
| "Dal Kodu ile Dal Koşulu aynı bilgiyi taşıyor" kanıtlanmamış | v4.1 B.3 | KABUL. Kod = dal kimliği, koşul = çalışma kuralı olabilir. Gerçek ikizlik RİSKİ: aynı kural iki yerde (Süreç Adımları.Geçerli Incoterm/Ödeme/Çıkış alanları + Kalıp.Dal Koşulu). v4.1'deki ifade bu yönde düzeltilmiştir |
| "Proje Incoterm ile kalıp koşulu aynı iş değil" | Doğru: değer (proje/sözleşme) ≠ kural (koşul). Ben "aynı işi yapıyor" derken eski adım satırlarındaki kural alanlarını kastettim | KABUL, ifade netleştirildi |
| "40/40 anlamsal eşleşme ayrıca kanıtlanmalı" | Canlı karşılaştırma: Sıra No, Sorumlu Rol, Dal Koşulu, eski aşama 40/40 aynı; kalıp adları eski metnin kısaltması; satır satır insan onayı yok | KISMEN. Alan düzeyinde kanıtlı, anlam düzeyinde onay bekliyor; Baserow bağı 0/78 |
| 16 soruluk liste gereksiz uzun, teknik konular AI çözmeli | v4.1 §C | KISMEN DOĞRU. §8'de ticari kararlar (kullanıcıda) ve teknik öneriler (AI varsayılanı, kullanıcı yalnız onaylar) ayrıldı |
| "Alt proje" yeni kavram gibi sunuluyor | Şema: **Projeler.Üst Proje** ve **Kaynak Demo Proje** self-link alanları zaten var | Düzeltme: alt proje, ülke operasyonu ve demo kopyası için yeni tablo gerekmez; kullanımı doğrulanmadı |
| SYS-006 13 kayıt, SYS-003 5 yedek ayrıntıları | Bu oturumda yeniden okumadım | KONTROL EDİLMEDİ (daha önceki okumalarımla çelişmiyor) |

Sonuç: analiz büyük oranda isabetli. Asıl doğru eleştiri: şimdiye kadarki çalışma mevcut tabloları düzeltmeye ve ilişkilendirmeye odaklı; proje oluşturma, çalışma zamanı kuralları ve finans bağı hedef mimaride ayrı katmanlar olarak tasarlanmamıştı. Bu belge onları ekler.

## 1. Kavram hiyerarşisi ve mevcut Baserow karşılığı (ÖNERİ)

```
İş kolu / sektör ─┐
                  ├─ Proje türü (işlem modeli) ──> Süreç modülleri (Etkin Süreç Modülleri)
                  │        │                              │
                  │        └─ Sürümlü süreç kalıbı ──> Kalıp satırları ──> Süreç düğümü (kütüphane)
Proje ────────────┘                   │                  
  ├─ Alt proje / ülke operasyonu (Üst Proje)             
  ├─ Proje tarafları (firma x proje içi rol)             
  ├─ Proje içi operasyonel dallar (açık/kapalı)  <── koşullar (Incoterm, ödeme, çıkış, ülke...)
  └─ Süreç adımları (kalıptan türetilmiş canlı kopya) ──> belge, sözleşme, finansal olay
```

| Kavram | Mevcut Baserow karşılığı | Durum |
|---|---|---|
| İş kolu / sektör (makine, emtia, gayrimenkul...) | Yok; Proje Türleri.Tür Adı içinde örtük | KARAR BEKLİYOR: ayrı alan ancak ilk gerçek ihtiyaçta |
| Proje türü / işlem modeli | Proje Türleri (2 satır, taslak) | MEVCUT |
| Proje | Projeler (+ Proje Türleri, Üst Proje, Kaynak Demo Proje bağları) | MEVCUT |
| Alt proje, tedarik paketi, ülke operasyonu | Projeler.Üst Proje | MEVCUT alan, kullanımı doğrulanmadı |
| Süreç modülü | Süreç Düğümleri.Süreç Modülü (13 seçenek, 0/46 dolu) + Proje Türleri.Etkin Süreç Modülleri | MEVCUT, boş |
| Düğüm | Süreç Düğümleri (46) | MEVCUT |
| Sürümlü kalıp satırı | Süreç Kalıpları (52, hepsi 0.1-taslak) | MEVCUT, sürüm paketi kimliği yok |
| Proje içi operasyonel dal | Kalıp.Dal Kodu/Dal Koşulu (metin) + Proje Dalları (0 satır) | Seviye karışık: aşağıdaki karar |
| Süreç adımı | Süreç Adımları (78) | MEVCUT, kalıba bağsız |
| Taraf | Proje Tarafları (0) + Firmalar | MEVCUT, boş |

**Karar önerisi (iki "dal" kavramını ayır):** (a) *İş kolu / proje türü dalı* = proje açılırken tür seçimidir, Proje Dalları tablosuyla yönetilmez. (b) *Proje içi operasyonel dal* (Incoterm, ödeme yöntemi, çıkış modeli, ülke operasyonu gibi) = Proje Dalları tablosunun temsil ettiği seviye. Bu seçim yapılmazsa tür dalları ile Incoterm dalları karışır. Onay bekliyor.

## 2. Proje oluşturma akışı (ÖNERİ, TEST EDİLMEDİ)

1. Proje türü seçilir (kütüphanedeki türlerden).
2. Sistem o türün etkin süreç modüllerini gösterir; kullanıcı modül açıp kapatır (kapalı modülün düğümleri uygulanmaz sayılır).
3. Kalıp sürümü seçilir (yalnız "Yayında" olanlar; taslak sürüm gerçek projede kullanılmaz).
4. Proje parametreleri girilir: ülkeler, Incoterm(ler), ödeme yöntemi, çıkış modeli, taraflar (firma x rol), sözleşmeler.
5. Koşullar değerlendirilir; hangi dalların açılıp kapanacağı **önizleme** olarak gösterilir. Kullanıcı onaylamadan adım üretilmez.
6. Açık dalların kalıp satırlarından süreç adımları üretilir; her adım kaynak kalıp satırı UUID'sini, sürümünü, dal kodunu, koşulunu, zorunluluğunu ve sorumlu fonksiyonunu **kopyalar** (kalıp sonradan değişse adım değişmez).
7. Kapalı dalın adımları silinmez; Uygulanmaz olarak yaratılır veya hiç yaratılmaz (karar: kayıt korunsun mu, §3).
8. Doğrulama kapısı: zorunlu taraf rolü atanmamış, zorunlu parametre boş veya koşul çelişkili ise proje "Hazır" olamaz.

**Sıfırdan proje:** serbest değildir. Yalnız kütüphane düğümlerinden seçilir; çekirdek (başlangıç, kanıt, kapanış) zorunlu gelir. Kütüphanede olmayan iş "geçici adım" olarak işaretlenir ve kütüphaneye terfi için ayrı onay ister.
**Demo → gerçek:** yeni proje kaydı açılır, `Kaynak Demo Proje` bağı kurulur, demo kayıtları korunur; gerçek firma/sözleşme demo taraflarının üzerine yazılmaz.
**Uygulayıcı:** bugün Baserow'da bu akışı yürüten otomasyon yok (DOĞRULANMADI: otomasyon durumu okunmadı). "AI olmadan çalışsın" hedefi için Baserow otomasyonu veya Apps Script gerekir; hangisi KARAR BEKLİYOR ve önce pilotla kuralların masa başında doğru çıkması şart.

## 3. Süreç motoru çalışma kuralları (ÖNERİ, masa başı testle sınanacak)

| Durum / olay | Kural |
|---|---|
| Ardışık | Öncül Tamam veya Uygulanmaz ise adım hazır |
| Paralel | Aynı öncülü paylaşan adımlar birbirini beklemez ("birlikte uygun") |
| VE | Tüm öncüller Tamam veya Uygulanmaz |
| VEYA | Öncüllerden biri Tamam; seçim kapanınca diğerleri Uygulanmaz |
| Koşullu dal | Dal açılırken koşul değerlendirilir; kapalı dalın adımları nötr (Uygulanmaz ≠ Tamam) |
| İsteğe bağlı | Zorunlu=false ve dal açık: tamamlanmazsa kapanışı engellemez |
| Engelli / başarısız öncül | Sonraki adımlar Bekliyor kalır, uyarı üretilir (yeni durum seçeneği gerekir, onay) |
| Yeniden açılan adım | Sonrakiler Bekliyor'a döner; Tamam sonuçlar otomatik bozulmaz, insan onayı |
| Gecikme | Vade geçmiş, geçerli ve Tamam/Uygulanmaz değil; geçersiz adım uyarı üretmez (ID 33 örneği) |
| Tamam kanıtı | Kalıp satırında "kanıt gerekli" kuralı (karar 9); ID 52 gibi kanıtsız Tamam engellenir |
| Başarısızlık/iptal/tekrar | Pilotla tanımlanır; şimdilik tanımsız |

**Tek "Birleşme Kuralı" alanı yeterli mi:** KANITLANMADI. Pilotta (A VE B) VE (C VEYA D) örneği masa başında denenir; yetmezse birleşme grubu / ara düğüm yaklaşımına geçilir. Alan, ilk gerçek kullanımda eklenir (hayalet alan riski).
**Motor nerede çalışır:** Baserow formülleri bağımlılık zincirini tek başına yürütemez (BEYAN, test edilmedi); otomasyon/Apps Script gerekir.
**Uygulanmaz ilerleme formülü:** `Geçerli Sayı = if(Geçerli mi && Durum != 'Uygulanmaz',1,0)` önerisi korunur, onay + etki analizi + regresyon testi şart (şu an 0 Uygulanmaz satırı olduğu için bugün sonucu bozmuyor).

## 4. Sürüm ve geçmiş koruması (ÖNERİ)

- Kalıp sürümü yaşam döngüsü: Taslak → Yayında → Emekli. Yayında olan sürümün satırları değiştirilmez; değişiklik = yeni sürüm.
- Proje oluşurken kopyalanan adım: kaynak kalıp satırı UUID + sürüm + dal kodu + koşul + zorunluluk + kanıt kuralı + sorumlu fonksiyon + modül.
- Aynı UUID ile içerik değişmesi riski (analizdeki eleştiri, doğru): kaynak UUID tek başına yetmez; satırın o anki içeriği adımda kopya olarak durur, böylece kalıp değişse bile projenin hangi kuralla doğduğu kaybolmaz.
- Proje Türleri'nde Sürüm alanı yok (DOĞRULANDI-CANLI, v4.1 B.5). Seçenek (3) Yayın Sürümü + manifest önerisi sürer; karar kullanıcıda onayıyla.
- Arşiv: tamamlanan proje silinmez, aynı veri modelinde kalır; raporlar aktif+arşiv birlikte sorgular. Yoğun projenin ayrı ortama taşınması yalnız kapasite ölçümü, proje UUID korunumu ve geri dönüş testiyle değerlendirilir (şu an kapasite kanıtı yok).

## 5. Finans ve operasyon entegrasyonu (ÖNERİ)

**Canlı bulgu:** finansal ve operasyonel tablolar (Krediler, Geri Ödeme Planı, Kira ve Tahsilat Planı, Giderler ve Vergiler, Sevkiyatlar, Gümrük İşlemleri) bugün yalnız Proje (ve kısmen Sevkiyat/Sözleşme/Firma) üzerinden birbirine bağlı; **süreç adımına bağlı değil**. Yani "adım Tamam oldu, şu finansal olay doğdu" izi yok.
İlke: (1) Süreç adımı Tamam olması finansal kaydı otomatik yaratmaz; finansal kayıt bir adımı **kaynak** olarak işaret edebilir. (2) Gerçekleşen kayıtlar ile senaryo kayıtları ayrı kalır (Senaryo tabloları). (3) Kâr-zarar, nakit akışı, DSCR AI hesabı değil Baserow formül/rollup sonucudur; formüller bağımsız beklenen değerle test edilir. (4) İşlem tarihindeki kur/oran saklanır, geçmiş yeniden hesaplanmaz.
Aday düğüm → finansal/operasyonel kayıt eşlemesi (hepsi ÖNERİ, pilotta doğrulanacak): SDG-017 Peşinat → Giderler/Krediler; SDG-044 Seller's credit çekimi → Krediler + Geri Ödeme Planı; SDG-023 Kira/taksit tahsilatı → Kira ve Tahsilat Planı; SDG-027 İthalat vergisi/KDV → Giderler ve Vergiler; SDG-007 Gümrük → Gümrük İşlemleri; SDG-008 Lojistik → Sevkiyatlar; SDG-009 Sigorta → Sigortalar; SDG-016/033 Rehin/Escrow → Teminatlar.
Minimum yapısal değişiklik adayı: ilgili tablolara tek "Kaynak Süreç Adımı" bağı. Bu yeni alan olduğundan onay ister; önce mevcut bağlarla (Sözleşme, Belgeler) çözülüp çözülemeyeceği pilotta bakılır.
Dış rapor BEYAN'ları (Kur Takibi boş, Geri Ödeme Planı 66/69 tarih boş, DSCR borç servisi 0'da 0) bu tasarım için doğrulanmadı; finans panosu öncesi canlı doğrulama gerekir.

## 6. İki pilot (masa başı, ÖNERİ)

**Pilot A, Çin'den makine ithalatı + AIFC/Kazakistan kiralama (Proje Türü 2, CN-01..40):**
- Parametre (K57 demosundan): Incoterm DAP, Ödeme Seller's Credit, Çıkış D.
- Beklenen açık kalıp satırı: 19 (CN-01..13, CN-19, CN-20, CN-37..40); kapalı: 21. Bu sayı, K57'nin 27 geçerli adımıyla (19 kalıp + 8 varlık olayı) uyumlu (DOĞRULANDI-CANLI: geçerli 57 = K57 27 + diğer projeler 30).
- Taraflar: SINOMACH, SPC, TOO, Eximbank, taşıyıcı, sigorta; her biri Proje Tarafları'nda firma x rol olarak.
- Sınanacaklar: CN-19 (DAP + alıcı sigortası) çelişkisi, CN-13, CN-08/CN-15, Uygulanmaz.
**Pilot B, Rusya→Kazakistan buğday (Proje Türü 1, TAHIL-01..12):**
- Kalıp 12 satır, yalnız TAHIL-09 koşullu. Eksikler (BEYAN): ürün/lot/kalite/depo modeli yok; TAHIL için Incoterm dalları yok.
- Amaç: farklı bir tür kalıbıyla çalışma ve ortak düğüm (SDG-007/008/009) paylaşımı.
**İzolasyon testleri:** T1 ortak düğüm (SDG-007 A'da değişince B etkilenmez), T2 dal izolasyonu, T3 kalıp sonradan değişir (adım değişmez), T4 Uygulanmaz payda, T5 rol çözümü (fonksiyon/taraf ayrı), T6 arşiv raporu, T7 finansal kayıt sızıntısı (A'nın kredisi B'de görünmez). Test sonuçları gerçek çalıştırmadan yazılmaz.

## 7. Mevcut 78 / 52 / 46 ile uyumluluk

Anlamsal eşleşme (kalıp ↔ eski adım) ile gerçek Baserow bağı ayrı gösterilir:

| Konu | Anlamsal eşleşme | Baserow bağı |
|---|---|---|
| CN-01..40 ↔ eski adım ID 1-40 | 40/40 (açıklamada kaynak ID, Sıra No, Sorumlu Rol, Dal Koşulu aynı) | 0/78 |
| Eski adım ID 41-48 (varlık olayı) | Kalıp karşılığı yok | 0 |
| Eski adım ID 49-78 (30 demo adım) | Kalıp karşılığı yok | 0 |
| TAHIL-01..12 | Eski adım yok, kaynak yok | 0 |
| Kalıp → düğüm | 52/52 | MEVCUT |

| Sınıf | İçerik | Gerekçe |
|---|---|---|
| Olduğu gibi kullanılabilir (ÖNERİ) | 46 düğümün 43'ü (adı genel), 12 TAHIL iskeleti (doğrulama şartıyla), CN satırlarının genel adlı kısmı | Kütüphane iskeleti |
| Genelleştirilmeli | 11 kalıp adı (CN-03, 08, 09, 10, 14, 16, 18, 32, 33, 34, 39), 3 düğüm (SDG-015, 040, 045), 11 Sorumlu Rol metni | K57'ye özel adlar |
| Proje özelinde kalmalı | 8 varlık olayı (BUS-001 örnek veri), 30 demo adım | Kalıp değil örnek/kanıt verisi |
| Eksik | CPT/DPU/FAS/CFR dalları, Önceki Adım, Süreç Modülü, sürüm paketi kimliği | Pilot ve karar bekliyor |
Hiçbir kayıt silinmez veya değiştirilmez.

## 8. Kararlar

**A. Ticari/iş kararları (kullanıcıda, YZ bunları karara bağlamaz):**
1. CN-13: A, B, C, D çıkış modellerinde tahsilat ve bakım adımı nasıl işlesin, satır bölünsün mü?
2. CN-08/CN-15: EXW'de ihracat beyanı tek iş mi, iki iş mi?
3. CN-19: alıcı sigortası koşulunda DAP kalsın mı?
4. Teslim kanıtı: DAP/DPU/DDP ve yerel "sınır teslimi" için ayrı kanıt gerekir mi; "Sınır Teslimi" hangi iş terimi?
5. CPT/DPU/FAS/CFR dalları ve sorumluları.
6. SINOMACH/SPC: firma mı, proje tarafı rolü mü, fonksiyon mu (11 satır).
7. K57 özel adları genelleştirilsin mi.
8. "Tamam" için hangi adımlarda kanıt zorunlu.
9. Proje Tarafları.Pay Oranı (%): rol oranı mı, ortaklık payı mı.
10. Önceki Adım doldurma, Süreç Modülü doldurma, 78 adım eşleme, Proje Dalları pilot kayıtları: başlasın mı (kararlardan sonra, ayrı onay).

**B. Teknik/tasarım önerileri (AI varsayılanı; kullanıcı yalnız "onay" veya "değiştir" der):**
| Konu | Varsayılan öneri |
|---|---|
| Dal seviyesi | §1: tür dalı = tür seçimi; Proje Dalları = proje içi operasyonel dal |
| Dal modeli | Metin anahtarı (büyük harf sabit liste) ile iki pilot; yetmezse Dal Tanımları tablosu (DEC-SYS-013) |
| Kalıp sürümü | Yayın Sürümü + manifest (kaynak UUID + sürüm + içerik kopyası) |
| Incoterm kaynağı | Asıl kayıt Sözleşme seviyesi; proje seviyesi varsayılan/özet; gerekirse sevkiyat bacağı override. (Sözleşmeler.Incoterm alanı boştu ve silindi; yeniden açmak yeni alan, onay ister) |
| Uygulanmaz formülü | §3 formülü, etki analizi + regresyon testi sonrası |
| Oturum kilidi | Taze Son Değişiklik + sahibi belli ise dur-sor; bayatsa bildir, onayla devral (SYS-009'a ekleme onay ister) |
| Git | Üç dal (c30eb53, dd872bd, 0121ab6, v4.1, v4.2) tek PR planıyla, main'e ayrı onayla |
| Taze yedek | Kademe C (alan silme/ikiz emeklilik) öncesi şart; son 02.12 |

## 9. Uygulama planı ve kabul testleri

| Faz | İçerik | Kabul testi |
|---|---|---|
| P0 (Baserow'a yazı yok) | Kararlar (§8.A onay/cevap), v4+v4.1+v4.2'nin tek ana belgede birleştirilmesi, taze tam yedek | Başka bir YZ yalnız SYS-009 + devir rehberi + bu belgelerle aynı bulgulara varıyor |
| P1 (masa başı) | İki pilot ucu uca tasarım; motor kuralları ve (A VE B) VE (C VEYA D) örneği; formül regresyon beklenen değerleri | Beklenen açık/kapalı satır sayıları (A: 19/21) ve ilerleme değerleri elle hesapla tutuyor |
| P2 (onaylı küçük yazı) | Süreç Modülü doldurma, Önceki Adım (pilot zinciri), Proje Dalları pilot kayıtları, K57 için kalıp bağı, Uygulanmaz formülü | İzolasyon T1-T7 PASS; Uygulanmaz payda testi PASS |
| P3 | Finans bağı alanı, sürüm manifest alanları, Git/KNW/Yedek.gs 55 tablo, bağımsız kabul | Finansal kayıt kaynağı izlenebilir; yedek/geri yükleme zinciri doğrulanmış |
Her fazda: etki analizi, geri alma adımı, SYS kaydı. P2'ye geçmeden Baserow süreç verisi değişmez.

## 10. Bu belgenin sınırları
Üretime hazır değil. Proje oluşturma ve süreç motoru yalnız tasarım; hiçbiri çalıştırılmadı. Finans eşlemesi aday listesidir. Eski adım ID 9-78 satır satır yeniden okunmadı (alt ajan okumasına dayanıyor). Dış rapor BEYAN'ları canlıda doğrulanmadıkça BEYAN kalır.
