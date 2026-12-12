# İ4: Buğday pilotu, kayıt bazında masa başı (Rusya → Kazakistan)

Tarih: 10.12.2026. Hazırlayan: Claude (CLAUDE-20261210-004, SYS-010 ID 63; SYS-008 TASK-PROC-002 ID 98).
Girdi: DEC-SYS-039, İ2 (commit 7e80d80), v4.2 §3–§6, canlı şema ve kayıtlar (salt okuma). İ3 dosyası Git dalında yok; yalnız ID 98'deki İ3 özeti kullanıldı.

**Bu bir masa başı çalışmadır. Operasyonel tablolara hiçbir kayıt yazılmadı, hiçbir şey TEST EDİLMEDİ. Öneriler karar değildir.**
**Tüm firma adları, miktarlar, fiyatlar ve ödemeler uydurma DEMO değerleridir.**

## 0. Sonuç

Zincir mevcut tablolara **tam olarak oturtulamıyor**. Fiziksel akış (alım, lot, sevkiyat, vergi) lot bölme geçici çözümüyle kurulabiliyor. Para akışının yarısı (tedarikçiye kısmi ödeme, müşteriden kısmi tahsilat), fatura kalemi, satış miktarı ve stok için yer yok.

İ4 kabul ölçütü ("her kaydın tablosu, bağı, miktar ve tutar mutabakatı") aşağıda gösterildi. Mutabakatın sistemde **yapılamadığı** yerler "YOK" diye işaretlendi.

## 1. Senaryoyu etkileyen dış koşullar (10.12.2026 web kontrolü; hukuk görüşü değildir)

1. **Rusya → Kazakistan olağan gümrük beyannamesi yok** (ikisi de AEB üyesi). Kazakistan ithalat KDV'si vergi dairesine form 328.00 ile, takip eden ayın 20'sine kadar aylık beyan edilir. 2026 genel KDV oranı %16. Buğdaya özgü indirim veya istisna doğrulanmadı.
2. **Kazakistan buğday ithalatı kısıtlı.** Tarım Bakanlığı'nın 11.07.2026 tarihli 273 sayılı emri 27.07.2026'dan itibaren 6 ay süreyle AEB dahil ithalatı yasaklıyor. İstisna: demiryoluyla kanatlı çiftlikleri, tahıl işleyiciler, lisanslı elevatörler ve Food Contract Corporation. En azından işleyici ve çiftliklere gelen buğday satılamaz.
3. Eylül 2026'da istisnayı yalnız Food Contract Corporation'a indiren bir taslak yayımlandı. **Kabul edilip edilmediği doğrulanamadı.**

Sonuç: "tüccar ithal eder, Kazakistan'da iç satış yapar" senaryosu bugün gerçek veriyle uygulanmamalı. Aşağıdaki iç satış adımı **yalnız veri modelini sınamak için**, kısıt kalkmış varsayımıyla yürütüldü.

Kaynaklar:
- https://qazinform.com/news/kazakhstan-introduces-six-month-ban-on-wheat-imports-160094
- https://agrosearch.kz/news/prodkorporaciya-mozet-stat-edinstvennym-importerom-psenicy-v-kazaxstan
- https://uppersetup.com/en/blog/vat-on-imports-from-the-eaeu-into-kazakhstan-in-2026-form
- https://finance.kz/articles/import-tovarov-eaes-v-kazakhstan

## 2. Senaryo (DEMO)

6.000 ton buğday: 3. sınıf 4.000 t × 205 USD, 4. sınıf 2.000 t × 190 USD = **1.200.000 USD**. Alım FCA yükleme istasyonu, demiryoluyla 3 sevkiyat. Ödeme: %30 peşin, %40 yüklemede, %30 teslim sonrası. Kazakistan'da elevatörde depolama, 2.500 t × 260 USD satış, kısmi tahsilat.

## 3. Kayıt zinciri

D- ile başlayan anahtarlar yalnız bu belgede kullanılır.

### 3.1 Proje ve taraflar
| Anahtar | Tablo | İçerik | Bağ | Durum |
|---|---|---|---|---|
| D-PRJ | Projeler | RU-KZ buğday DEMO | Proje Türleri → ID 1 (RU-KZ-TAHIL) | Var. Tek Incoterm alanı iki bacağı (alım, satış) taşıyamaz |
| D-F1…F6 | Firmalar | Tedarikçi, İthalatçı, Taşıyıcı, Sigortacı, Elevatör, Müşteri | | Var |
| D-T1…T6 | Proje Tarafları | Rol: Tedarikçi, İthalatçı, Nakliyeci, Sigortacı, Depo İşletmecisi, Alıcı | Proje, Firma | Var. Bacak bağı yok (İ2 §2 Öneri A) |

