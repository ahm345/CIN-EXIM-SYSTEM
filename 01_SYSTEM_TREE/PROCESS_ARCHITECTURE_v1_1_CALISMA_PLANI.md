# Süreç Mimarisi V1.1: Çalışma planı (V1.0 incelemesinin sonucu)

Tarih: 10.12.2026. Hazırlayan: Claude (CLAUDE-20261210-001, SYS-010 ID 60).
Takip: Baserow SYS-008 TASK-PROC-002 (ID 98) `Test Sonucu`. Durumlar orada güncellenir.

**Bu bir uygulama izni değildir.** Baserow'da tablo, alan, ilişki, formül veya operasyonel kayıt değişikliği için kullanıcının ayrı ve açık onayı gerekir. İ1-İ8 salt okuma ve belge işidir.

**Bu belge yeni bir mimari değildir.** Güncel taslak `PROCESS_ARCHITECTURE_v4_2_HEDEF_MIMARI.md` dosyasıdır. V1.1, V1.0'dan işe yarayanları ve iki bağımsız incelemenin düzeltmelerini v4.2 üzerine ekleyecek iş listesidir.

## Kaynaklar (hepsi BEYAN; canlıdan doğrulanmadıkça kanıt değil)
`process_arch_sources/` altında:
- `teknik_mimari_v1_0_dis_ai.txt`: V6.0 değerlendirmesi ve "Teknik Mimari v1.0" önerisi.
- `v1_0_inceleme_1.txt`: birinci bağımsız inceleme.
- `v1_0_inceleme_2.txt`: ikinci bağımsız inceleme.

## Kontrol edilen noktalar (10.12.2026)
| Konu | Sonuç |
|---|---|
| Canlı tablo sayısı | 55. "56" ifadesi yanlış |
| Git `INVENTORY.json` | 50 tablo / 1018 alan (03.12 üretimi); canlının gerisinde |
| V1.0 ilişki haritası "Projeler 1:N Proje Türleri" | Yön ters. Doğrusu: Proje Türleri 1:N Projeler |
| V1.0 "Link to Firmalar veya Proje Tarafları" | Yapılamaz: bir bağlantı alanı tek tabloya bağlanır |
| V1.0'daki Varlıklar alanları | Hukuki malik, fiili kullanıcı, konum, tescil, mülkiyet durumu Makineler ile ikiz olur |
| `Uygulanmaz` | İlerleme paydasından çıkmıyor |
| `Adım Kontrolü` | `Not` alanına bakıyor, kanıt belgesini genel olarak denetlemiyor |

## İş listesi

| Kod | İş | Önce | Teslim | Kabul testi |
|---|---|---|---|---|
| İ1 | V1.0'daki her alan/ilişki önerisini canlı şemayla eşle: tablo ID, alan ID, mevcut ve önerilen tip, zorunluluk, tekillik, hedef, kardinalite, asıl kaynak, geçiş yöntemi | yok | Eşleme tablosu | Her öneri "mevcut / eksik / yeni alan / yeni tablo / test gerekli" sınıfında; ID'si olmayan "yok" yazılı |
| İ2 | Aşağıdaki tasarım hatalarını ve boşlukları gider | İ1 | v4.2'ye ek bölüm | Her madde için karar önerisi veya açık soru yazılı |
| İ3 | Süreç motoru: V1.0 durum tablosu (§7.6) ve 28 kabul testi (§14) ile v4.2 §3 ve T1-T7'yi birleştir | İ1 | Tek kural ve test listesi | Çelişen kural yok; beklenen değerler yazılı |
| İ4 | Buğday pilotu, kayıt bazında masa başı: tedarikçi ve alım sözleşmesi, fatura ve kalemleri, lot ve bölünmesi, Rusya ihracat/gümrük, birden çok sevkiyata dağıtım, Kazakistan ithalat/gümrük, kısmi ödeme/tahsilat, depolama veya iç satış | İ2, İ3 | Örnek kayıt zinciri (canlıya yazılmaz) | Her kaydın tablosu, bağı, miktar ve tutar mutabakatı gösterilmiş |
| İ5 | Çin makine/leasing pilotu: üretici, tedarikçi, finansör, SPC, TOO, mülkiyet, teslimat, kira tahsilatı | İ2, İ3 | Aynı | Aynı; v4.2'deki 19 açık / 21 kapalı kalıp satırı beklentisi tutuyor |
| İ6 | Her yeni tablo için pilot kanıtına göre "gerekli / gereksiz / ertele" | İ4, İ5 | Gerekçe tablosu | Kanıtsız tablo önerilmiyor |
| İ7 | SYS-008'deki mevcut görevleri (10.12'de 98 satır) bu işlerle eşle | yok | Eşleme listesi | Mükerrer görev açılmamış |
| İ8 | v4.2 + V1.1 sonuçlarını tek ana belgede topla; kullanıcıya tek karar listesi sun | İ1-İ7 | Tek belge | Git'e erişen başka bir YZ aynı sonuca varabiliyor |

