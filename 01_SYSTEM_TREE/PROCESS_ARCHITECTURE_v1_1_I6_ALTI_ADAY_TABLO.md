# V1.1 İ6 – Altı yeni tablo adayı: gerekli / ertele / gereksiz

**Tarih:** 11.12.2026 · **Oturum:** CLAUDE-20261211-005 (SYS-010 ID 68) · **Görev:** TASK-PROC-002 (SYS-008 ID 98)
**Statü:** ÖNERİ. TEST EDİLMEDİ. Tablo veya alan açılmadı.
**Ölçüt:** DEC-SYS-039 ilke 1 (yeni tablo ancak pilot kanıtlarsa), ilke 2 (tek asıl kaynak), ilke 7 (planlanan ile gerçekleşen ayrı), ilke 8 (geçmiş silinmez).

**Kararların anlamı:** *Gerekli* = pilot ihtiyacı gösterdi; açmak yine ayrı onay ister. *Ertele* = kanıt yetersiz, yeniden bakma koşulu yazılı. *Gereksiz* = hiç açılmamalı.

## Özet

| Aday | Öneri | Buğday (İ4) | Çin (İ5) |
|---|---|---|---|
| Finansal Hareketler | **Gerekli** | Güçlü | Güçlü |
| Ticari Dağılımlar | **Gerekli** | Güçlü | Sınanmadı |
| Ticaret Bacakları | Ertele | Orta-güçlü | Sözleşmeler yeter görünüyor |
| Proje Olay Günlüğü | Ertele | Yok | Yok |
| Varlıklar | Ertele | Yok | Makineler karşılıyor |
| Mevzuat Oranları | Ertele | Dolaylı | Yok |

Hiçbiri için “gereksiz” demiyorum: iki masa başı pilot, bir ihtiyacın hiç doğmayacağını göstermez.

## 1. Finansal Hareketler – Gerekli

**Gerekçe:** Tarihli ve kısmi para hareketinin tutulacağı yer yok.
**Kanıt:** Tedarikçiye kısmi ödeme ve peşinat için yer yok. Gidere yazılırsa maliyet mükerrer olur (İ4 örneği: 1.524.000 yerine 2.364.000). Geri Ödeme’de ödenen tutar alanı yok. Kira’daki “Tahsil Edilen USD” yalnız birikimli.
**En küçük kapsam (öneri):** tarih, yön, tutar, para birimi, karşı taraf, banka referansı, ilgili borç/alacak.
**Açmadan önce:** Ödendi/tahsil edildi bilgisinin asıl kaynağı bu tablo olmalı. Eski alanlar için geçiş kuralı yazılmazsa ikiz oluşur. Adımın tamamlanması hareket üretmemeli (ilke 7).
**Açık:** S4 (tek transferle çok fatura). Cevap, dağıtımın burada mı Dağılımlar’da mı tutulacağını belirler.

## 2. Ticari Dağılımlar – Gerekli

**Gerekçe:** Lot ile sevkiyat ve satış arasında miktar tutulamıyor. Bugünkü çözüm lot bölmek; bölme geçmişi kayboluyor (ilke 8).
**Kanıt:** İ4: kalem-lot, lot-sevkiyat, lot-satış miktarları için yer yok. İ5: 1 lot = 1 sevkiyat ve seri takip olduğu için ihtiyaç doğmadı.
**En küçük kapsam (öneri):** kaynak, hedef, miktar, birim, tür. İlk sınama Lot→Sevkiyat ve Lot→Satış.
**Açmadan önce:** Kısmi sevkiyat ve fire örneğiyle deneyin. Stok ayrı elle yazılmamalı; teslim alınan eksi satılan olarak hesaplanmalı.

## 3. Ticaret Bacakları – Ertele

**Gerekçe:** Sözleşmeler tablosunda Alım (Tedarik) türü, veren/alan, tutar ve para birimi zaten var. Yeni tablo ikiz riski taşır.
**Kanıt:** İ5’te SINOMACH → SPC alım sözleşmesi girilmemiş; bu veri eksiği, tablo eksiği değil. Tabloda Incoterm ve ödeme koşulu alanı yok.
**Yeniden bak:** Aynı projede farklı teslim koşullu alım ve satış Sözleşmeler ile denendiğinde (ilke 3 ve 4). Yetmiyorsa önce Incoterm alanı, sonra tablo değerlendirilsin.

## 4. Proje Olay Günlüğü – Ertele

**Gerekçe:** Pilotlar ihtiyaç üretmedi. Yazışmalar ve süreç adımları ayrı amaçlarla var.
**Risk (şema gözlemi, pilot kanıtı değil):** Makineler’de ihtar, fesih ve temerrüt için tek tarih alanı var; ikinci olay birincinin üzerine yazar (ilke 8).
**Yeniden bak:** Gerçek bir temerrüt/geri alma senaryosu veya adım yeniden açma kaydı (İ3-K6) gerektiğinde.

## 5. Varlıklar – Ertele

**Gerekçe:** Seri takipli ekipman Makineler’de; malik, kullanıcı ve yaşam döngüsü alanları mevcut. İ2 de erteleme önermişti (ID 98 özetinden).
**Yeniden bak:** Seri numarasız kalıcı varlık (arazi, depo, elevatör gibi) yönetilecek bir pilot çıkarsa.

## 6. Mevzuat Oranları – Ertele

**Gerekçe:** İki pilot oran tablosunu zorunlu kılmadı.
**Risk:** Gümrük İşlemleri’nde KDV Oranı elle giriliyor; kaynak ve geçerlilik tarihi yok. Muafiyetler tablosunda Dayanak ve Geçerlilik Bitişi var, ama o yalnız muafiyet için.
**Yeniden bak:** Gerçek veriye geçmeden önce. İthalat yasağı gibi bir kısıt oran değildir; İ4’ün önerdiği gibi kaynaklı bir kontrol adımı ister.

## Önerilen sıra (onay verilirse)

1. Finansal Hareketler: iki pilot da gösteriyor.
2. Ticari Dağılımlar: kısmi sevkiyat örneğiyle.
3. Ticaret Bacakları sınaması: tablo açmadan, Sözleşmeler üzerinde.

Her açılış için eski ödeme/miktar alanlarının ne olacağı önceden yazılmalı.

## Kapsam sınırı ve KALAN İŞ

- Okunan: SYS-009, DEC-SYS-039, ID 98 özetleri; Sözleşmeler, Muafiyetler, Yazışmalar, Makineler, Gümrük şemaları.
- Okunmayan: İ2, İ3, İ4 belgelerinin kendisi; SYS-001 ve KNW-001. İ4 kanıtı özetten alındı, canlıdan yeniden sayılmadı.
- **KALAN İŞ [Git yazma]:** Bu dosya `ai/claude/TASK-PROC-002-v1-1-plan` dalında `01_SYSTEM_TREE/` altına (main’e değil). İ3, İ4, İ5 dosyaları da bekliyor. Geri alma: daldan silmek.