### 3.2 Alım, fatura, lot
| Anahtar | Tablo | Miktar / tutar | Bağ | Durum |
|---|---|---|---|---|
| D-S1 | Sözleşmeler, "Alım (Tedarik)" | 1.200.000 USD | Proje, Satıcı D-F1, Alıcı D-F2, Lotlar | Başlık var. Miktar ve birim fiyat alanı yok; Incoterm yok |
| D-B1 | Belgeler, "Ticari Fatura" | tutar **YOK** | Proje, Sözleşme | Belgeler'de tutar ve para birimi alanı yok |
| D-B1/1, /2 | fatura kalemleri | 4.000 t / 820.000; 2.000 t / 380.000 | | **YOK** (kayıt yeri yok) |
| D-İT1 | İmalat ve Tedarik, "Emtia Tedariği" | | Lot, İmalatçı = D-F1 | Gerekli: yoksa Lot Operasyon Kontrolü "ÜRETİM SİPARİŞİ EKSİK" der |
| D-L1A | Ekipman Lotları | 2.000 t × 205 = 410.000 | Proje, Tedarikçi, Sözleşme | Birim = ton |
| D-L1B | Ekipman Lotları | 2.000 t × 205 = 410.000 | aynı | 3. sınıf lotun ikinci parçası |
| D-L2 | Ekipman Lotları | 2.000 t × 190 = 380.000 | aynı | |

**Lot bölme.** `Sevkiyatlar.Mal Değeri USD = sum(Lotlar.Toplam USD)`. Lot-Sevkiyat bağında miktar yoktur. 4.000 tonluk tek lot iki sevkiyata bağlanırsa her sevkiyat 820.000 gösterir (toplam 1.640.000, gerçek 820.000). Geçici çözüm: **her lot satırı tek sevkiyata ait olacak şekilde bölmek**. Bedeli: ana lot satırı tutulamaz (tutulursa proje Lot Toplamı iki kez sayar) ve bölme geçmişi kaybolur (DEC-SYS-039 ilke 8 ile çelişir).

### 3.3 Sevkiyat, belgeler, sigorta
| Anahtar | Tablo | Lot | Yüklenen / teslim alınan | Mal değeri |
|---|---|---|---|---|
| D-SHP1 | Sevkiyatlar (Demiryolu, FCA) | D-L1A | 2.000 / 1.996 t | 410.000 |
| D-SHP2 | Sevkiyatlar | D-L1B | 2.000 / 2.000 t | 410.000 |
| D-SHP3 | Sevkiyatlar | D-L2 | 2.000 / 2.000 t | 380.000 |

Her sevkiyata Proje, Taşıyıcı, demiryolu konşimentosu (Belgeler) ve ortak Sigortalar kaydı bağlanır. **Teslim alınan miktar alanı yok**; 4 t fire yalnız notta tutulabilir. Lot adedi düşürülürse alım mutabakatı bozulur. `Otobüs Adedi` formülü tonu "otobüs adedi" diye gösterir.

### 3.4 İhracat ve ithalat
| Anahtar | Tablo | Matrah | KDV %16 (varsayım) | Bağ |
|---|---|---|---|---|
| D-V1 | Gümrük İşlemleri | 410.000 | 65.600 | D-SHP1 |
| D-V2 | Gümrük İşlemleri | 410.000 | 65.600 | D-SHP2 |
| D-V3 | Gümrük İşlemleri | 380.000 | 60.800 | D-SHP3 |

- Rusya ihracatı için gümrük kaydı açılmaz; yalnız belgeler (fatura, konşimento, bitki sağlığı vb.; gerekli belge listesi uzman doğrulaması ister).
- Gümrük İşlemleri'nde 328.00 için tür yok. "İthalat Beyannamesi (Genel)" kullanmak yanlış anlam taşır. Seçenek ekleme (Kademe A) onay ister.
- 328.00 aylıktır; tek kayıt üç sevkiyata bağlanırsa `Toplam Vergi USD` her sevkiyatta tüm tutarı toplar. Bu yüzden sevkiyat başına bir satır.
- Matrah USD ile örneklendi; gerçekte tenge ve kur kuralı gerekir (doğrulanmadı).

