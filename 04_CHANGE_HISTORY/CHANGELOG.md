# Değişiklik Günlüğü (Git tarafı)

Bu dosya **bu deponun** teknik değişikliklerini kronolojik tutar. Baserow yapısal değişiklikleri `SYS-004`'te, kararlar `SYS-005`'te tutulur; buradaki kayıtlar onlara referans verir. Yeni kayıt eklerken `CHANGE_TEMPLATE.md` alanlarını kullan; en yeni kayıt en üstte.

---

## 2026-12-28 — Şema belgeleri canlıya eşitlendi (55 tablo)

| Alan | Değer |
|---|---|
| Ne değişti? | `02_DATABASE_SCHEMA/` yeniden üretildi (50→55 tablo, 1018→1118 alan); `SYSTEM_TREE.md` okuma kuralı ve süreç motoru; `build_schema_docs.py` 5 tablo tanımı |
| Neden? | Yeni gelen AI büyük resmi ayrıntısıyla görsün. Kullanıcı onayı 28.12.2026 |
| Test | `live_schema_check.py`: sapma 0; `handover_check.py`: 0 hata |
| Yapılmadı | Baserow'a yazılmadı; SYS-004/008/010 kaydı açılmadı |

---

## repo-v0.5.1 — 2026-12-04 — Tek kaynak kuralı ve Seviye 0 senkron kontrolü

| Alan | Değer |
|---|---|
| Ne değişti? | Yeni `05_AI_PROTOCOLS/SOURCE_OF_TRUTH.md` (bilgi türü → tek kaynak; kopyalar işaretçi veya üretilmiş; kademeli kontrol Seviye 0/1/2). Yeni `tools/sync_check.py` ve `06_TASKS_AND_HANDOVER/SYNC_STATE.json`. `SYSTEM_TREE.md` bayat satırları düzeltildi (2026-11-06 tarihi, KNW tabloları yok, "yedek doğrulanmadı", araç listesi). `AI_START.md` araç tablosuna sync_check eklendi. |
| Neden? | Kullanıcı kararı 04.12.2026: her bilgi türünün tek kaynağı olsun, kopyalar elle yazılmasın. Bulgu: Drive `INDEX.md` (22.11) silinmiş eski yedek ifadesini taşıyor; `SYSTEM_TREE.md` repo-v0.5.0'da kısmen güncellenmişti. |
| Baserow / Drive bağlantısı | Baserow karar/görev/oturum kayıtları ayrı yazılır (SYS-005, SYS-008, SYS-010). Drive: `00_BURADAN_BASLA` ve eski INDEX'in arşive taşınması ayrı adım. |
| Test | `sync_check.py`: envanterden üretilen girdiyle SENKRON (çıkış 0), bir tablo adı ve protokol sürümü değiştirilmiş girdiyle SAPMA (çıkış 1). Girdi canlı değil envanterden türetildi; canlı `list_tables` 04.12 ile tablo kimlik kümesi ayrıca elle karşılaştırıldı (50/50 aynı). |
| Yapılmadı | Tablo içi alan değişikliği Seviye 0'da görünmez; zaman alanları 45 tabloda yok (TASK-ZAMAN-001 öneri); Apps Script kararı bekliyor. |
| Ek (05.12.2026) | SYS-009 v1.12 (kademeli yedek, DEC-SYS-031, CHG-SYS-042; başka bir YZ oturumu yazdı) ile hizalandı: `PROTOCOL_MIRROR.md` v1.12 eki, `YEDEK_KONTROL_LISTESI.md` yeniden yazıldı (Kademe A/B/C; eski `99_YEDEK` yanlışı düzeltildi; TASK-GIT-YEDEK-001), `SOURCE_OF_TRUTH.md` zaman alanı bölümü düzeltildi (MCP created_on/updated_on göstermez ve oluşturamaz; alan arayüzden eklenir, TASK-ZAMAN-001), `AI_START.md` Drive `BURADAN_BASLA.md` işaretçisi ve yedek cümlesi, `SYNC_STATE.json` protokol 1.12. |

