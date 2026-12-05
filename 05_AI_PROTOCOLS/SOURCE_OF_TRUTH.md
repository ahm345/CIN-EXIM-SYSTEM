# Tek Kaynak Kuralı (Source of Truth)

> Kullanıcı kararı 04.12.2026 (SYS-005 kaydı ile birlikte): "Her bilgi türünün tek kaynağı olsun; diğer yerler ya sadece işaretçi ya da kaynaktan üretilmiş kopya olsun; hiçbiri elle yazılmasın." Bu dosya kuralın Git'teki açıklamasıdır; protokol düzeyinde geçerli olan SYS-009'dur (çelişkide SYS-009).

## Kural
1. Her bilgi türünün **tek kaynağı** vardır (aşağıdaki tablo).
2. Başka yerdeki karşılığı yalnızca **işaretçi** (kaynağın yolu/linki) veya **üretilmiş kopya** olabilir.
3. Üretilmiş kopya elle düzenlenmez; araçla (veya sonraki aşamada Apps Script ile) üretilir ve başında şu üç bilgiyi taşır: **kaynak, üretim anı, parmak izi** (sürüm, commit kodu veya hash).
4. Elle yazılmış bir kopya bulunursa: kaynağa bakılır, kopya yeniden üretilir ya da işaretçiye çevrilir; kopyayı elle "düzeltmek" yapılmaz.
5. Yeni bir bilgi türü ortaya çıkarsa önce bu tabloya tek kaynağı yazılır.

## Bilgi türü → tek kaynak
| Bilgi türü | Tek kaynak | Diğer yerlerde |
|---|---|---|
| İş verisi (projeler, lotlar, sevkiyatlar, belgeler…) | Baserow operasyonel tablolar | Git/Drive'da kopya tutulmaz |
| Görevler, kararlar, değişiklikler, denetimler | Baserow SYS-008 / SYS-005 / SYS-004 / SYS-006 | Git'te yalnız özet ve işaretçi |
| AI işletim protokolü | Baserow SYS-009 | Git `PROTOCOL_MIRROR.md` ve Drive paketi: üretilmiş kopya, sürüm numarası başlıkta |
| Oturum ve devir durumu | Baserow SYS-010 (+ SYS-008) | Git `CURRENT_STATE.md`: tarihli anlık görüntü; Drive `KALDIGIMIZ_YER.md`: eski, yeni kayıt açılmaz |
| Şema (tablo, alan, ilişki, formül) | Canlı Baserow | Git `02_DATABASE_SCHEMA/`: araçla üretilir, elle düzenlenmez |
| Mimari (MASTER), araçlar, kod, kurallar | Git | Drive'da yalnız işaretçi/üretilmiş paket; Drive'daki MASTER v0.4 eski kopyadır |
| Dosyalar, evraklar, yedekler | Drive SURECYONETIM | Linki Baserow'da (KNW-004, Belgeler) |
| Bilgi grafı ve kaynak hafızası | Baserow KNW-001..007 | Git'te kopya yok |

## Ghost/spagetti önleme: kayıt kimliği
- Her kaydın kimliği **Kalıcı Kimlik (UUID)** alanıdır (canlıda 50/50 tabloda var). Senkron ve karşılaştırma UUID ile yapılır, satır numarası veya metin başlığıyla değil.
- **Zaman alanı durumu (04.12 envanterine göre):** "Oluşturulma Zamanı" / "Son Değişiklik Zamanı" alanları yalnızca 5 tabloda var (SYS-010, SYS-011, CHAT-001..003). Diğer 45 tabloda yok. 05.12 düzeltmesi (CLAUDE-20261204-001/002 bulguları, SYS-008 ID 82): Baserow 2 Aralık dışa aktarmasında her satırda yerleşik `created_on`/`updated_on` var (1252/1252), ama Baserow MCP satır çıktısında görünmez ve MCP `create_fields` bu alan türlerini oluşturamaz (denendi, reddedildi). Çözüm: kullanıcı Baserow arayüzünden `Oluşturulma Zamanı` / `Son Değişiklik Zamanı` alanlarını ekler (önce 16 tablo; Kademe A, yedek gerekmez, DEC-SYS-031); ardından tek CHG ve şema belgelerinin yenilenmesi. Sahte (elle yazılan) tarih alanı açılmaz. Görev: TASK-ZAMAN-001 (Bekliyor).

## Kademeli kontrol (gereksiz yük bindirmeden)
`tools/sync_check.py` Seviye 0 kontrolünü yapar; her oturum başında çalıştırılabilir.

| Seviye | Ne | Ne zaman |
|---|---|---|
| 0 | Ucuz parmak izi: tablo kimlik/ad kümesi, protokol sürümü, Git main kodu, yedek tarihi ve son yapısal değişiklik | Her oturum başı |
| 1 | Yalnız değişen grubu yeniden oku ve üret (tablo eklendi/silindiyse şema; protokol sürümü değiştiyse yansıma ve Drive paketi) | Seviye 0 fark verirse |
| 2 | Tam şema dökümü + `live_schema_check.py` (alan/formül dahil) | Yapısal işten önce, ayda bir, kullanıcı isterse |

Sınır: Seviye 0 tablo ekleme/silme/ad değişikliğini görür; **bir tablonun içindeki alan değişikliğini görmez** (bunun için Seviye 2 veya zaman alanları gerekir).
Aynı girdi aynı sonucu verir; araç tekrar çalıştırılınca zarar vermez. Araç yalnızca okur; `--update` yalnız `06_TASKS_AND_HANDOVER/SYNC_STATE.json` dosyasını yazar.
