# Süreç Mimarisi V1.1 — Ana belge (İ8)

Hazırlayan: Claude (CLAUDE-20261212-001, SYS-010 ID 75), 12.12.2026. Görev: SYS-008 TASK-PROC-002 (ID 98).
**Durum: ÖNERİ. Uygulama izni değildir.** Baserow'da tablo, alan, ilişki, formül, operasyonel kayıt ve Git main için ayrı açık kullanıcı onayı gerekir. Etiketler ve kanıt seviyeleri için `PROCESS_REVIZYON_KURALLARI.md` (MR-2, MR-3).

Bu belge yeni bir mimari icat etmez. Mevcut belgeleri tek yerde toplar, çelişkileri ve boşlukları gösterir, kullanıcıya tek karar listesi verir. Ayrıntı için kaynak belgeye gidilir (yollar §7).

## 1. Bugünkü durum (K1, canlı okuma 12.12.2026)
| Konu | Değer |
|---|---|
| Canlı tablo sayısı | 55 (list_tables; 56 yazan kayıtlar yanlış, SYS-010 ID 72'ye düzeltme eklendi) |
| Git main şema envanteri | 50 tablo / 1018 alan (03.12.2026), canlının gerisinde |
| Projeler | 11; `Proje Türleri` bağı hiçbirinde dolu değil |
| Proje Türleri | 2 (RU-KZ-TAHIL, CN-MAK-KIRA), ikisi Taslak; Projeler bağı 0/2 |
| Süreç Düğümleri | 46, Süreç Modülü boş (örnek satır) |
| Süreç Kalıpları (kalıp satırı) | 52, sürüm "0.1-taslak", Durum Taslak (örnek satır); Önceki Adım boş (örnek satır) |
| Proje Dalları / Proje Tarafları | 0 / 0 |
| Süreç Adımları | 78; Kalıp Satırı, Proje Dalı, Sorumlu Taraf boş (örnek satır) |
| Senaryo tabloları | 6 tablo, Senaryolar boş |
Not: 46/52/78 sayıları `count` alanından; "boş" ibareleri satır örneğinden ya da ChatGPT'nin 11.12 sayımından (K0, aynı yönde). Tam doldurma oranı bu oturumda satır satır sayılmadı.

**Sonuç:** Yeni süreç yapısı kütüphane (düğüm + kalıp) olarak kurulmuş ama hiçbir gerçek projeye bağlı değildir; eski 78 adım yeni yapıdan ayrı durur. Proje oluşturma, dal önizleme, kalıptan adım üretimi, kanıt kapısı, senaryo hesabı ve Dashbot akışı hiçbiri çalışır olarak kanıtlanmadı (TEST EDİLMEDİ).

## 2. Hedef mimari (özet, kaynaklara işaretli)
- İlkeler: DEC-SYS-039 (10 ilke, onaylı). Hedef yapı: v4.2 (ÖNERİ). Pilot bulguları: İ4, İ5 (masa başı, TEST EDİLMEDİ).
- Üç katman ayrı: **düğüm** (kütüphane) → **kalıp satırı** (türe özel kullanım) → **adım** (projedeki gerçek iş) (SM-01).
- Proje türü ticari modeli kilitlemez; şirket ≠ proje tarafı rolü; adım tamamlanması finansal hareket üretmez; geçmiş silinmez; kanıt zorunlu adım kanıtsız tamamlanamaz; sistem YZ olmadan çalışmalı.

## 3. Çözülmesi istenen konular ve önerim
Her madde ÖNERİ'dir; kararlar §4'te.

### 3.1 Ticaret bacağının yeri (süreç dalından ayrı)
- Kural (DEC-SYS-039 ilke 4): ticaret bacağı süreç dalı değildir; proje tarafı şirket değildir.
- Seçenekler: (A) yeni `Ticaret Bacakları` tablosu; (B) İ2 Seçenek A: `Proje Tarafları` satırına isteğe bağlı bacak bağı; (C) bacak bilgisini Sözleşmeler + dağılım kayıtlarında taşımak.
- Kanıt: İ6 `Ticaret Bacakları = ERTELE` (Sözleşmeler/Proje Tarafları önce sınansın; Incoterm kararı çözülsün). İ5 pilotunda tek zincir (1 lot = 1 sevkiyat), İ4'te alım+satış bacağı ayrımı kalıpta yok.
- Önerim: tablo açma; önce S1 (aynı sözleşmede farklı Incoterm var mı) cevaplansın. Cevap "hayır" ise Sözleşmeler + Proje Tarafları yeter. Cevap "evet" ise bacak kavramı gerekir.

### 3.2 Senaryo katmanı ve Dashbot
- MEVCUT (K1, bu oturumda şema okundu): 6 tablo (Senaryolar, Finansman Dilimleri, Ödeme Planı, Varsayımlar, Değerlendirme, Gelir Gider Akışı); hepsi boş. Formüller var: Toplam Borç Servisi, Toplam Gelir/Gider, Net Nakit Akışı, Borç Servisi, DSCR. NPV/IRR için formül yok (Değerlendirme tablosunda "NPV", "IRR" yalnız metrik seçeneği ve elle girilen sayı).
- **Bulgu (test gerekli):** DSCR formülü `if(Borç Servisi = 0, 0, Net Nakit Akışı / Borç Servisi)`. Borç servisi 0 olduğunda DSCR **0** döner; 0 "çok kötü" okunur, oysa "borç yok / hesaplanamaz" demektir. Düzeltme önerisi karar bekler; formül değişikliği Kademe B.
- Kural (v4.2 §5): senaryo verisi gerçek projeden ayrı; sonuç Senaryo Değerlendirme'ye kaydolur; seçme/reddetme kullanıcı kararı; Dashbot doğrulanmış sonucu **gösterir**, hesap motoru değildir.
- Eksik (ÖNERİ): hangi proje verisinin senaryoya kopyalandığı (kaynak proje + tarih + "gerçek/demo" bayrağı) ve hesabın kim tarafından çalıştırıldığı (çalıştırıcı kararı, K7) tanımsız. Bu iki nokta cevaplanmadan Dashbot'a bağlama tasarlanmaz.

### 3.3 Uygulanmaz ve kanıt formülleri + test
- MEVCUT (K1, İ3'te canlı doğrulandı): `Uygulanmaz` hâlâ ilerleme paydasında; `Adım Kontrolü` `Not` alanına bakıyor, `Kanıt Belgesi`'ne bakmıyor.
- ÖNERİ (SM-11, SM-16): `Geçerli Sayı = Geçerli mi ∧ Durum ∉ {Uygulanmaz[, İptal]}`; kanıt gerekli adımda `Kanıt Belgesi` boşsa Tamam geçersiz.
- Test (beklenen değerler BT-M14 ve İ4 örneği): İ4 pilotunda 12 adımda 1 Uygulanmaz ile bugünkü formül %92, doğrusu %100 (BT-M14 regresyon). Bugün FAIL beklenenler: BT-M12 (genel kanıt denetimi yok), BT-M16 (T3), BT-M22 (çalıştırıcı yok), BT-F2 (kısmi tahsilat).
- Uygulama: Kademe B (onay + eski formül metni SYS-004'e tam yazılır + regresyon).

### 3.4 Kalıp sürümü
- MEVCUT: kalıp satırlarında `Sürüm` var ("0.1-taslak"); `Projeler` ve `Süreç Adımları`'nda kalıp sürümü alanı yok (K1, İ3).
- ÖNERİ (SM-02, SM-04, v4.2 §8.B): Taslak sürüm gerçek projede kullanılmaz; proje kalıp sürümünü ve üretilen adım kaynak kalıp UUID + sürüm + koşul + kanıt kuralını **kopyalar**; yayındaki satır değişmez, değişiklik yeni sürümdür.
- Bugün yayınlanmış (Aktif/Yayında) kalıp yok → gerçek projeye bağlanamaz.

### 3.5 Aynı adımın mükerrer üretilmemesi (idempotency) — YENİ, v4.2 ve İ3 kapsamamıştı
Önerilen kural (SM-23, TEST EDİLMEDİ): adım üretimi anahtarı `proje + kalıp sürümü + kalıp satırı UUID + dal`. Aynı anahtarla ikinci üretme **yeni satır açmaz**; var olanı döndürür. Üretim "önizle → onayla → yaz" sırasıyla yürür (SM-03). Test (BT-M23, yazılacak): aynı projede üretimi iki kez çalıştır → adım sayısı değişmez. Bugün bu anahtarı tutacak alan yok (adımda kalıp satırı bağı 0/78); alan eklemek yapısal değişikliktir ve onay ister.

### 3.6 Hatadan sonra devam — YENİ
Önerilen kural (SM-24, TEST EDİLMEDİ): üretim işlemi yarıda kalırsa (kısmi adım seti) tekrar çalıştırma §3.5 sayesinde yalnız eksikleri üretir; ayrı bir "yarım kaldı" durumu tutulur (proje düzeyinde `Üretim Durumu`: Başlamadı / Önizleme / Yazılıyor / Tamam / Hatalı). Hata, kim/ne zaman/hangi satırda biriyle kayda geçer; sessiz yeniden yazma yok. Çalıştırıcı kararı (K7) olmadan bu kural yalnız elle sınanabilir.

### 3.7 Finans ve dağılım (yeni tablo adayları)
İ6 (ÖNERİ): **Finansal Hareketler = GEREKLİ**, **Ticari Dağılımlar = GEREKLİ** (sıra: önce Finansal Hareketler); Ticaret Bacakları, Proje Olay Günlüğü, Varlıklar, Mevzuat Oranları = ERTELE; GEREKSİZ yok. **Hiçbiri açılmadı ve açılış onayı yoktur.** Finansal Hareketler açılırsa, bugün plan tablolarında duran gerçekleşen ödeme alanları (Geri Ödeme Planı, Kira ve Tahsilat Planı) için geçiş kuralı olmadan aynı ödeme iki yere yazılır (İ1 bulgu 1) — tek kaynak kuralı şarttır.

## 4. Tek karar listesi (kullanıcıya)
Kaynak belgelerde toplam 37 satır var (S1–S11 = 11, İ3-K1–K8 = 8, v4.2 §8.A1–A10 = 10, §8.B = 8); İ3-K4 ile v4.2 §8.A8 aynı soru olduğu için **36 benzersiz karar**. S1, İ3-K8 ve §8.B Incoterm kaynağı birbirine bağlıdır ama ayrı satır sayıldı. Grup 2'deki "Yeni" satırı bu sayıya dahil değil (bu belgenin önerisi, §3.5–3.6). Sıralama: önce diğerlerini tıkayanlar. Cevap gelmeden hiçbiri varsayılanla uygulanmaz (MR-5). "Önerim" sütunu yalnız kaynakta yazılı varsayılan varsa dolu; yoksa boş (uydurmadım).

### Grup 1 — Yapıyı tıkayanlar (önce bunlar)
| No | Soru | Önerim / varsayılan (kaynak) |
|---|---|---|
| S1 (+İ3-K8, v4.2 §8.B Incoterm kaynağı) | Aynı sözleşmede farklı sevkiyatlara farklı teslim şartı (Incoterm) uygulanabiliyor mu? Cevap Incoterm'in asıl kaynağını (proje / sözleşme / sevkiyat / bacak) ve çok değerli Incoterm'de adım geçerliliğini belirler | Geçici: proje varsayılan + sözleşme kanıt + sevkiyat anlık görüntü (İ2); çok değerlide "herhangi biri" (İ3-K8). Tek soru olarak bağlı |
| S2 | Faturadaki her kalemi ayrı ayrı (miktar, tutar) takip etmek istiyor musunuz? | — (pilot: gerekli çıktı, İ4) |
| S4 | Tek banka transferiyle birden çok faturanın ödenmesi sık oluyor mu? | — |
| S10 | MUH-001'in (SYS-008 ID 40) ödeme/banka hareketi kısmı Finansal Hareketler tasarımına bırakılsın mı? | — |
| S3 | Yakında makine dışında varlık (arazi, depo, gemi, vagon) takip edilecek mi? | Varlıklar ERTELE (İ6) |

### Grup 2 — Süreç motoru kuralları
| No | Soru | Önerim / varsayılan |
|---|---|---|
| İ3-K1 | Durum kümesine Başarısız, İptal (Onay Bekliyor) eklensin mi, ne zaman? | Başarısız ve İptal pilot ihtiyaç gösterirse; Onay Bekliyor eklenmez |
| İ3-K2 | Onaylı İptal ilerleme paydasından çıksın mı? | Evet |
| İ3-K3 | VEYA: yeterlilik mi dışlayıcı seçim mi; hepsi Uygulanmaz ise? | Yeterlilik; boş grup = hazır değil + uyarı |
| İ3-K4 = v4.2 §8.A8 | Hangi adımlarda kanıt zorunlu ("Tamam" için)? | Kullanıcı belirler |
| İ3-K5 | Açık dal kapanınca Tamam olmayan adımlar Uygulanmaz olsun mu? | Evet, gerekçeyle |
| İ3-K6 | Yeniden açma ve kanıt istisnasının kayıt yeri | Olay Günlüğü kararına bağlı (İ2 §7; İ6'da ERTELE) |
| İ3-K7 | Çalıştırıcı: Baserow otomasyonu mu Apps Script mi? (TASK-APPS-001 ile ilişkili) | Pilotta kurallar masa başında doğru çıkınca |
| Yeni (§3.5–3.6) | Mükerrer adım önleme anahtarı ve hata sonrası devam durumu (SM-23, SM-24) onaylansın mı? | Evet (önerim; kaynakta karşılığı yok) |

### Grup 3 — Çin kalıbı iş kararları (v4.2 §8.A)
| No | Soru |
|---|---|
| A1 | CN-13: A, B, C, D çıkış modellerinde tahsilat ve bakım adımı nasıl işlesin, satır bölünsün mü? |
| A2 | CN-08/CN-15: EXW'de ihracat beyanı tek iş mi, iki iş mi? |
| A3 | CN-19: alıcı sigortası koşulunda DAP kalsın mı? |
| A4 | Teslim kanıtı: DAP/DPU/DDP ve yerel "sınır teslimi" için ayrı kanıt gerekir mi; "Sınır Teslimi" hangi iş terimi? |
| A5 | CPT/DPU/FAS/CFR dalları ve sorumluları |
| A6 | SINOMACH/SPC: firma mı, proje tarafı rolü mü, fonksiyon mu (11 satır) |
| A7 | K57 özel adları genelleştirilsin mi? |
| A9 | Proje Tarafları.Pay Oranı (%): rol oranı mı, ortaklık payı mı? (ID 98 madde 8 ile aynı) |
| A10 | Önceki Adım / Süreç Modülü doldurma, 78 adım eşleme, Proje Dalları pilot kayıtları başlasın mı (kararlardan sonra, ayrı onay) |

### Grup 4 — Pilot verisi (İ4, İ5, İ7)
| No | Soru |
|---|---|
| S5 | Gerçek buğday işinde Kazakistan'daki ithalatçı kim olacak, mal iç piyasada mı satılacak, transit mi geçecek? (Kazakistan ithalat kısıtı nedeniyle yapılabilirlik buna bağlı; resmî/uzman teyidi yoksa süreç kuralı yapılmaz, MR-15) |
| S6 | Alım ve satış para birimi nedir (RUB, KZT, USD)? |
| S7 | Kira geliri Bridge kredisini de ödeyecek mi, yoksa Bridge başka kaynaktan mı kapanacak? |
| S8 | ÖMG hizmet bedeli 1.140.000 yıllık mı, toplam mı? |

### Grup 5 — Görev düzeni (İ7)
| No | Soru |
|---|---|
| S9 | SYS-008 ID 31, 32, 33 ve 87 İ8 sonrasında ID 98 altında birleştirilsin mi? |
| S11 | Yan mükerrer adayları (43/49, 34/52, 29/36) birleştirilsin, ID 30 doğrulanıp kapatılsın mı? |

### Grup 6 — Teknik varsayılanlar (v4.2 §8.B; kullanıcı yalnız "onay" veya "değiştir" der)
Dal seviyesi (tür dalı = tür seçimi, Proje Dalları = proje içi operasyonel dal); dal modeli (metin anahtarı, yetmezse Dal Tanımları tablosu, DEC-SYS-013); kalıp sürümü (Yayın Sürümü + manifest); Incoterm kaynağı (Sözleşme seviyesi asıl, S1'e bağlı); Uygulanmaz formülü (§3 formülü, etki analizi + regresyon sonrası); oturum kilidi (taze Son Değişiklik + sahip belli → dur-sor; SYS-009'a ekleme onay ister); Git (dalları tek PR planıyla main'e, ayrı onayla); taze yedek (Kademe C öncesi şart; son 02.12).

## 5. İ1–İ8 kanıt matrisi
| İş | Dosya (Git, ai/claude/TASK-PROC-002-v1-1-plan, 01_SYSTEM_TREE/) | Commit | Test durumu | Not |
|---|---|---|---|---|
| İ1 | …_v1_1_I1_ALAN_ESLEME.md | a6c4403 | Test yok (eşleme) | Dosya sonu 12.12'de okundu: Tahsisler tablosuyla bitiyor, kesik değil |
| İ2 | …_v1_1_I2_TASARIM_DUZELTMELERI.md | 7e80d80 | Test yok (öneri) | S1–S4 açık |
| İ3 | …_v1_1_I3_MOTOR_KURAL_TEST.md | 2dce00a | TEST EDİLMEDİ (22 kural, 49 test yazıldı) | Dökümden aynen ayıklandı |
| İ4 | …_v1_1_I4_BUGDAY_PILOT.md | 2dce00a | Masa başı, TEST EDİLMEDİ | KZ kısıt iddiası doğrulanmadı |
| İ5 | …_v1_1_I5_CIN_PILOT.md | 2dce00a | Masa başı, TEST EDİLMEDİ | İ3 kodlarıyla eşleme yok |
| İ6 | …_v1_1_I6_ALTI_ADAY_TABLO.md | 2dce00a | Öneri | Hiç tablo açılmadı |
| İ7 | …_v1_1_I7_GOREV_ESLEME.md | 2dce00a | Öneri | SYS-010 ID 69 hâlâ "Devam ediyor" |
| İ8 | …_v1_1_ANA_BELGE.md (bu dosya) + PROCESS_REVIZYON_KURALLARI.md | bu belgeyi içeren commit (dal ucu) | Öneri; bağımsız kabul (MR-12) YAPILMADI | Karar listesi kullanıcıya sunulacak |
**Tarihsel ifadeler (önemli):** İ3, İ5, İ6 ve İ7 dosyalarının sonunda "KALAN İŞ [Git yazma]" ve "Git'e yazılmadı" cümleleri var. Bunlar dosyaların sohbetteki özgün metnidir ve **tarihseldir**: o iş (dosyaların Git dalına konması) 12.12.2026'da commit 2dce00a ile yapıldı; bu cümleler artık yapılacak iş değildir. Dosyalara dokunulmadı (MR-6).

**Birebir aktarım kanıtı (K1, 12.12.2026):** İ3–İ7 dosyaları, kullanıcının yüklediği döküm dosyalarındaki ilgili satır aralığıyla `diff` ile karşılaştırıldı; beşi de fark çıkmadan birebir aynıdır (İ3: kaynak satır 1520–son, İ4: 1434–son, İ5: 2309–son, İ6: 62–son, İ7: tüm dosya).

Ek (ChatGPT, 11.12): `TASK-PROC-002_CHATGPT_BAGIMSIZ_DENETIM_20261211.md` (dca3939, 749a796), `PROCESS_ARCHITECTURE_V1_1_UCTAN_UCA_SIMULASYON_20261211.md` (48eb28c). Sayıları canlıyla uyuşuyor (§1); iki yanlış beyanı düzeltildi (SYS-010 ID 72).

## 6. Açık riskler ve tutarsızlıklar
1. Git şema envanteri 50 tablo, canlı 55: fark açıklanmalı, `cin-exim-schema-refresh` ile yenilenmeli (main için onay).
2. SYS-010 ID 56, 58, 59 ve 69 hâlâ "Devam ediyor". ID 69'un işi (İ7) bitti. ID 71 12.12.2026'da "Kesildi – devralındı" yapıldı (CLAUDE-20261212-001, dayanak: kullanıcının "kaldığın yerden devam et" talebi); SYS-009 R5 kullanıcı onayı istediği için bu işlem kullanıcı teyidi bekler, kabul edilmezse eski haline döndürülür. Diğer dördünün kapatılması kullanıcı onayı ister (R5).
3. DSCR formülü borç yokken 0 döner (§3.2).
4. Pilotlar masa başı; gerçek çalışma testi yoktur. Kabul sayılmaz.
5. Kazakistan buğday ithalat kısıtı: web'den bulunan, doğrulanmamış dış koşul (İ4). Gerçek veriyle uygulama yok.
6. TASK-PROC-002 `Test Sonucu` metni çok uzadı; her oturum eski metni okumak zorunda kalıyor. Sadeleştirme (yeni alan/tablo değil, kısa özet bloğu) kullanıcı kararı ister.

## 7. Okuma ve devir sırası
SYS-009 → DEC-SYS-039 → bu belge → `PROCESS_REVIZYON_KURALLARI.md` → SYS-010 son oturumlar (ID 69–75) → SYS-008 ID 98. Kaynaklar: `PROCESS_ARCHITECTURE_v4_2_HEDEF_MIMARI.md`, İ1–İ7 dosyaları (§5). Git'e erişemeyen YZ için aynı özet SYS-010 ID 75'te.

## 8. Sonraki adım
Kullanıcı §4'teki listeyi önem sırasıyla cevaplar (Grup 1 önce). Sonra: (a) onaylanan yapısal değişiklikler için ayrı analiz + Kademe + yedek; (b) bağımsız kabul testi (MR-12; hazır test dosyası: `PROCESS_SOGUK_BASLANGIC_TESTI.md`); (c) TASK-PROC-002'nin MR-16'ya göre kapanması. Bu belge ve kurallar kullanıcı tarafından onaylanana kadar ÖNERİ'dir.
