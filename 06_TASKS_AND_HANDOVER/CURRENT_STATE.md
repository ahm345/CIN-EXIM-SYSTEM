# Güncel Durum Özeti (anlık görüntü)

> **Bu bir anlık görüntüdür, kaynak değildir.** Görevlerin kaynağı Baserow `SYS-008` (+ `TASK-SIRA-001` sıralı liste), oturumların kaynağı `SYS-010`'dur. Aşağıdaki bilgi **2026-12-03 08:29 (+03:00)** itibarıyla canlı Baserow'dan salt okunur okunmuştur (şema 02.12 03:47 UTC dökümü + 03.12 05:27 UTC yeniden okuma; satır sayıları 03.12 sabahı). Yeni AI: önce canlı SYS-010 ve SYS-008'i oku; bu dosya kısayoldur. Önceki sürümü (2026-11-06…11-23 notları) Git geçmişinde bulursun; o sayılar eskidir.

## Şema güncellemesi (2026-12-28)

Canlı şema: 55 tablo, alan / ilişki / formül **1118 / 257 / 91**, hash `d502bee6ec8a`, `live_schema_check` sapma 0. Aşağıdaki bölümler 03.12 tarihlidir.

## Canlı doğrulanan sayılar (2026-12-03)

| Konu | Değer |
|---|---|
| Veritabanı | `baserow`, ID 263856 |
| Tablo | 50 (operasyonel + 6 senaryo + 11 SYS + 3 CHAT + 7 KNW). Eski `Table` (ID 620460) canlıda **yok**; 05.11 denetim raporu orada idi |
| Alan / ilişki alanı / formül | 1018 / 235 / 91 (`02_DATABASE_SCHEMA/INVENTORY.json`, hash `0f3f03db8167`, 2026-12-03T08:29:21+03:00) |
| UUID alanı | 50 tablonun 50'sinde var (şema). Değer doluluğu/tekilliği **02.12 yedeğinde** 1252 satırda doğrulandı (boş/geçersiz/yinelenen 0); canlıda yeniden taranmadı |
| SYS-009 protokol | v2.0 (06.12.2026, konu bazlı tek metin, DEC-SYS-036, CHG-SYS-047; sonradan CHG-SYS-051/052; sürüm için canlı SYS-009 `Protokol Sürümü` esastır) — bkz. `PROTOCOL_MIRROR.md`, `SOURCE_OF_TRUTH.md` |
| Satır sayıları (03.12 sabahı, canlı) | SYS-008 80 · SYS-004 50 · SYS-005 29 · SYS-010 29 · SYS-006 11 · SYS-011 17 |
| Yedek | Drive SURECYONETIM › 03_YEDEK › 2026-12-02_baserow-263856_tam: 50 tablo, 1252 satır, SHA-256 manifestle eşleşti; yedek anı yaklaşık 02.12 09:20–11:14 UTC (kesin an bilinmiyor); manifest imzası doğrulanmadı; graf/karar kayıtlarının bir kısmını (ör. DEC-SYS-029, CHG-SYS-040) **içermez** → yapısal işten önce taze yedek |
| Geri yükleme | Kullanıcı yedeği ayrı veritabanına elle yükleyip saydı, "normal" dedi (SYS-007 `RST-20261202-001`; Claude yeni veritabanını görmedi → kullanıcı beyanı). TASK-BAK-001 kullanıcı doğrulamasıyla kapandı (SYS-008 ID 20) |
| Git | `main` = 91455e6 (2026-11-23). Bu dal (`ai/claude/git-master-sync-20261203`) şemayı ve protokol aynasını canlıya hizalar; **main'e birleştirme kullanıcı onayıyla yapıldı (03.12.2026)** |

## Bilinen açık konular (ayrıntı: `KNOWN_ISSUES.md`, görevler Baserow'da)

- **MASTER_SYSTEM_ARCHITECTURE v0.5** artık Git'te: `01_SYSTEM_TREE/MASTER_SYSTEM_ARCHITECTURE.md` (asıl yer, kullanıcı kararı 03.12.2026). Drive'daki v0.4 (ID `1uSSIi0CqcvxZj7-sqfBYe5zGVTJ9PbqR`) eski kopyadır, yerinde düzenlenemez; KNW-004 atfı Git yoluna çevrilmeli.
- **Bilgi grafı (KNW-005/006):** TASK-GRAF-007 açık (V-089 eski `Table` düğümüne gidiyor, 17 bağlantısız düğüm, DEC-SYS-026..029 ve 02.12 yedeği için düğüm yok).
- **Test AI raporları (kullanıcı getirdi, Claude doğrulamadı):** sevkiyat kontrol formülünün belgesiz sevkiyata `OK` verdiği (TASK-SEV-001), Belgeler `Dosya Kontrolü`nün Drive linkini saymadığı, DSCR tanımının senaryo tablosunda farklı olduğu, buğday lotlarının `Adet`te tutulup birimin ayrılmadığı (TASK-BIRIM-001). Bunlar Baserow'da açık görevlerdir; kanıt için canlı kayıt okunmalı.
- **Panel:** gömülü veri 9–17 Kasım; `build.py` `/tmp` yollarına bağlı; sürüm bilgisi tek kaynaktan yönetilmiyor (panel v25/v26 Git'te, Baserow kayıtları v32 diyor). Dokunulmadı.
- **Soğuk başlangıç testi (TASK-AI-TEST-001):** puanlı resmî test yapılmadı; SYS-006 `TEST-AI-20261203-001` kısmi değerlendirme.
- **SYS-008:** 11 görevin seçmeli durum/öncelik alanı boş; "Uygulandı – doğrulama bekliyor" görevleri bağımsız doğrulama bekliyor (R12).
- **Karar bekleyen:** PRN-008 ile buğday lotları çelişkisi; kullanıcıdan beklenenler SYS-010 ID 29'dadır.

## Git deposu durumu

Şema belgeleri `tools/build_schema_docs.py` → `build_xray.py` → `schema_diff.py` → `build_field_dictionary.py` ile canlı şemadan yeniden üretildi (KNW-001..007 META'ya eklendi; `--base` kullanılmadı, böylece silinmiş `Table` envantere taşınmadı). `tools/live_schema_check.py` eklendi: `INVENTORY.json` ile canlı `get_table_schema` dökümünü karşılaştırır (`handover_check.py` yalnız depo içini denetler). Ayrıntı: `04_CHANGE_HISTORY/CHANGELOG.md` (repo-v0.5.0).

## Sonraki en mantıklı adımlar (öneri, karar kullanıcıda)

1. KNW-004/graf FIL-MASTER atfını Git yoluna çevir (Baserow metin düzeltmesi).
2. Yapısal işten önce taze Baserow dışa aktarma; geri yükleme testi sonrası SYS-003'e kayıt.
3. KNW grafı düzeltmeleri (TASK-GRAF-007), sevkiyat kontrol formülü (TASK-SEV-001), birim modeli (TASK-BIRIM-001).
