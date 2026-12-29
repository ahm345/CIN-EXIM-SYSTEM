# İ1: V1.0 önerilerinin canlı şemayla eşlemesi

Tarih: 10.12.2026. Hazırlayan: Claude (CLAUDE-20261210-001, SYS-010 ID 60; SYS-008 TASK-PROC-002). Salt okuma: 28 operasyonel tablonun canlı şeması. Baserow yapısı ve operasyonel veri değiştirilmedi.

**Toplam 217 öneri:** yeni tablo 129, yeni alan 48, test gerekli 27, kısmen mevcut 13

Sınıflar: **mevcut** = aynısı var; **kısmen mevcut** = yakın alan var, önce o değerlendirilmeli; **yeni alan** = mevcut tabloda yok; **yeni tablo** = önerilen altı tablodan birine ait (tablo açılmadı); **test gerekli** = ikiz, anlam veya tasarım riski, pilot/karar ister. Sınıflandırma Claude yargısıdır; adlar ve ID'ler şemadan betikle alındı.

## Öne çıkan bulgular

1. Gerçekleşen ödeme bilgisi bugün plan tablolarında duruyor (Geri Ödeme Planı: fiili ödeme tarihi, dekont no; Kira ve Tahsilat Planı: tahsil edilen). `Finansal Hareketler` açılırsa geçiş kuralı olmadan aynı ödeme iki yere yazılır.
2. `Varlıklar` önerisinin birçok alanı Makineler'de zaten var.
3. `Sevkiyatlar.Bacak Sırası` mevcut; V1.0 bundan söz etmiyor. 'Ticaret bacağı' ile karışabilir.
4. Süreç süresi, sorumlu ve kanıt bilgisi için mevcut alanlar var; yenisi eklenmeden önce görev paylaşımı belirlenmeli.
5. Süreç Adımları.Durum seçenekleri bugün: Bekliyor, Devam Ediyor, Tamam, Engelli, Uygulanmaz. V1.0 §7.6'daki Onay Bekliyor, İptal, Başarısız yok.
6. Kur Takibi'nde Kaynak, Kur Çifti, Kur Türü, Geçerlilik Tarihi, Alınma Tarihi zaten var.

## Eksik kalan
V1.0 alanların çoğu için zorunluluk, tekillik ve geçiş yöntemi vermiyor; bu belge de uydurmuyor. Bunlar İ2'de karara bağlanır. Bağlantı kardinaliteleri için V1.0 §11 esas alınmalı, ters yazılan Proje-Proje Türü yönü düzeltilerek.


## Projeler (tablo 1299126)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| İş Modeli | Multiple select | yeni alan | yok |  |
| Etkin Süreç Modülleri | Multiple select | test gerekli | Proje Türleri.Etkin Süreç Modülleri (1368909/12921531, multiple_select) | Tür düzeyinde var; proje düzeyi yeni. Aynı seçenek listesi kullanılmalı |
| Kullanılan Kalıp Sürümü | Text | yeni alan | yok |  |
| Yapılandırma Sürümü | Number veya text | yeni alan | yok |  |
| Raporlama Para Birimi | Text | yeni alan | yok |  |
| Proje Durumu | Single select | test gerekli | Projeler.Aktif (1299126/12344478, boolean); Projeler.Aşama (1299126/12039821, single_select) | Aktif/Arşiv bilgisi iki yerde olmamalı; anlam kararı gerekir |
| Arşiv Tarihi | Date | yeni alan | yok |  |

## Proje Türleri (tablo 1368909)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| İş Modeli | Single select | yeni alan | yok |  |
| Yayın Sürümü | Text | yeni alan | yok |  |

