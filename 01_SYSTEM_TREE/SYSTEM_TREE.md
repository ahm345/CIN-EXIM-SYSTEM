# CIN EXIM — Ana Sistem Ağacı

> **Harita tarihi: 28.12.2026.** Bunu okuduktan sonra Baserow `SYS-004` ve `SYS-010`'da bu tarihten **sonraki** kayıtları da oku; çelişkide canlı Baserow geçerlidir.
> Yapıyı değiştiren AI: `SYS-004`'e yaz; haritayı güncelleyemiyorsan `SYS-008`'e "harita güncellenecek" görevi aç (yazma izni kurallarıyla).
> Ayrıntı: `02_DATABASE_SCHEMA/` → `XRAY_LEVEL0.md` (tablolar), `TABLES.md` (alanlar), `RELATION_MAP.md`, `FORMULAS.md`, `IMPACT.md` (etki).

Bu belge bilgisayardaki klasör ağacı değil, **bütün sistemin çalışma haritasıdır**. AI'ya "nerede ne var, neyi nasıl kullanacağım" sorusunun cevabını verir. MCP veya bağlantı erişim sağlar; bu ağaç ise neyi nasıl kullanacağını öğretir.

Tablo sayıları, alan sayıları ve ilişkiler `02_DATABASE_SCHEMA/INVENTORY.json` içinden gelir (canlı Baserow şeması; güncel tarih ve sayılar `02_DATABASE_SCHEMA/SCHEMA_VERSION.json` içindedir, bu ağaçta yazılı sayılar elle yazılmıştır ve eski olabilir). Burada elle yazılan her şey **tanımlayıcıdır**; çelişki olursa canlı şema geçerlidir.

```
CIN EXIM
│
├── 01 – İş Veritabanı (Baserow `baserow`, ID 263856)         55 tablo: 23 operasyonel + 5 süreç motoru + 6 senaryo + 21 SYS/CHAT/KNW (28.12.2026)
│   ├── İş çekirdeği ........ Firmalar · Projeler · Ekipman Lotları · İmalat ve Tedarik · Makineler
│   │                         · Tahsisler · Sözleşmeler · Hizmet Kayıtları · Bakım ve Yedek Parça · Sigortalar
│   ├── Finansman ........... Krediler · Teminatlar · Geri Ödeme Planı · Kira ve Tahsilat Planı
│   │                         · Gelir Gider Dengesi · Giderler ve Vergiler · Kur Takibi
│   ├── Lojistik / gümrük ... Sevkiyatlar · Gümrük İşlemleri · Muafiyetler ve Teşvikler
│   ├── Belge ve süreç ...... Belgeler · Süreç Adımları · Yazışmalar
│   ├── Süreç motoru ........ Proje Türleri · Süreç Kalıpları · Süreç Düğümleri · Proje Tarafları · Proje Dalları
│   └── Senaryo motoru ...... Senaryolar · Senaryo Finansman Dilimleri · Senaryo Ödeme Planı
│                             · Senaryo Varsayımları · Senaryo Değerlendirme · Senaryo Gelir Gider Akışı
│
├── 02 – SYS Yönetim Sistemi (Baserow içinde, 11 tablo) + CHAT-001/002/003 (konu ve sohbet hafızası, 3 tablo; 05_AI_PROTOCOLS/CHAT_PROTOCOL.md) + KNW-001..007 (bilgi grafı ve kaynak hafızası, 7 tablo); toplam canlı tablo sayısı için SCHEMA_VERSION.json
│   ├── SYS-001 Ana indeks          ├── SYS-007 Geri yükleme / klonlama
│   ├── SYS-002 Sürüm kayıtları     ├── SYS-008 Görev ve geliştirme takibi
│   ├── SYS-003 Yedek paketleri     ├── SYS-009 AI işletim protokolü  ← protokolün TEK KAYNAĞI
│   ├── SYS-004 Değişiklik günlüğü  ├── SYS-010 AI oturum ve devir kayıtları
│   ├── SYS-005 Karar kayıtları     └── SYS-011 AI çalışma ve olay günlüğü
│   └── SYS-006 Denetim ve testler
│   (eski referans "Table" 620460 canlıda artık yok; bkz. KNOWN_ISSUES KI-20)
│
├── 03 – AI Analiz ve Geliştirme (bu depo + AI)
│   ├── Tablo analizi · veri kontrolü · formül denetimi · geliştirme önerisi · test
│   └── Girdi: bu depo (`02_DATABASE_SCHEMA/`) + canlı Baserow (salt okunur)
│
├── 04 – İş ve Finans Motoru (Baserow içinde, formüllerle)
│   └── Maliyet · vergi · finansman · nakit akışı · karlılık · risk · senaryolar
│       (Projeler, Krediler, Gümrük İşlemleri, Kira ve Tahsilat Planı, Gelir Gider Dengesi, Senaryo * tabloları)
│
└── 05 – Teknik Altyapı
    ├── GitHub (bu depo) ...... şema envanteri, kurallar, protokoller, sürüm geçmişi, devir şablonları
    ├── Baserow API / MCP ..... AI'ların Baserow'a erişim arayüzü
    ├── Yedek ve geri yükleme . Drive SURECYONETIM › 03_YEDEK; güncel yedek ve durum için CURRENT_STATE.md (yedek her yapısal işten önce yenilenir)
    └── Otomasyon / raporlama . Apps Script HENÜZ KURULMADI (karar bekliyor); tools/sync_check.py elle çalışan kontrol aracıdır
```