## İ2: giderilecek maddeler
1. İlişki yönleri ve kardinaliteler (yukarıdaki tablo).
2. Ticaret bacağı x proje tarafı x rol: rol başına ayrı alan yerine genişleyebilir ilişki (geçerlilik tarihiyle). Yeni tablo açmadan `Proje Tarafları` satırına bacak bağı eklemek de seçenek olarak sınanır.
3. Ticari dağılım: her dağılım türü (fatura kalemi-lot, lot-sevkiyat, gümrük...) için kaynak, hedef, miktar, tutar, mutabakat kuralı ayrı.
4. Finans: muhasebe defteri değil, ödeme/tahsilat hareketi ve mutabakat alt modeli. Bir hareket birden çok fatura/sözleşme/bacağa dağıtılabilir. Süreç adımı bağı isteğe bağlı; çoka-çok gerekip gerekmediği pilotta sınanır.
5. Varlıklar açılırsa ortak kimlik ve mülkiyet orada, makine teknik bilgisi Makineler'de; aynı bilgi iki yerde değiştirilemez.
6. Mevzuat oranları: tablo sonra açılsa da veri modeli şimdi tasarlanır (ülke, tarife kodu, menşe, gümrük rejimi, resmi kaynak, yürürlük dönemi, insan onayı).
7. Olay geçmişi: SYS-004 ve SYS-011 ile farkı tanımlanır. Yeni tablo ertelenebilir, geçmiş kaybedilemez.
8. Projeler'deki ithalatçı, fatura alıcısı vb. alanlar varsayılan kalır; işlem düzeyindeki ihtiyaç ayrıca çözülür.
9. **Açık çelişki:** Incoterm'in asıl kaynağı V1.0'da ticaret bacağı, v4.2'de sözleşme. Pilotta sınanıp kullanıcıya tek soru olarak sunulur.

## Yeni tablo adayları (hiçbiri açılmayacak; İ6'da değerlendirilir)
| Aday | Ön görüş (inceleme 2) |
|---|---|
| Ticaret Bacakları | Güçlü ihtiyaç |
| Ticari Dağılımlar | Güçlü ihtiyaç |
| Finansal Hareketler | Güçlü ihtiyaç |
| Proje Olay Günlüğü | Mevcut SYS ile karşılaştır |
| Varlıklar | Pilotla kanıtla |
| Mevzuat Oranları | Veri kapsamını netleştir |

## Bir YZ bu işe nasıl başlar
1. Baserow SYS-009'u oku, SYS-010'da kendi oturum satırını aç.
2. SYS-008 TASK-PROC-002 (ID 98) `Test Sonucu`ndaki ilk "Açık" işi al; önüne oturum kodunu yaz.
3. Süreç kararları için v4.2 §8'deki kullanıcı kararlarını bekle; kendin karara bağlama.
4. Bitirdiğin işi kanıtıyla yaz. Pilotta çalıştırılmamış hiçbir şeye "test edildi" deme.