## Süreç Düğümleri (tablo 1368934)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Tamamlanma Kriteri | Long text | yeni alan | yok |  |
| Kanıt Politikası JSON | Long text | kısmen mevcut | Süreç Düğümleri.Beklenen Belge (1368934/12914135, text) | Serbest metin var; yapılı kural yok |
| Varsayılan Sorumlu Türü | Single select | kısmen mevcut | Süreç Düğümleri.Varsayılan Sorumlu Rol (1368934/12914134, text); Süreç Kalıpları.Sorumlu Türü (1368910/12921532, single_select) | Üç yerde sorumlu bilgisi oluşur |
| Varsayılan Süre (gün) | Number | kısmen mevcut | Süreç Kalıpları.Tahmini Süre (gün) (1368910/12913894, number) | Kalıp satırında süre var; öncelik kuralı gerekir |
| Onay Gerektirir | Boolean | test gerekli | Süreç Düğümleri.Düğüm Türü (1368934/12914132, single_select) | Düğüm Türü'nde 'Onay' seçeneği var |

## Süreç Kalıpları (tablo 1368910)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Dal Türü | Single select | test gerekli | Süreç Kalıpları.Dal Varsayılan Durumu (1368910/12914149, single_select); Süreç Kalıpları.Zorunlu (1368910/12914150, boolean) | Koşullu/isteğe bağlı anlamı kısmen taşınıyor |
| Dal Grubu | Text | yeni alan | yok |  |
| Dal Koşulu JSON | Long text | test gerekli | Süreç Kalıpları.Dal Koşulu (1368910/12913892, long_text) | Metin ve JSON ikisi birden kalırsa ikiz olur |
| Bağımlılık Mantığı | Single select | yeni alan | yok |  |
| Bağımlılık JSON | Long text | yeni alan | yok |  |
| Sorumlu Fonksiyonu | Text veya select | kısmen mevcut | Süreç Kalıpları.Sorumlu Rol (bu kalıpta) (1368910/12914264, text); Süreç Kalıpları.Sorumlu Türü (1368910/12921532, single_select) | Firma adı ve fonksiyon aynı metin alanında |
| Gerekli Proje Tarafı Rolü | Single select | kısmen mevcut | Proje Tarafları.Rol (1368911/12913902, single_select) | Seçenek listesi Proje Tarafları.Rol ile aynı olmalı |
| Kanıt Kuralı JSON | Long text | yeni alan | yok |  |
| Onay Kapısı | Boolean | yeni alan | yok |  |

## Proje Dalları (tablo 1368935)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Üst Dal | Link to Proje Dalları | yeni alan | yok |  |
| Kalıp Satırları | Link to Süreç Kalıpları | test gerekli | Süreç Adımları.Kalıp Satırı (1299137/12914153, link_row); Süreç Adımları.Proje Dalı (1299137/12914155, link_row) | Adımlar üzerinden dolaylı bağ var |
| Dal Türü | Single select | yeni alan | yok |  |
| Koşul Sonucu | Single select | yeni alan | yok |  |
| Koşul Snapshot JSON | Long text | yeni alan | yok |  |
| Kaynak Kalıp Sürümü | Text | yeni alan | yok |  |
| Açan Kullanıcı | Text | yeni alan | yok |  |
| Kapatan Kullanıcı | Text | yeni alan | yok |  |
| Kapanış Nedeni | Long text | kısmen mevcut | Proje Dalları.Gerekçe (1368935/12914144, long_text) | Mevcut gerekçe alanı yetebilir |

