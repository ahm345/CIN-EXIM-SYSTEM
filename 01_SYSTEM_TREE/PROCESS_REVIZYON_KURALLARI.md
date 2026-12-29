# Süreç Mimarisi Revizyon Kuralları (MR-1 … MR-16)

Durum: **ONAYLI (29.12.2026, SYS-005 DEC-SYS-040).** İki daraltma, aşağıdaki metne göre önceliklidir: **MR-8** yalnız SYS-009 Kademe B ve C işlerinde zorunlu; **MR-10** test kaydı yalnız hesap, para ve otomasyon kurallarında zorunlu. Kurallar SYS-009'a kopyalanmaz. Dosyadaki "çalışma dalında" ve "onay bekliyor" ifadeleri 12.12 tarihlidir. Hazırlayan: Claude (CLAUDE-20261212-001, SYS-010 ID 75), 12.12.2026. Görev: SYS-008 TASK-PROC-002 (ID 98).
Bu dosya SYS-009'un yerine geçmez. **SYS-009 (R1–R13, canlı v2.0) ve SYS-005 DEC-SYS-039 (10 ilke) geçerlidir ve burada tekrar edilmez.** Burada yalnız onlarda olmayan, *mimari belge üretimi ve revizyonu* için eksik kurallar yazılıdır. Çelişki olursa SYS-009 geçerlidir; çelişkiyi karar listesine yaz (MR-5).