### 3.5 Giderler ve ödemeler
| Anahtar | Tablo | Tutar | Bağ | Durum |
|---|---|---|---|---|
| D-G1…G3 | Giderler, Navlun | 3 × 40.000 | Proje, Sevkiyat, Firma | Var |
| D-G4 | Giderler, Diğer (depo) | 12.000 | Proje, Firma | Var; depo kategorisi yok |
| D-O1 | tedarikçiye ödeme 1 | 360.000 | D-B1 | **YOK** |
| D-O2 | tedarikçiye ödeme 2 | 480.000 | D-B1 | **YOK** |
| kalan borç | | 360.000 | | **hesaplanamaz** |

TT dekontu Belgeler'e konabilir ama tutar taşımaz. Ödemeyi Giderler'e yazmak **yapılmamalı**: proje toplam maliyeti lot bedeline gideri eklediği için mal bedeli iki kez sayılır.

### 3.6 Depo, satış, tahsilat
| Anahtar | Tablo | Miktar / tutar | Durum |
|---|---|---|---|
| D-S2 | Sözleşmeler, "Elevatör / Depo Kira" | | Var |
| stok girişi | | 5.996 t | **YOK** (teslim miktarı ve stok kaydı yok) |
| D-S3 | Sözleşmeler, "Satış (Vadeli)" | 650.000 USD | Başlık var |
| satış dağılımı | D-L1A 1.996 t + D-L1B 504 t | 2.500 t | **YOK** (lot-satış bağında miktar yok) |
| D-B2 | Belgeler, satış faturası | 650.000 | Belge var, tutar alanı yok |
| D-C1 | müşteriden tahsilat | 400.000 | **YOK** |
| kalan alacak | | 250.000 | **hesaplanamaz** |

`Kira ve Tahsilat Planı` satış tahsilatı için kullanılmamalı: alanları kira içindir, değerleri projenin SPC kira toplamına, stopaj ve DSCR hesaplarına karışır.

## 4. Mutabakat (elle hesap)

| Kontrol | Hesap | Sistemde |
|---|---|---|
| Sözleşme = fatura = lotlar | 1.200.000 = 820.000 + 380.000 = 410.000 + 410.000 + 380.000 | Yalnız lot toplamı hesaplanır |
| Lot miktarı = yüklenen | 6.000 = 3 × 2.000 | Bölme çözümüyle dolaylı |
| Yüklenen = teslim + fire | 6.000 = 5.996 + 4 | YOK |
| Teslim = satış + stok | 5.996 = 2.500 + 3.496 (1.496 üçüncü sınıf + 2.000 dördüncü sınıf) | YOK |
| Alım bedeli = satılan + fire + stok | 1.200.000 = 512.500 + 820 + 686.680 | YOK |
| Sevkiyat mal değeri | 410.000 + 410.000 + 380.000 = 1.200.000 | Var (yalnız bölünmüş lotla) |
| İthalat KDV | 65.600 + 65.600 + 60.800 = 192.000 = %16 × 1.200.000 | Var |
| Tedarikçi: fatura = ödenen + kalan | 1.200.000 = 840.000 + 360.000 | YOK |
| Müşteri: fatura = tahsil + kalan | 650.000 = 400.000 + 250.000 | YOK |
| Satılan malda brüt fark (navlun ve depo hariç) | 650.000 − 512.500 = 137.500 | YOK (navlun/depo dağıtım kuralı da yok) |

### Proje formüllerinin üreteceği değer

`Toplam Maliyet = Lot Toplamı + Toplam Gider + Toplam Vergi + Bakım`

- Formül sonucu: 1.200.000 + 132.000 + 192.000 = **1.524.000**.
- KDV tamamen indirilebiliyorsa (varsayım) ekonomik maliyet **1.332.000**. `KDV Maliyeti USD` alanı 0 hesaplar ama proje toplamı onu değil `Net Vergi USD`'yi kullanır: fazla gösterim 192.000.
- Ödemeler Giderler'e de yazılırsa: **2.364.000** (840.000 mükerrer).
- Sigorta primi `Sigortalar` içinde kalırsa maliyete girmez; Giderler'e de yazılırsa iki yerde tutulur.

## 5. Kalıp (TAHIL-01..12) ile karşılaştırma