## Süreç Adımları (tablo 1299137)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Düğüm | Link to Süreç Düğümleri | yeni alan | yok |  |
| Ticaret Bacağı | Link to Ticaret Bacakları | yeni tablo | yok | Önce hedef tablo gerekir (pilot kanıtı) |
| Sorumlu Fonksiyonu | Text veya select | kısmen mevcut | Süreç Adımları.Sorumlu (1299137/12040094, text); Süreç Adımları.Sorumlu Firma (1299137/12094145, link_row); Süreç Adımları.Sorumlu Taraf (1299137/12921533, link_row) | Mevcut üç sorumlu alanı var |
| Başlangıç Tarihi | Date | yeni alan | yok |  |
| Tamamlanma Tarihi | Date | test gerekli | Süreç Adımları.Olay Tarihi (1299137/12094136, date); Süreç Adımları.Vade (1299137/12040097, date) | Olay Tarihi varlık olayı için; anlamı karıştırılmamalı |
| Engel Nedeni | Long text | yeni alan | yok |  |
| İptal Nedeni | Long text | yeni alan | yok |  |
| Başarısızlık Nedeni | Long text | yeni alan | yok |  |
| Tekrar No | Number | yeni alan | yok |  |
| Kanıt Gerekli | Boolean | test gerekli | Süreç Adımları.Kanıt Belgesi (1299137/12094143, link_row); Süreç Adımları.Adım Kontrolü (1299137/12088706, formula) | Formül kanıt belgesini genel olarak denetlemiyor |
| Kanıt Muafiyet Gerekçesi | Long text | yeni alan | yok |  |
| Kalıp Sürümü Snapshot | Text | yeni alan | yok |  |
| Düğüm Sürümü Snapshot | Text | yeni alan | yok |  |
| Koşul Snapshot JSON | Long text | yeni alan | yok |  |

## Ticaret Bacakları (yeni tablo adayı)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Bacak Kodu | Text / primary | test gerekli | Sevkiyatlar.Bacak Sırası (1299131/12911479, number) | Mevcut 'Bacak Sırası' sevkiyat bacağıdır; ticaret bacağıyla karıştırılmamalı |
| Proje | Link to Projeler | yeni tablo | yok |  |
| Üst Bacak | Link to Ticaret Bacakları | yeni tablo | yok |  |
| Bacak Türü | Single select | yeni tablo | yok |  |
| Durum | Single select | yeni tablo | yok |  |
| Başlangıç Tarihi | Date | yeni tablo | yok |  |
| Bitiş Tarihi | Date | yeni tablo | yok |  |
| Menşe Ülke | Text | yeni tablo | yok |  |
| Çıkış Ülkesi | Text | yeni tablo | yok |  |
| Varış Ülkesi | Text | yeni tablo | yok |  |
| Incoterm | Single select | test gerekli | Projeler.Incoterm (1299126/12039818, single_select); Sevkiyatlar.Incoterm (1299131/12039867, single_select) | AÇIK: v4.2 asıl kaynağı sözleşme diyor |
| Incoterm Sürümü | Text | yeni tablo | yok |  |
| Adlandırılmış Teslim Noktası | Text | yeni tablo | yok |  |
| Yerel Teslim Terimi | Text | yeni tablo | yok |  |
| Ödeme Yöntemi | Text veya select | test gerekli | Projeler.Ödeme Yöntemi (1299126/12047494, single_select) | Proje alanı varsayılan olur |
| Para Birimi | Text | yeni tablo | yok |  |
| Ticari Tutar | Number | yeni tablo | yok |  |
| Miktar | Number | yeni tablo | yok |  |
| Birim | Text | yeni tablo | yok |  |
| Satıcı Tarafı | Link to Proje Tarafları | yeni tablo | yok |  |
| Alıcı Tarafı | Link to Proje Tarafları | yeni tablo | yok |  |
| Üretici Tarafı | Link to Proje Tarafları | yeni tablo | yok |  |
| Tedarikçi Tarafı | Link to Proje Tarafları | yeni tablo | yok |  |
| İhracatçı Tarafı | Link to Proje Tarafları | yeni tablo | yok |  |
| İthalatçı Tarafı | Link to Proje Tarafları | yeni tablo | yok |  |
| Gümrük Beyan Tarafı | Link to Proje Tarafları | yeni tablo | yok |  |
| Taşıyıcı Tarafı | Link to Proje Tarafları | yeni tablo | yok |  |
| Sigortacı Tarafı | Link to Proje Tarafları | yeni tablo | yok |  |
| Fatura Keseni | Link to Proje Tarafları | yeni tablo | yok |  |
| Fatura Alıcısı | Link to Proje Tarafları | yeni tablo | yok |  |
| Gerçek Veri | Boolean | yeni tablo | yok |  |
| Kalıcı Kimlik (UUID) | Text | yeni tablo | yok |  |