## repo-v0.5.0 — 2026-12-03 — Git'in canlı Baserow'a hizalanması (TASK-GIT-SCHEMA-001, TASK-GIT-MASTER-001 kısmi)

| Alan | Değer |
|---|---|
| Ne değişti? | `02_DATABASE_SCHEMA/` araçlarla yeniden üretildi: 44 → 50 tablo, 896 → 1018 alan, 223 → 235 ilişki, 91 formül (değişmedi); KNW-001..007 eklendi, eski `Table` (620460) düştü (`SCHEMA_DIFFS.md`: 71 değişiklik). `tools/build_schema_docs.py`: KNW grubu ve 7 tablo amacı. `PROTOCOL_MIRROR.md` v1.8 → v1.10 (v1.9 Drive kuralı, v1.10 R12). Silinmiş eski yedek veritabanına ait tüm atıflar kullanıcı talimatıyla (2026-12-03) bu depodan kaldırıldı (CLAUDE.md, AI_START, skill, PLATFORM_SETUP, LOG_ARCHIVE_RULE, YEDEK_KONTROL_LISTESI, AI_DEVIR, KNOWN_ISSUES). Panel dist/src içindeki gömülü veri metninden de yalnız bu ifade silindi (başka içerik değişmedi). `CURRENT_STATE.md` yeniden yazıldı, `AI_DEVIR.md` eki, `KNOWN_ISSUES.md` KI-05/16 düzeltildi, KI-19..21 eklendi, README/MODULES/SYSTEM_TREE/RELEASES güncellendi. **Yeni araç:** `tools/live_schema_check.py` (envanter ↔ canlı şema sapması). |
| Neden? | Git 9–10 gün geride kalmıştı (44 tablo, protokol v1.8); AI eski haritayla başlama riski. Kullanıcı isteği 2026-12-03 08:25 (Git senkronu Claude Code'da). Başka bir YZ'nin ZIP incelemesi aynı sapmayı bağımsız buldu (44→50, v1.8→v1.10, `--base` eski tabloyu silmiyor, `handover_check` canlıyı görmüyor). |
| Baserow / Drive bağlantısı | Baserow'a bu dal yazmaz. Şema girdisi: `get_table_schema` dökümleri (02.12 03:47 UTC tam; 03.12 05:27 UTC 29 tablo yeniden okundu, farksız). SYS-004/SYS-008/SYS-010 kayıtları ayrı yazılır. |
| Test | `build_*` araçları çıkış 0; `handover_check` 0 hata; `live_schema_check` güncel envanterde SENKRON, 44'lük eski envanterde 71 sapma (negatif test). Şema girdisinin 21 tablosu (SYS/CHAT/KNW) 02.12 dökümünden; canlı yeniden okumayla alan sayıları örtüştü, alan alan karşılaştırma yalnız 29 tabloda yapıldı. |
| MASTER | `01_SYSTEM_TREE/MASTER_SYSTEM_ARCHITECTURE.md` v0.5: asıl yer Git (kullanıcı kararı 03.12.2026; Drive v0.4 yerinde düzenlenemiyordu). Düzeltmeler: §4 "KNW-005/006'da UUID yok" yanlıştı (50/50 tabloda var), Git/yedek/protokol/SYS-010 durumu, silinmiş yedek DB atıfı, R12. |
| Yapılmadı | Panel (v25/v26, bayat, dokunulmadı). `main`'e birleştirme kullanıcı onayıyla (03.12.2026) yapıldı. |

---

## repo-v0.4.7 — 2026-11-21 — Panel v25: Dosya ara sayfası

| Alan | Değer |
|---|---|
| Ne değişti? | `panel/src/add17.js` ve `drive.json`: Çalışma ve Drive menüsünde "Dosya ara" sayfası. Drive SURECYONETIM klasöründeki 62 dosyanın anlık görüntüsü (gerçek klasör yoluyla); arama, Proje/Konu/Tür/Biçim/Kaynak/Baserow-kaydı süzgeçleri, çoklu seçim, seçili linkleri ve CSV'yi üretme/kopyalama. |
| Neden? | Kullanıcı isteği (2026-11-20): tüm dosyaların seçilebildiği, süzülebildiği bir arama sayfası. |
| Baserow / Drive bağlantısı | Baserow'a yazmaz. Drive listesi statik anlık görüntüdür (2026-11-20); yeni dosyada yenilenmesi gerekir. P02-P04 demo dosyaları Drive'dadır, Baserow Belgeler'de satırları henüz yoktur. |
| Test | jsdom 70/0; Chromium (Playwright): sayfa hatası yok, 62 satır, arama, seçim ve CSV denendi. |

---

## repo-v0.4.6 — 2026-11-20 — Panel v24: LOI/Teklif adımları ve TPL düzeltmesi

| Alan | Değer |
|---|---|
| Ne değişti? | Tüm süreç şablonlarına (boş hariç) başta "Niyet mektubu (LOI)" ve "Teklif" adımları eklendi; Evrak ve Drive sayfaları güncellendi (`panel/src/add16.js`). v24'ün ilk derlemesi (71062d0) gerçek tarayıcıda açılmıyordu: `add16.js` kapsam dışındaki `TPL` adını kullanıyordu. Düzeltme: `TAS.TPL` kullanılıyor. `add15.js` testi boş proje durumunu geçerli sayıyor. |
| Neden? | Kullanıcı isteği (2026-11-19); başka AI'nın doğrulamasında "TPL is not defined" hatası bulundu, Chromium'da tekrarlandı. |
| Baserow / Drive bağlantısı | SYS-004 ID 31 (CHG-SYS-021: Belgeler Tür'e LOI ve Teklif; satır 90-92). SYS-010 ID 14. Drive: 00_KALIPLAR'a LOI, Teklif, LC Belge Seti kalıpları. |
| Test | jsdom 68/0; gerçek Chromium (Playwright): sayfa hatası yok, v23/v24 testleri geçti. jsdom ilk derlemedeki hatayı yakalamamıştı, bu yüzden artık Chromium ile de denenir. |

---

## repo-v0.4.5 — 2026-11-18 — Panel kaynağı depoya alındı (TASK-DASH-001 kısmi)

| Alan | Değer |
|---|---|
| Ne değişti? | `panel/` eklendi: CIN EXIM Kontrol Paneli kaynağı (`panel/src`), derlenmiş v23 (`panel/dist`), derleme notu (`panel/README.md`). `build.py` gömülü veri dosyasını bağıl yoldan okur. Derleme tekrarlandı, çıktı artifact v23 ile birebir aynı. |
| Neden? | Panel yalnız bir AI çalışma alanında ve artifact'ta duruyordu; kaybolma riski vardı (SYS-010 ID 14, SYS-008 TASK-DASH-001). |
| Baserow / Drive bağlantısı | SYS-004 ID 30 (CHG-SYS-020: Belgeler'e Drive Linki, Format, Örnek). SYS-008 ID 27-29 (TASK-WEB-001, TASK-DRIVE-001, TASK-ORNEK-001). SYS-010 ID 14. Drive ana klasör ID `1QKDO1b9d1pPZhAwe3ImkN0LXTYFxwG1b`. |
| Test | jsdom 67 geçti / 0 kaldı (2 not); build tekrarlanabilirliği doğrulandı. Canlı Baserow okuma düğmesi gerçek bağlantıyla denenmedi. |
| Risk | Gömülü veri DEMO anlık görüntüsüdür. TASK-DASH-001 tamamlanmadı: otomatik yayın/sürümleme yok. |
| Onay | Kullanıcı sohbette Git'te gereken işlerin yapılmasını istedi. Dal `ai/claude/TASK-DASH-001`; `main`'e birleştirme kullanıcı onayı bekliyor. |

---

## repo-v0.4.4 — 2026-11-08 — CHAT menü v0.4 (0-8, konum, yönler, fikir, iş emri)

| Alan | Değer |
|---|---|
| Ne değişti? | `CHAT_PROTOCOL.md` v0.4: menü M1-M5 yerine 0-8; bölüm 1c (konum başlığı, harita, yönler: geri/yukarı/aşağı/yan/sıradaki), 2c (fikir ve dal), 5b (iş emri hattı, VS Code zorunlu değil); konu seçimi harfle; sayaç yasak; onay = kullanıcının "evet"i. `10_STANDARTLAR`: K7, P8. `PLATFORM_SETUP.md` 2b metni güncellendi. |
| Neden | Kullanıcı web sohbetinde konuları karıştırıyor (2026-11-08): harita, kavşak ve yön istedi; VS Code zorunlu olmasın. |
| Etkilenen Baserow | CHAT-001'e `Üst Konu Kodu` (text), `Bölge` (Yapı/Chat/İş); CHAT-002'ye `Fikir Durumu` (Park/Konuya dönüştü/Arşiv) ve Not Türü `Fikir` (SYS-004 `CHG-SYS-017`); karar SYS-005 `DEC-SYS-005`. KONU-001=Yapı, KONU-002=Chat. Şema 44 tablo, **896 alan**, hash `5f2d986ef22c`. |
| Kullanıcı onayı | "sen yapmaya başla" 2026-11-08 15:21; "yap hepsini" 2026-11-08 15:59 (Baserow alanları, DEC-SYS-005, main'e alma). |
| Test | `handover_check` aşağıda. Canlı platform testi yok. |

---

## repo-v0.4.3 — 2026-11-08 — 10_STANDARTLAR (taslak v0.1; dalda, main'e alınmadı)

| Alan | Değer |
|---|---|
| Ne eklendi? | `10_STANDARTLAR/` (README = anayasa ve öncelik sırası; `KALIPLAR.md` K1-K6; `PROMPTLAR.md` P1-P7). Mevcut şablonlara (HANDOVER, CHANGE, INFO_GAP, 08_RESEARCH, CHAT_PROTOCOL) kopyalamadan bağlantı verir. `AI_START.md` ve `README.md` haritasına satır. |
| Etkilenen Baserow | Yok (SYS-009'a işlenmedi). |
| Kullanıcı onayı | İstek: 2026-11-08 09:18. Taslak içeriği ve `main`'e alma: bekliyor. |
| Bilinen eksik | Kalıpların AI'lar tarafından uygulandığı canlı sınanmadı; platform talimatı bu klasörü henüz okutmuyor; teknik zorlama yok. |

---

## repo-v0.4.2 — 2026-11-08 — CHAT menü kodları M1-M5 (dalda, main'e alınmadı)

| Alan | Değer |
|---|---|
| Ne değişti? | `CHAT_PROTOCOL.md`: açılış raporundaki KOMUTLAR bloğu M1-M5 menü kodlarıyla (kod = onaylı 5 komutun kısa adı, yeni komut değil); menü kuralları; Rapor Satırı/Sıradaki Adım "yok" notu düzeltildi (alanlar CHG-SYS-016 ile eklendi). |
| Etkilenen Baserow | Yok. |
| Kullanıcı onayı | Menü isteği: 2026-11-08 09:15. `main`'e alma: bekliyor. |
| Test | `handover_check` aşağıda. Canlı platform testi yapılmadı (TASK-CHAT-002). |

---

## repo-v0.4.0 — 2026-11-07 — CHAT sistemi Git tarafı (TASK-CHAT-001)

| Alan | Değer |
|---|---|
| Ne vardı? | Baserow'da CHAT-001/002/003 (claude.ai'deki Claude kurdu, `CHG-SYS-014`, `DEC-SYS-004`); Git şema envanteri 41 tablo diyordu, CHAT tanımı Git'te yoktu; `REQUEST_BOARD.md` (SYS-012/013 önerisi) CHAT ile çelişiyordu. |
| Ne eklendi? | `05_AI_PROTOCOLS/CHAT_PROTOCOL.md` (**taslak v0.3**: 5 komut, aktif konu/bölüm/kayıt noktası, yeni konu, konu filtresi, yaşam döngüsü ve Git arşivi); `tools/archive_chat.py` + `09_CHAT_ARCHIVE/`; `handover_check.py` CHAT kontrolleri (şema, arşiv tutarlılığı); `tools/inbox_diff.py` (gelen kutusu paketini depodakiyle karşılaştırır, yazmaz); `CHAT_PROTOCOL.md` bölüm 1b (`#chatrapor` sabit çıktı biçimi); `PLATFORM_SETUP.md` bölüm 2b (CHAT için yapıştırılacak metin); `build_schema_docs.py --base` (tüm şemayı yeniden dökmeden tablo ekleme) ve CHAT için `META`/grup 08. |
| Ne değişti? | Şema belgeleri 41 → **44 tablo, 881 alan, 223 ilişki** (`INVENTORY.json`, XRAY, TABLES, RELATION_MAP, FORMULAS, FIELD_DICTIONARY, SCHEMA_VERSION `e5a46f04b5d5`, yeni anlık görüntü, `SCHEMA_DIFFS.md`: 3 tablo eklendi). `REQUEST_BOARD.md` geçersiz işaretlendi. `AI_START`, `PLATFORM_SETUP`, `SYSTEM_TREE`, `README`, `CURRENT_STATE` eşitlendi. |
| Etkilenen Baserow | Git sürümü Baserow'a yazmadı. Ayrıca **kullanıcı** Baserow arayüzünden SYS-010, SYS-011, CHAT-001/002/003 tablolarına sistem zaman alanları ekledi (`created_on`, `last_modified`; sunucu saatiyle dolar, AI yazamaz). Claude canlı şemayı okuyarak doğruladı, şema belgeleri yenilendi (44 tablo, **891 alan**, hash `148555a4be34`); SYS-010'daki alan adları İngilizce (`Created on`, `Last modified`), diğerlerinde Türkçe. SYS-004 `CHG-SYS-015`. |
| Kullanıcı onayı | Evet — 2026-11-07 15:08 "yapman gerekenleri yap, izin veriyorum" (Git tarafı; dalda). `main`'e birleştirme ve SYS-009 v1.6 işleme **onaylanmadı**. |
| Test | `archive_chat.py` ayrı kopyada: açık konu reddi, Bitti konu arşivi, tekrar (aynı içerik), farklı içerikle üzerine yazmayı reddetme, `verify` tam/eksik, TASLAK arşivin `verify` ile reddi denendi. `handover_check`: 0 hata, 0 uyarı. Gerçek CHAT satırı arşivlenmedi, Baserow'dan silme yapılmadı. |
| Bilinen eksikler | Komutlar başka AI platformlarında canlı sınanmadı (TASK-CHAT-002); platform talimatı konmadı; SYS-009'a işlenmedi; "Claude Cevabı" tek kolon (birden çok Claude çakışabilir); 500 satır eşiği öneri. |

---

## repo-v0.4.1 — 2026-11-07 — CHAT-001'e Rapor Satırı ve Sıradaki Adım; main'e birleştirme

| Alan | Değer |
|---|---|
| Ne değişti? | Baserow CHAT-001'e iki alan eklendi: `Rapor Satırı` (text), `Sıradaki Adım` (long_text); KONU-001 için ilk değerler yazıldı ve geri okundu. Şema 44 tablo, **893 alan** (`148555a4be34` → yeni hash, `SCHEMA_DIFFS.md`). `CHAT_PROTOCOL.md` açılış raporu ve YAPILACAK/YARIM KALAN/SENDEN BEKLENEN standardı. |
| Kullanıcı onayı | Evet — 2026-11-07 21:57 "maine al ve ekle" (iki iş: alanları ekleme ve `main`'e birleştirme). |
| Etkilenen Baserow | CHAT-001 şeması (+2 alan, Claude bağlayıcıyla oluşturdu), CHAT-001 ID 1 satırı (Açık Noktalar, Rapor Satırı, Sıradaki Adım, Son Konuşan AI, Son Güncelleme). SYS-004 `CHG-SYS-016`. |
| Yapılmadı | Platform talimatı konmadı (kullanıcı); komutlar başka platformda sınanmadı; SYS-009'a işlenmedi. |

---

## repo-v0.3.0 — 2026-11-07 — Gelen kutusu, araştırma havuzu, istek tahtası taslağı

| Alan | Değer |
|---|---|
| Ne eklendi? | `08_INBOX/`, `08_RESEARCH/` (README, TEMPLATE, INDEX), `05_AI_PROTOCOLS/REQUEST_BOARD.md` (**taslak**), `05_AI_PROTOCOLS/AI_SETUP.md`. `AI_START.md`, `SYSTEM_TREE.md`, `README.md` güncellendi. |
| Etkilenen Baserow | **Yok.** SYS-012 İstekler / SYS-013 İstek Notları tabloları yalnızca taslak; oluşturulmadı (kullanıcı onayı bekliyor). |
| Kullanıcı onayı | Evet — 2026-11-07 07:18 "başlayalım" (yalnızca depo tarafı, adım 1). |
| Yapılmadı | Baserow tabloları; uçtan uca deneme; ChatGPT/Perplexity kurulumları doğrulanmadı. |

---

## repo-v0.2.1 — 2026-11-07 — Git erişim kılavuzu, log arşiv kuralının kabulü, açık oturumların kapatılması

| Alan | Değer |
|---|---|
| Ne eklendi? | `05_AI_PROTOCOLS/GIT_ACCESS.md` (Claude Code'un depoya nasıl girdiği, diğer AI'ların okuma/yazma yolları, public/private önerisi; sır içermez). |
| Ne değişti? | `LOG_ARCHIVE_RULE.md` ve ilgili belgelerde "taslak" ibaresi kaldırıldı (kabul: DEC-SYS-003). `PLATFORM_SETUP.md`: yanlış "özel depo" ifadesi düzeltildi (depo public), eski sürüm örneği kaldırıldı. `AI_START.md`, `README.md`, `SYSTEM_TREE.md`, `CURRENT_STATE.md` eşitlendi. |
| Etkilenen Baserow | SYS-005'e `DEC-SYS-003` eklendi; SYS-010 ID 4–7 `Oturum Durumu` "Kapatıldı – kullanıcı onayıyla; iş TAMAMLANMADI" yapıldı; SYS-010'a bu oturumun kaydı eklendi. Şema değişmedi. |
| Kullanıcı onayı | Evet — 2026-11-07 06:51: "tüm kararlarda senin dediğini yapalım" (eşik rakamları Claude önerisidir, tek tek incelenmedi). |
| Yapılmadı | Depo private yapılmadı (okuyucu AI'ların erişim yolu kurulmadan yapılmamalı); Baserow'dan hiçbir satır silinmedi; gerçek 3.000 satır limiti doğrulanmadı. |

---

## repo-v0.2.0 — 2026-11-07 — Röntgen eklerinin eksiklerini kapatma; şema farkı, devir doğrulama, log arşiv kuralı, alan sözlüğü

| Alan | Değer |
|---|---|
| Ne vardı? | `repo-v0.1.0` üzerine, benden bağımsız oturumlarda "Add files via upload" ile eklenmiş dosyalar (kullanıcı beyanı: 8 commit, 31 dosya; bu oturumda yalnızca HEAD `661e220` ve dosya listesi doğrulandı): `XRAY_LEVEL0.md`, `IMPACT.md`, `DEPENDENCY_GRAPH.json`, `SCHEMA_VERSION.json`, `tools/build_xray.py`, `05_AI_PROTOCOLS/INFO_GAP_PROTOCOL.md`, `06_TASKS_AND_HANDOVER/BLOCKED_BY_MISSING_INFO.md`. Bu eklerin CHANGELOG kaydı yoktu. |
| Ne eklendi? | `tools/schema_diff.py` + `02_DATABASE_SCHEMA/history/` (şema anlık görüntüleri) + `04_CHANGE_HISTORY/SCHEMA_DIFFS.md`; `tools/handover_check.py` + `.claude/skills/cin-exim-handover-check/`; `05_AI_PROTOCOLS/LOG_ARCHIVE_RULE.md` (v0.2.0'da taslak; v0.2.1'de kabul edildi) + `tools/archive_log.py` + `06_TASKS_AND_HANDOVER/LOG_ARCHIVE/`; `tools/build_field_dictionary.py` + `02_DATABASE_SCHEMA/FIELD_DICTIONARY.md` + `FIELD_MEANINGS.json`; `.gitignore`. |
| Ne değişti? | **`XRAY_LEVEL0.md` tablosu bozuktu: 48 satırın 12'sinde sütun sayısı yanlıştı** (SYS tablolarının adı `SYS-001 \| Sistem Ana İndeksi` gibi `\|` içerir; komşu listelerinde de geçer). `tools/build_xray.py` artık tüm hücreleri kaçırır (`esc`), röntgen yeniden üretildi (48/48 satır sağlam; şema özeti değişmedi `a8068f47e2bc`). `build_xray.py --prev` kendi eksik `diff()` kodunu bırakıp `schema_diff.py`'ye devreder. `AI_START.md` yeni belge ve araçlara yol gösterir (bölüm 1, 2, 3, 4, 5, 7), sürüm numarası artık yazılmaz. `cin-exim-schema-refresh` skill'i röntgen, fark ve sözlük aşamalarını anlatır (önceden yalnızca `build_schema_docs.py` vardı; şema yenilenince röntgen dosyaları eski kalıyordu). `CLAUDE.md`, `SYSTEM_TREE.md`, `PROTOCOL_MIRROR.md`, `CURRENT_STATE.md` (SYS-009 sürümü 1.5, SYS-010 kayıt sayısı 8) güncellendi. |
| Ne kaldırıldı? | `build_xray.py` içindeki eski `diff()` fonksiyonu (yalnızca tür/formül farkı görüyor, ilişki hedefi ve seçenek listesi değişikliğini görmüyordu). Başka bir şey yok. |
| Neden? | Kullanıcının, başka bir AI'nın yazdığı kontrol listesini doğrulatıp eksikleri düzelttirmesi (2026-11-06 18:54 "bunların çözümlerini bul düzelt"; 2026-11-07 00:20 "kaldığın yerden devam et"). |
| Etkilenen Baserow tabloları / formülleri / ilişkileri | **Yalnızca SYS-009 ID 1, `Girişte Zorunlu Adımlar` alanı:** "1) SYS-009 v1.4'ü oku." → "1) SYS-009'u oku (güncel sürüm bu kaydın Protokol Sürümü alanındadır)."; diğer 11 alan aynen kaldı (canlı yeniden okunarak doğrulandı). Şema, ilişki, formül, görünüm değişmedi. **SYS-010 ID 4–7 ("Devam ediyor") değiştirilmedi:** kapatma kararı yalnızca kullanıcıdadır. |
| Kim yaptı | Claude (Anthropic, Sonnet 5.5) — Claude Code oturumu |
| Kullanıcı onayı | Evet — yukarıdaki iki mesaj (2026-11-06 18:54, 2026-11-07 00:20 +03:00). SYS-009 alanı düzeltmesi kullanıcının listesindeki madde 5'tir; kullanıcı "düzelt" dedi. |
| Test | `schema_diff.py`: sentetik şema (formül değişti, seçenek eklendi/kaldırıldı, alan adı değişti, alan silindi, tablo eklendi) ayrı bir kopyada çalıştırıldı, 5 değişikliğin hepsi ve olası formül etkisi görüldü; ilk çalıştırma, tekrar çalıştırma ("değişmedi"), eski tarihli envanteri reddetme (çıkış kodu 3) ve `build_xray.py --prev` yönlendirmesi denendi. `archive_log.py`: arşivleme, aynı içerikte tekrar, farklı içerikte reddetme, "Devam ediyor" oturumu reddetme, kapsam dışı tablo reddetme, `verify` tam/eksik denendi (ayrı kopyada, gerçek SYS-011 satırıyla). `handover_check.py` depoya karşı çalıştırıldı. Tablo sütun sayısı XRAY, IMPACT ve FIELD_DICTIONARY'de doğrulandı (0 bozuk). Canlı Baserow ile: SYS-009 yazma sonrası yeniden okundu. **Yapılmadı:** `LOG_ARCHIVE_RULE.md` gerçek Baserow satırı silinerek denenmedi (silme yapılmadı); platform testleri (T-01/T-02) yapılmadı. |
| GitHub commit / PR | Bu sürümün commit'i (dal `ai/claude/repo-v0.2.0`, `main`'e birleştirme kullanıcı onayıyla) |
| Baserow'da uygulandı mı? | Yalnızca SYS-009 ID 1 tek alan düzeltmesi (yukarıda). |
| SYS kaydı | **Yazılmadı** — bu oturum için SYS-010 kaydı açmak üzere SYS yazma izni ayrıca alınmadı (SYS-009). SYS-004'e de yazılmadı (yapısal değişiklik değil, metin düzeltmesi). |
| Bilinen eksikler | `LOG_ARCHIVE_RULE.md` eşikleri öneridir, kullanıcı onayı bekler; KI-16 (3.000 satır limiti) bağımsız doğrulanmadı. `FIELD_DICTIONARY.md`'de 102 ortak alanın yalnızca 1'inin anlamı kaynaklı olarak yazılabildi (kalanı `Bilinmiyor / Doğrulanmadı`; kullanıcıdan tek listede sorulmalı). SYS-009 `Çalışma Sırasında Kayıt Kuralları` alanı "HAFİF KAYIT v1.4." etiketiyle başlıyor (kasten bırakıldı). Etki analizi regex tabanlıdır, kaçırma olabilir. |

---

## repo-v0.1.0 — 2026-11-06 — Git teknik hafızasının ilk kurulumu

| Alan | Değer |
|---|---|
| Ne vardı? | Yalnızca `README.md` (iki satır açıklama). Tek commit: `Initial commit`. |
| Ne eklendi? | `AI_START.md`, `CLAUDE.md`, `01_SYSTEM_TREE/` (ağaç + modül haritası), `02_DATABASE_SCHEMA/` (41 tablo: envanter, kartlar, ilişki haritası, formüller), `03_BUSINESS_RULES/`, `04_CHANGE_HISTORY/`, `05_AI_PROTOCOLS/`, `06_TASKS_AND_HANDOVER/`, `07_TESTS_AND_RELEASES/`, `tools/build_schema_docs.py`, `.claude/skills/cin-exim*` |
| Ne değişti? | `README.md` genişletildi (ilk iki satır korundu). |
| Ne kaldırıldı? | Hiçbir şey. |
| Neden? | AI değiştiğinde sistemin hafızasının, kurallarının ve devir bilgisinin kaybolmaması; yeni AI'nın işi kaldığı yerden sürdürebilmesi (kullanıcı isteği, 2026-11-06). |
| Etkilenen Baserow tabloları / formüller / ilişkiler | **Yok.** Baserow'da hiçbir kayıt, alan, ilişki, formül veya görünüm değiştirilmedi; yalnızca salt okunur okuma yapıldı. |
| Kim yaptı | Claude (Anthropic, Sonnet 5.5) — Claude Code oturumu |
| Kullanıcı onayı | Evet — kullanıcı "sen hazırla yap" dedi (2026-11-06, 08:55 +03:00). Depoya bağlanma ve yazma izni kullanıcı tarafından verildi. |
| Test | `tools/build_schema_docs.py` canlı şema dökümüyle çalıştırıldı: 41 tablo, 845 alan, 219 ilişki alanı, 91 formül üretildi; tüm tablolar için amaç/grup tanımlı. `RELATION_MAP.md` içindeki 4 Mermaid diyagramı `mmdc` ile render edildi (hepsi başarılı). Markdown bağlantıları ve dosya yolu atıfları betikle kontrol edildi (kırık yok). Platform testleri (T-01/T-02) yapılmadı. |
| GitHub commit / PR | Bu sürümün commit'i (ilk kurulum, doğrudan `main`) |
| Baserow'da uygulandı mı? | Uygulanacak bir şey yok (yalnızca Git değişikliği) |
| SYS kaydı | **Yazılmadı** — SYS yazma izni bu oturumda ayrıca alınmadı (SYS-009). Önerilen SYS-010 kaydı için `06_TASKS_AND_HANDOVER/CURRENT_STATE.md` sonuna bak. |
| Bilinen eksikler | Satır sayıları ve satır verisi şema belgelerinde yoktur. İş kuralları yalnızca şema/SYS kanıtı olanlarla sınırlıdır. SYS ↔ Git bağı için SYS-002/004'te `Git Referansı` alanı yoktur (öneri: `SYS_GIT_LINKING.md`). |