| Konu | Bulgu | Öneri (onay ister) |
|---|---|---|
| TAHIL-07 Gümrük, Zorunlu = true | AEB içi harekette beyanname yok | Koşullu dal: "gümrük birliği dışı". AEB içi için "ithalat dolaylı vergi beyanı" adımı |
| İthalat izni / kısıt kontrolü | Kalıpta yok | Sözleşmeden önce zorunlu kontrol adımı (ülke, ürün, tarih, ithalatçı türü, kaynak) |
| Kalite ve miktar kabulü, depo girişi | Kalıpta yok | Teslimattan sonra adım |
| Satış, tahsilat, tedarikçi ödemesi | Kalıpta ayrı adım yok | Alım ve satış bacaklarını ayır |
| Koşul türü | Adım geçerliliği yalnız Incoterm, ödeme, çıkış modeline bakar | Ülke çifti ve mevzuat koşulu bugün yazılamaz |
| Uygulanmaz | 12 adımda 1 Uygulanmaz + 11 Tamam: bugünkü formül %92, olması gereken %100 | İ3'teki Uygulanmaz kuralı |

## 6. Canlıdaki demo buğday projesi (ID 8, Samsun → Mısır): aynı boşluklar

Bu RU-KZ pilotu değildir; salt okuma kontrolüdür.
- Kredi kaydı yokken `Kredi Tutarı USD` = 9.000.000 (formül: toplam − peşinat).
- `Kira Toplamı − Varlık Bedeli USD` = −9.000.000 (kiralama formülü ticaret projesinde anlamsız).
- Lot birim fiyatı 300 USD ve proje toplamı 9.000.000: tek fiyat alanı alım ve satış fiyatını ayıramıyor.
- Üç lotun `Birim` alanı boş.
- SHP-FAS-001 "Yolda", ama Gümrük İşlemleri bağı yok (FAS'ta ihracat beyanı beklenir).
- Proje Türü, Sözleşme ve Proje Tarafı bağı yok.

## 7. İ2'ye düzeltme

İ2 §3, kalem kaydı açılmazsa "mutabakat fatura başlığı düzeyinde yapılır" diyor. Bu bugün de mümkün değil: **Belgeler tablosunda tutar alanı yok.** Başlık mutabakatı için de en az tutar ve para birimi alanı (ya da dağılım kayıtları) gerekir.

Ek bulgu: Sözleşmeler ve Giderler para birimi seçeneklerinde **RUB yok** (USD, EUR, CNY, KZT, TRY).

## 8. İ6'ya girdi (karar İ5'ten sonra)

| Aday | Buğday pilotundan kanıt |
|---|---|
| Ticari Dağılımlar | Güçlü: kalem-lot, lot-sevkiyat, lot-satış miktarları tutulamıyor. İ2'deki dört türe **Lot → Satış** eklenmeli; böylece stok = teslim − satış olur, ayrı stok tablosu gerekmeyebilir |
| Finansal Hareketler | Güçlü: iki yönde kısmi ödeme/tahsilat için yer yok |
| Ticaret Bacakları | Orta-güçlü: alım ve satışın şartı, karşı tarafı, fiyatı ayrı. Sözleşme + Dağılım yetiyor mu, İ5'te sınanmalı |
| Proje Olay Günlüğü, Varlıklar, Mevzuat Oranları | Bu pilot kanıt üretmedi; mevzuat kısıtı için kaynaklı bir kontrol adımı gerekli |

Tablo açmadan değerlendirilebilecek küçük alanlar (hepsi onay ister): Belgeler tutar ve para birimi, Sevkiyatlar teslim alınan miktar, Gümrük İşlemleri türüne "AEB dolaylı vergi beyanı", RUB seçeneği.

## 9. Kullanıcıya sorulacaklar (İ8'deki tek listeye; şimdi cevap gerekmez)

- **S5.** Gerçek buğday işinde Kazakistan'daki ithalatçı kim olacak (tüccar, işleyici, elevatör, başka) ve mal iç piyasada mı satılacak, transit mi geçecek? Kısıt nedeniyle senaryonun yapılabilirliği buna bağlı.
- **S6.** Alım ve satış para birimi nedir (RUB, KZT, USD)?
- **S2 ve S4 (İ2) bu pilotla önem kazandı:** fatura kalemi takibi ve tek transferle çok fatura ödemesi.