## Ticari Dağılımlar (yeni tablo adayı)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Dağılım Kodu | Text / primary | yeni tablo | yok |  |
| Ticaret Bacağı | Link to Ticaret Bacakları | yeni tablo | yok |  |
| Dağılım Türü | Single select | yeni tablo | yok |  |
| Fatura Belgesi | Link to Belgeler | yeni tablo | yok |  |
| Fatura Kalem No | Text | yeni tablo | yok |  |
| Lot | Link to Ekipman Lotları | yeni tablo | yok |  |
| Sevkiyat | Link to Sevkiyatlar | yeni tablo | yok |  |
| Gümrük İşlemi | Link to Gümrük İşlemleri | yeni tablo | yok |  |
| Sözleşme | Link to Sözleşmeler | yeni tablo | yok |  |
| Miktar | Number | yeni tablo | yok |  |
| Birim | Text | yeni tablo | yok |  |
| Birim Fiyat | Number | yeni tablo | yok |  |
| Para Birimi | Text | yeni tablo | yok |  |
| Dağıtım Tutarı | Number | yeni tablo | yok |  |
| Kur Kaydı | Link to Kur Takibi | yeni tablo | yok |  |
| Gerçek Veri | Boolean | yeni tablo | yok |  |
| Kalıcı Kimlik (UUID) | Text | yeni tablo | yok |  |

## Finansal Hareketler (yeni tablo adayı)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Hareket Kodu | Text / primary | yeni tablo | yok |  |
| Proje | Link to Projeler | yeni tablo | yok |  |
| Ticaret Bacağı | Link to Ticaret Bacakları | yeni tablo | yok |  |
| Firma / Proje Tarafı | Link to Firmalar veya Proje Tarafları | test gerekli | Proje Tarafları.Firma (1368911/12913910, link_row) | HATA: bir bağlantı alanı iki tabloya bağlanamaz |
| Sözleşme | Link to Sözleşmeler | yeni tablo | yok |  |
| Fatura Belgesi | Link to Belgeler | yeni tablo | yok |  |
| Gider Kaydı | Link to Giderler ve Vergiler | yeni tablo | yok |  |
| Kredi | Link to Krediler | yeni tablo | yok |  |
| Geri Ödeme Satırı | Link to Geri Ödeme Planı | yeni tablo | yok |  |
| Kira Tahsilat Satırı | Link to Kira ve Tahsilat Planı | yeni tablo | yok |  |
| Hareket Türü | Single select | test gerekli | Geri Ödeme Planı.Ödeme Türü (1299810/12094235, single_select) | Seçenekler uyumlu olmalı |
| Yön | Single select | yeni tablo | yok |  |
| İşlem Tarihi | Date | test gerekli | Geri Ödeme Planı.Fiili Ödeme Tarihi (1299810/12094233, date) | Fiili ödeme bugün plan satırında; geçiş kuralı şart |
| Kayıt Tarihi | Date | yeni tablo | yok |  |
| Vade Tarihi | Date | yeni tablo | yok |  |
| Tutar | Number | test gerekli | Kira ve Tahsilat Planı.Tahsil Edilen USD (1299134/12039909, number) | Tahsil edilen tutar bugün plan satırında |
| Para Birimi | Text | yeni tablo | yok |  |
| Kur Kaydı | Link to Kur Takibi | yeni tablo | yok |  |
| Raporlama Para Birimi | Text | yeni tablo | yok |  |
| Raporlama Tutarı | Number | yeni tablo | yok |  |
| Banka İşlem Grubu | Text | yeni tablo | yok |  |
| Harici İşlem ID | Text | test gerekli | Geri Ödeme Planı.Ödeme Referansı / Dekont No (1299810/12094234, text) | Dekont no bugün plan satırında |
| Dağılım Sırası | Number | yeni tablo | yok |  |
| Ters Kayıt | Link to Finansal Hareketler | yeni tablo | yok |  |
| Ters Kayıt Nedeni | Long text | yeni tablo | yok |  |
| Onay Durumu | Single select | yeni tablo | yok |  |
| Kanıt Belgesi | Link to Belgeler | yeni tablo | yok |  |
| Gerçek Veri | Boolean | yeni tablo | yok |  |
| Kalıcı Kimlik (UUID) | Text | yeni tablo | yok |  |