## Süreç motoru bağlantıları (canlı şemadan, 28.12.2026)

- Proje Türleri → Projeler, Süreç Kalıpları
- Süreç Kalıpları → Proje Türü, Önceki Adım, Süreç Düğümü (düğümler alt düğüm alır)
- Proje Tarafları → Proje, Firma
- Proje Dalları → Proje
- Süreç Adımları → Proje, Kalıp Satırı, Proje Dalı, Sorumlu Taraf, Sorumlu Firma, Makine, Tahsis, Sözleşme, Kanıt Belgesi

Alan ayrıntısı: `02_DATABASE_SCHEMA/TABLES.md`.

## Süreç mimarisi (tasarım; çoğu henüz uygulanmadı)

Süreç veya proje mimarisi işinde: SYS-005 `DEC-SYS-039` (ilkeler) → `01_SYSTEM_TREE/PROCESS_ARCHITECTURE_v1_1_ANA_BELGE.md` (bekleyen kararlar §4) → `01_SYSTEM_TREE/PROCESS_REVIZYON_KURALLARI.md` (onaylı, `DEC-SYS-040`).

Saha, dil, CRM, finans, komisyon ve dosya gereksinimleri (taslak, onaysız): `01_SYSTEM_TREE/SAHA_DIL_CRM_KOMISYON_GEREKSINIMLERI.md`

## Henüz olmayanlar (öneri; onaysız kurma, ikizini yaratma)

- Grup firması işareti ve ödeyen/alan bazlı tek finansal hareket tablosu (grup kârı için)
- Vergi oranları tablosu, gümrükte vergi erteleme alanları
- Otomasyon (Apps Script)

## Bu depo ağacı

```
CIN-EXIM-SYSTEM/
├── README.md                      genel tanıtım
├── AI_START.md                    yeni AI için başlangıç  ← önce bunu oku
├── CLAUDE.md                      Claude Code için kısa talimat
├── 01_SYSTEM_TREE/                bu ağaç + MODULES.md (modül → tablo)
├── 02_DATABASE_SCHEMA/            INVENTORY.json · TABLES.md · RELATION_MAP.md · FORMULAS.md (otomatik)
│                                  XRAY_LEVEL0.md · IMPACT.md · DEPENDENCY_GRAPH.json · SCHEMA_VERSION.json (röntgen, otomatik)
│                                  FIELD_DICTIONARY.md · FIELD_MEANINGS.json (alan sözlüğü) · history/ (şema anlık görüntüleri)
├── 03_BUSINESS_RULES/             iş kuralları
├── 04_CHANGE_HISTORY/             CHANGELOG.md · CHANGE_TEMPLATE.md · SCHEMA_DIFFS.md (otomatik şema farkı)
├── 05_AI_PROTOCOLS/               SOURCE_OF_TRUTH (tek kaynak kuralı) · PROTOCOL_MIRROR · INFO_GAP_PROTOCOL · LOG_ARCHIVE_RULE · GIT_ACCESS · CHAT_PROTOCOL · REQUEST_BOARD (geçersiz) · AI_SETUP · SYS_GIT_LINKING · FEATURE_REQUEST_WORKFLOW · PLATFORM_SETUP
├── 06_TASKS_AND_HANDOVER/         CURRENT_STATE.md · HANDOVER_TEMPLATE.md · BLOCKED_BY_MISSING_INFO.md · LOG_ARCHIVE/
├── 07_TESTS_AND_RELEASES/         KNOWN_ISSUES · TEST_CHECKLISTS · RELEASES
├── 08_INBOX/ · 08_RESEARCH/       yazamayan AI çıktıları · ortak web araştırma havuzu (INDEX.md)
├── 09_CHAT_ARCHIVE/               biten CHAT konularının arşivi (archive_chat.py)
├── tools/                         build_schema_docs · build_xray · schema_diff · build_field_dictionary · handover_check · live_schema_check · sync_check · archive_log · archive_chat · inbox_diff
└── .claude/skills/                cin-exim · cin-exim-schema-refresh · cin-exim-handover-check
```

## Kim neyi tutar

| Bilgi | Yer | Not |
|---|---|---|
| Canlı iş verisi (satırlar) | Baserow operasyonel tablolar | Git'e konmaz |
| Görev, karar, denetim, oturum/devir | Baserow SYS-008 / 005 / 006 / 010 | İş ve süreç kaydı |
| Protokol | Baserow SYS-009 (tek kaynak) | Git'te yansıması var |
| Şema yapısı, ilişki haritası, formül metinleri | Git `02_DATABASE_SCHEMA/` | Canlı şemadan üretilir |
| İş kuralları ve gerekçeleri | Git `03_BUSINESS_RULES/` | Karar durumu ayrı işaretlenir |
| Teknik değişiklik geçmişi | Git commit'leri + `04_CHANGE_HISTORY/` | SYS-004 ile çapraz referans |

Bir bilgiyi iki yere kopyalama; birini kaynak yap, diğerinden referans ver.