## Neden bu kurallar var (11–12.12.2026'da gerçekleşen somut sorunlar)
| Sorun | Kanıt | İlgili kural |
|---|---|---|
| İ3–İ7 "Bitti" yazıldı ama belgeler Git'te yoktu; yalnız sohbet çıktısındaydı | SYS-008 ID 98 "Git'te DEĞİL"; ChatGPT denetimi (Git 749a796) aynı sonuca vardı; İ3–İ7 dosyaları 12.12'de Git'e alındı (2dce00a) | MR-1 |
| Aynı canlı sayı iki farklı yazıldı (55 / 56 tablo) | SYS-010 ID 72 (56), ID 74 (55); 12.12 canlı sayım 55 | MR-4 |
| Bir oturum "SYS-008 ID 98'e eklendi" yazdı, eklenmemişti | SYS-010 ID 73 itirafı; 12.12'de ID 72 düzeltme ekiyle düzeltildi | MR-4, MR-11 |
| Aynı karar sorusu birden çok belgede ayrı numaralarla dağınık (S1–S11, İ3-K1–K8, v4.2 §8) | İ8 ana belge §4 tek listeye topladı | MR-5 |
| Oturum "Devam ediyor" kalmış (ID 56, 58, 59, 69; ID 71 12.12'de devralındı, bkz. ana belge §6) | SYS-010 canlı okuma | MR-13 |
| İki masa başı pilot "gerçek test" gibi anlaşılabilir | İ4/İ5 başlıkları "TEST EDİLMEDİ" | MR-2, MR-3 |

## Kurallar

**MR-1 Dosya yoksa iş bitmedi.** Bir mimari işi (İ1–İ8 gibi) yalnızca şu üçü varsa "Bitti" yazılır: (a) Git çalışma dalında dosya, (b) commit kodu, (c) SYS-008 görevinde dosya yolu + commit. Sohbet YZ'si Git'e yazamıyorsa iş "Yazıldı, Git bekliyor" olur; belge tam metin olarak kullanıcıya dosya halinde verilir ve SYS-010'a "KALAN İŞ [Git yazma]" yazılır (R13 biçimi). Tam metin sohbette kalıp yalnız özet Baserow'a yazılıyorsa özet asıl belge gibi sunulmaz.

**MR-2 Durum etiketi zorunlu.** Mimari belgedeki her önemli cümle şu etiketlerden birini taşır (açık değilse bölüm başında yazılır): MEVCUT (canlıda var), HEDEF (tasarım), ÖNERİ (yapay zekâ önerisi), ONAY BEKLİYOR, ONAYLI (kullanıcı kararı + SYS-005 kodu), UYGULANDI (CHG-SYS kaydı), TEST EDİLDİ (çalıştırılmış test + SYS-006 kaydı). Etiketsiz cümle ÖNERİ sayılır.

**MR-3 Kanıt seviyesi.** K0 = beyan (başka YZ, dış belge, hatıra). K1 = canlı okuma (tarih + yöntem yazılı). K2 = Git commit'inde dosya. K3 = çalıştırılmış test (girdi, beklenen, gerçek sonuç, SYS-006). "Test edildi" yalnız K3 ile yazılır; masa başı simülasyon K1 + akıl yürütmedir, test değildir. K0 bilgi canlıyla doğrulanmadan karar veya kural temeli yapılmaz.

**MR-4 Sayı ve "yaptım" cümlesi doğrulanır.** Bir sayı yazılırken tarih ve nasıl sayıldığı yazılır (ör. "12.12.2026 list_tables, 55"). Başkasının sayısı, kendin yeniden saymadan tekrarlanmaz. "X kaydına ekledim" cümlesi yalnız yazmadan sonra kaydı yeniden okuyup eklenen metni gördükten sonra yazılır; okunamadıysa "yazma denendi, doğrulanamadı" yazılır.

**MR-5 Tek karar listesi; karar kilidi.** Kullanıcıya sorulacak her soru yalnız `PROCESS_ARCHITECTURE_v1_1_ANA_BELGE.md` §4'teki listede yaşar (tek numara, tek sıra). Yeni soru oraya eklenir, başka belgede yeni numara açılmaz. YZ bir soruyu cevaplanmış gibi uygulayamaz; kullanıcı cevap verince aynı oturumda (1) SYS-005'e karar, (2) listede durum, (3) etkilenen belge güncellenir. Cevapsız karara bağlı iş "karar bekliyor" olarak durur, varsayılanla ilerlenmez (teknik varsayılanlar §4-B hariç değil: onlar da "onay/değiştir" bekler).

**MR-6 Belge hiyerarşisi ve değişmezlik.** Okuma sırası: SYS-009 → DEC-SYS-039 → ana belge → İ belgeleri. İ1–İ7 belgeleri tarihsel çıktıdır, silinmez, üzerine yazılmaz; düzeltme belgenin sonuna imzalı ek olarak yazılır (`[GG.AA.YYYY KOD, SYS-010 ID n]`). Ana belge ile bir İ belgesi çelişirse, çelişki karar listesine yazılır; hangisinin geçerli olduğuna ana belge değil kullanıcı karar verir.

**MR-7 İkiz önleme (yeni ad önermeden önce ara).** Yeni tablo, alan, kod, kural numarası, belge adı önermeden önce: canlı şemada ve İ1 eşleme tablosunda aynı anlamlı bir karşılık aranır; bulunan yazılır. Arama yapılmadıysa öneri "ikiz riski kontrol edilmedi" notuyla çıkar.

**MR-8 Yapısal öneri şablonu.** Tablo/alan/ilişki/formül önerisi şu başlıkları doldurmadan ÖNERİ bile sayılmaz: asıl kaynak (tek yer), mevcut karşılık, bağımlı formül/ilişki, eski veriyi taşıma yöntemi, geri alma, SYS-009 risk kademesi (A/B/C), kabul testi (BT kodu), kullanıcı kararına bağı.

**MR-9 Sürümleme ve geri alma.** Mimari belge sürümü dosya adı ve başlıkta durur. Süreç kalıbı sürümleri Taslak → Yayında → Emekli akışını izler (SM-02); yayında olan satır değiştirilmez, yeni sürüm açılır. Her yapısal uygulama için önce eski durumun tam metni SYS-004'e yazılır (SYS-009 kademeleri geçerli).

**MR-10 Tekrarlanabilir test.** Her kural en az bir testle eşlenir (BT kodu). Test kaydı: girdi durumu, beklenen sonuç, gerçek sonuç, tarih, kim çalıştırdı. Beklenen değer, kuralı yazan YZ'nin kafasından değil kural metninden çıkar; hesaplı beklenen değerlerde (ilerleme %, DSCR gibi) hesap yazılır.

**MR-11 Devralınan kaydı doğrula, yanlışı silmeden düzelt.** Başka YZ'nin (veya önceki oturumun) yazdığı bir sayı/iddia, üzerine kural kurulmadan önce canlıyla doğrulanır. Yanlış bulunursa metin silinmez; aynı alanın sonuna `DÜZELTME [tarih kod, SYS-010 ID n]` eklenir ve neyin neyle değiştiği yazılır. Doğrulanamayan iddia "doğrulanamadı" diye etiketlenir, doğru kabul edilmez.

**MR-12 Bağımsız kabul (soğuk başlangıç).** Mimari paket ancak, işi hiç görmemiş başka bir YZ yalnızca SYS-009 + DEC-SYS-039 + ana belge + bu dosya + kanıt matrisiyle şu soruları aynı doğrulukla yanıtlayınca kabul edilir: (1) şu an neredeyiz, (2) sıradaki iş ne, (3) hangi kararlar bekliyor, (4) neye dokunulamaz. Sonuç SYS-006'ya yazılır. Aynı YZ kendi işini kabul etmiş sayılmaz.

**MR-13 Dosya ve oturum çakışması.** Bir İ işi aynı anda tek oturumda yürür. Başlamadan: `Devam ediyor` oturumları ve dalın son commit'i okunur; taze (≤ birkaç saat) ve sahibi belli oturum varsa yazmadan durulur ve kullanıcıya sorulur. Git'e yazmadan önce `git fetch` + dalın uzak ucuyla hizalanma şarttır; başkasının commit'i üzerine yazılmaz. Başkasının `Devam ediyor` oturumu kullanıcı onayı olmadan kapatılmaz (R5); kapanış gerekçesi o satıra eklenir.

**MR-14 Gizlilik.** Git deposu herkese açıktır: gerçek ticari veri, kişisel veri, kimlik bilgisi, belge numarası dosyaya yazılmaz. Pilot belgeleri DEMO veri kullanır; DEMO ile gerçek veri aynı belgede etiketlenir.

**MR-15 Hukuk/mevzuat iddiası.** Mevzuat, gümrük veya vergi kuralı, uzman/resmî kaynak teyidi olmadan süreç kuralı olmaz. Web'den bulunan kural "dış koşul, doğrulanmadı" etiketiyle yazılır (kaynak URL + tarih). Örnek: Kazakistan buğday ithalat kısıtı (İ4).

**MR-16 Kapatma ölçütü (TASK-PROC-002).** Görev yalnız şunlar tamamsa kapanır: İ1–İ8 dosyaları dalda ve commit'li; ana belge karar listesi kullanıcıya sunulmuş; bu kurallar kullanıcı tarafından onaylanmış veya reddedilmiş; kanıt matrisi güncel; MR-12 bağımsız kabul geçmiş; açık oturum satırları (ID 56, 58, 59, 69) ve ID 71'in devralınması kullanıcı onayıyla uzlaştırılmış. Bunlardan biri eksikse görev "Açık" kalır ve eksik madde Test Sonucu'na yazılır.

## SYS-009'a taşıma önerisi (onay bekliyor, ben değiştirmedim)
Bu kuralların hepsi mimari işine özeldir; tümünü SYS-009'a eklemek protokolü şişirir. Önerilen: SYS-009'a yalnız tek satırlık bir işaretçi ("Süreç/proje mimarisi işlerinde `01_SYSTEM_TREE/PROCESS_REVIZYON_KURALLARI.md` zorunlu okunur") ve MR-1, MR-4, MR-11 (üç genel kural) eklensin. Bu bir protokol değişikliğidir; SYS-009 yazma izni kullanıcıdadır.

## Görünürlük (her YZ'nin bunu bulması)
Bu dosya Git'te çalışma dalındadır, main'de değildir. Bulunurluk için: SYS-008 ID 98 `Bağımlılıklar` ve `Test Sonucu` alanındaki "ÖNCE OKU" notu + SYS-010 ID 75 `Sonraki AI İçin Talimat`. Git'e erişemeyen sohbet YZ'si için yukarıdaki MR-1…MR-16 başlık özeti SYS-010 ID 75'te de vardır.