## Proje Olay Günlüğü (yeni tablo adayı)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Olay Kodu | Text / primary | yeni tablo | yok |  |
| Proje | Link to Projeler | yeni tablo | yok |  |
| Süreç Adımı | Link to Süreç Adımları | yeni tablo | yok |  |
| Proje Dalı | Link to Proje Dalları | yeni tablo | yok |  |
| Olay Türü | Single select | yeni tablo | yok |  |
| Olay Tarihi | Date-time | yeni tablo | yok |  |
| Aktör Türü | Single select | yeni tablo | yok |  |
| Aktör Kimliği | Text | yeni tablo | yok |  |
| Önceki Durum | Text | yeni tablo | yok |  |
| Yeni Durum | Text | yeni tablo | yok |  |
| Değişiklik Nedeni | Long text | yeni tablo | yok |  |
| Kaynak Kayıt UUID | Text | yeni tablo | yok |  |
| İstek / Korelasyon ID | Text | yeni tablo | yok |  |
| Olay Verisi JSON | Long text | yeni tablo | yok |  |
| Önceki Olay Hash | Text | yeni tablo | yok |  |
| Olay Hash | Text | yeni tablo | yok |  |
| Kalıcı Kimlik (UUID) | Text | yeni tablo | yok |  |

## Varlıklar (yeni tablo adayı)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Varlık Kodu | Text / primary | yeni tablo | yok |  |
| Varlık Adı | Text | yeni tablo | yok |  |
| Varlık Türü | Single select | yeni tablo | yok |  |
| Proje | Link to Projeler | yeni tablo | yok |  |
| Lot | Link to Ekipman Lotları | test gerekli | Makineler.Lot (1299813/12047575, link_row) | Makineler.Lot ile ikiz riski |
| Hukuki Malik | Link to Firmalar | test gerekli | Makineler.Hukuki Malik (1299813/12067503, link_row) | Makineler ile ikiz riski; tek asıl kaynak seçilmeli |
| Fiili Kullanıcı | Link to Firmalar | test gerekli | Makineler.Fiili Kullanıcı (1299813/12067505, link_row) | Makineler ile ikiz riski; tek asıl kaynak seçilmeli |
| Ülke | Text | yeni tablo | yok |  |
| Konum | Text | test gerekli | Makineler.Konum (1299813/12067501, text) | Makineler ile ikiz riski; tek asıl kaynak seçilmeli |
| Edinim Tarihi | Date | test gerekli | Makineler.Mülkiyet Başlangıç Tarihi (1299813/12094107, date) | Makineler ile ikiz riski; tek asıl kaynak seçilmeli |
| Edinim Bedeli | Number | yeni tablo | yok |  |
| Para Birimi | Text | yeni tablo | yok |  |
| Mülkiyet Durumu | Single select | test gerekli | Makineler.Mülkiyet Durumu (1299813/12094108, single_select) | Makineler ile ikiz riski; tek asıl kaynak seçilmeli |
| Tescil Türü | Text | yeni tablo | yok |  |
| Tescil Numarası | Text | test gerekli | Makineler.Ruhsat / Tescil No (1299813/12067502, text) | Makineler ile ikiz riski; tek asıl kaynak seçilmeli |
| Tescil Ülkesi | Text | yeni tablo | yok |  |
| Durum | Single select | test gerekli | Makineler.Durum (1299813/12047571, single_select) | Makineler ile ikiz riski; tek asıl kaynak seçilmeli |
| Belgeler | Link to Belgeler | yeni tablo | yok |  |
| Gerçek Veri | Boolean | yeni tablo | yok |  |
| Kalıcı Kimlik (UUID) | Text | yeni tablo | yok |  |

## Mevzuat Oranları (yeni tablo adayı)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Referans Kodu | Text / primary | yeni tablo | yok |  |
| Ülke | Text | yeni tablo | yok |  |
| Oran Türü | Single select | yeni tablo | yok |  |
| İşlem Türü | Single select | yeni tablo | yok |  |
| Ürün Kod Sistemi | Text | yeni tablo | yok |  |
| Ürün Kodu | Text | yeni tablo | yok |  |
| Menşe Ülke | Text | yeni tablo | yok |  |
| Oran | Number | test gerekli | Gümrük İşlemleri.KDV Oranı (1299132/12039884, number); Projeler.Stopaj Oranı (1299126/12047499, number) | Oranlar bugün işlem/proje üzerinde |
| Oran Birimi | Text | yeni tablo | yok |  |
| Matrah Tanımı | Text | yeni tablo | yok |  |
| Geçerlilik Başlangıcı | Date | yeni tablo | yok |  |
| Geçerlilik Bitişi | Date | yeni tablo | yok |  |
| Yayın Tarihi | Date | yeni tablo | yok |  |
| Alınma Tarihi | Date | yeni tablo | yok |  |
| Kaynak Kurum | Text | yeni tablo | yok |  |
| Kaynak URL | Text | yeni tablo | yok |  |
| Kaynak Belgesi | Link to Belgeler | yeni tablo | yok |  |
| Onay Durumu | Single select | yeni tablo | yok |  |
| Onaylayan | Text | yeni tablo | yok |  |
| Onay Tarihi | Date | yeni tablo | yok |  |
| Kayıt Sınıfı | Single select | yeni tablo | yok |  |
| Kalıcı Kimlik (UUID) | Text | yeni tablo | yok |  |

## Belgeler (tablo 1299133)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Fatura No | (V1.0 tip belirtmiyor) | yeni alan | yok |  |
| Fatura Tarihi | (V1.0 tip belirtmiyor) | yeni alan | yok |  |
| Satıcı Tarafı | (V1.0 tip belirtmiyor) | test gerekli | Sözleşmeler.Veren / Satıcı Taraf (1301364/12067466, link_row); Sözleşmeler.Alan / Alıcı Taraf (1301364/12067468, link_row) | Sözleşme tarafları Firmalar bağlı; faturada Proje Tarafı mı Firma mı karar |
| Alıcı Tarafı | (V1.0 tip belirtmiyor) | test gerekli | Sözleşmeler.Veren / Satıcı Taraf (1301364/12067466, link_row); Sözleşmeler.Alan / Alıcı Taraf (1301364/12067468, link_row) | Sözleşme tarafları Firmalar bağlı; faturada Proje Tarafı mı Firma mı karar |
| Para Birimi | (V1.0 tip belirtmiyor) | yeni alan | yok |  |
| Net Tutar | (V1.0 tip belirtmiyor) | yeni alan | yok |  |
| Vergi Tutarı | (V1.0 tip belirtmiyor) | yeni alan | yok |  |
| Brüt Tutar | (V1.0 tip belirtmiyor) | yeni alan | yok |  |
| Ödeme Vadesi | (V1.0 tip belirtmiyor) | yeni alan | yok |  |
| Fatura Durumu | (V1.0 tip belirtmiyor) | yeni alan | yok |  |

## Sözleşmeler (tablo 1301364)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Ticaret Bacakları | (V1.0 tip belirtmiyor) | yeni tablo | yok | Önce hedef tablo gerekir (pilot kanıtı) |

## Ekipman Lotları (tablo 1299127)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Mal Sınıfı | (V1.0 tip belirtmiyor) | yeni alan | yok |  |
| Ticari Tanım | (V1.0 tip belirtmiyor) | yeni alan | yok |  |
| Menşe Ülke | (V1.0 tip belirtmiyor) | yeni alan | yok |  |
| Kalite Özellikleri JSON | (V1.0 tip belirtmiyor) | yeni alan | yok |  |
| Para Birimi | (V1.0 tip belirtmiyor) | kısmen mevcut | Ekipman Lotları.Birim Fiyat USD (1299127/12039825, number) | Yalnız USD var |
| Birim Fiyat | (V1.0 tip belirtmiyor) | kısmen mevcut | Ekipman Lotları.Birim Fiyat USD (1299127/12039825, number) | İkinci fiyat alanı ikiz riski; geçiş kuralı gerekir |
| Kur Kaydı | (V1.0 tip belirtmiyor) | yeni alan | yok |  |

## Gümrük İşlemleri (tablo 1299132)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Mevzuat Referansı | (V1.0 tip belirtmiyor) | yeni tablo | yok | Önce hedef tablo gerekir (pilot kanıtı) |
| Kur Kaydı | (V1.0 tip belirtmiyor) | yeni alan | yok |  |
| Ticari Dağılımlar | (V1.0 tip belirtmiyor) | yeni tablo | yok | Önce hedef tablo gerekir (pilot kanıtı) |

## Kur Takibi (tablo 1299816)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Kaynak Kurum | (V1.0 tip belirtmiyor) | kısmen mevcut | Kur Takibi.Kaynak (1299816/12911481, text) | Mevcut 'Kaynak' metni |
| Kaynak URL | (V1.0 tip belirtmiyor) | yeni alan | yok |  |
| Yayın Tarihi | (V1.0 tip belirtmiyor) | yeni alan | yok |  |
| Geçerlilik Bitişi | (V1.0 tip belirtmiyor) | kısmen mevcut | Kur Takibi.Geçerlilik Tarihi (1299816/12911483, date) | Yalnız tek tarih var |
| Onay Durumu | (V1.0 tip belirtmiyor) | yeni alan | yok |  |
| Baz Para Birimi | (V1.0 tip belirtmiyor) | kısmen mevcut | Kur Takibi.Kur Çifti (1299816/12047597, single_select) | Çiftten türetilebilir |
| Hedef Para Birimi | (V1.0 tip belirtmiyor) | kısmen mevcut | Kur Takibi.Kur Çifti (1299816/12047597, single_select) | Çiftten türetilebilir |
| Kaynak Belgesi | (V1.0 tip belirtmiyor) | yeni alan | yok |  |

## Krediler (tablo 1299129)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Finansal Hareketler | (V1.0 tip belirtmiyor) | yeni tablo | yok | Önce hedef tablo gerekir (pilot kanıtı) |

## Kira ve Tahsilat Planı (tablo 1299134)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Finansal Hareketler | (V1.0 tip belirtmiyor) | yeni tablo | yok | Önce hedef tablo gerekir (pilot kanıtı) |

## Giderler ve Vergiler (tablo 1299135)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Finansal Hareketler | (V1.0 tip belirtmiyor) | yeni tablo | yok | Önce hedef tablo gerekir (pilot kanıtı) |

## Makineler (tablo 1299813)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Varlık | (V1.0 tip belirtmiyor) | yeni tablo | yok | Önce hedef tablo gerekir (pilot kanıtı) |

## Tahsisler (tablo 1301365)

| Öneri | Önerilen tip | Sınıf | Mevcut karşılık | Not |
|---|---|---|---|---|
| Varlık | (V1.0 tip belirtmiyor) | yeni tablo | yok | Önce hedef tablo gerekir (pilot kanıtı) |
