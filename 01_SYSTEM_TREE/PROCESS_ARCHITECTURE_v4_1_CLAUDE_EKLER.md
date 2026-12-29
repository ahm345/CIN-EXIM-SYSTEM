# Süreç Mimarisi v4.1: GPT v4 taslağına Claude incelemesi ve ekleri

Tarih: 10.12.2026. Hazırlayan: Claude (SYS-010 ID 56, CLAUDE-20261208-005).
Durum: TASLAK. Hiçbir Baserow süreç kaydı/alanı/tablosu değiştirilmedi. Kullanıcı kararı yerine geçmez.
Temel belge: `ai/gpt/surec-mimari-v4-20261210` dalı, `01_SYSTEM_TREE/PROCESS_ARCHITECTURE_DESIGN_v4_DRAFT.md`, commit `0121ab6de83c31db3fa86f45d945112a9aecd943` (GPT-20261210-001, SYS-010 ID 59). Bu belge onun yerine değil, YANINA okunur. Madde numaraları GPT v4 bölümlerine göre verilmiştir.
Etiketler: DOĞRULANDI-CANLI (bu oturumda okudum) / ALT-AJAN / BEYAN / ÖNERİ / KARAR BEKLİYOR.

## A. GPT çalışması doğru mu? (canlı kontrol sonucu)

| GPT'nin iddiası | Kontrol | Sonuç |
|---|---|---|
| Dal `ai/gpt/surec-mimari-v4-20261210`, commit 0121ab6 | GitHub API | DOĞRULANDI-CANLI. main'e göre 1 commit önde, tek dosya (+207 satır), main 920d247 aynı, dal korumasız, PR/merge yok |
| SYS-010 ID 59 yazıldı | Baserow okundu | DOĞRULANDI-CANLI. Oturum GPT-20261210-001, "Devam ediyor". ID 56 ve 58'e dokunmamış |
| SYS-008 ID 87'ye ek | Baserow okundu | DOĞRULANDI-CANLI. Mevcut metin silinmemiş, sonuna "KALAN İŞ" bloğu eklenmiş, TEST EDİLDİ yazmamış |
| Canlı sayımlar (78/52/46, 0/52, 0/78, 0/46, 0 Proje Tarafı) | Benim envanterimle karşılaştırıldı | Hepsi örtüşüyor |
| CN-08/CN-15'i otomatik mükerrer sayma | Benim bulgumla aynı yönde | Doğru: ikisi ortak düğümü (SDG-007) kullanıyor, ama koşul ve kapsam farklı; EXW'de ihracat beyanı iki kez görünme RİSKİ var, birleştirme kararı kullanıcıda |
| "Sınır Teslimi" resmi Incoterm değil; 11 resmi kural listesi | Genel bilgi | Doğru (Incoterms 2020: EXW FCA CPT CIP DAP DPU DDP FAS FOB CFR CIF) |
| v3 ve envanter dosyaları erişilemedi | Dosyalar yalnız Claude Projects'te | Doğru. Hata değil, devir eksiği: bkz. §E |

Sonuç: GPT'nin yaptıkları kayıtlarıyla tutarlı, sınırlarını açıkça yazmış (Baserow'a süreç yazısı yok, main'e yazı yok). Yanlış bir yazı bulamadım. Eksik ve yumuşak noktalar aşağıda.

## B. v4'te eksik veya zayıf kalanlar (benim eklerim)

1. **v4 §3.5 Uygulanmaz**: "formüller bunu paydadan çıkarana kadar kullanma" doğru ama somut değil. CANLI: `Geçerli Sayı = if(Geçerli mi,1,0)`, `Geçerli Tamam Sayı = if(Geçerli mi && Durum='Tamam',1,0)`. Uygulanmaz seçilen geçerli adım paydada kalır, paya girmez, yüzdeyi düşürür. Uygulanmaz şu an 0 satır olduğu için bugün sonuç bozulmuyor. Düzeltme önerisi (onay + etki analizi gerekir): `Geçerli Sayı = if(Geçerli mi && Durum != 'Uygulanmaz',1,0)`. Uygulanmaz ≠ Tamam ≠ Engelli.
2. **v4 §3.4/§4 çalışma kuralı yok**: Kalıp grafı sabit kalsın; kapalı dalın adımı çalışma anında atlanır (Uygulanmaz, nötr), öncüller yeniden yazılmaz. Paralel yalnız "birlikte uygun" demektir. VE/VEYA için ilk kullanımda tek "Birleşme Kuralı" alanı; (A VE B) VE (C VEYA D) için ara düğüm satırı gerekebilir. Hepsi ÖNERİ.
3. **v4 §3.4 ikizlik (v4.2'de düzeltildi)**: Asıl ikizlik RİSKİ, aynı kuralın iki yerde durmasıdır: eski adım satırlarındaki Geçerli Incoterm/Ödeme/Çıkış alanları ile kalıptaki Dal Koşulu. Dal Kodu (dal kimliği) ile Dal Koşulu (çalışma kuralı) aynı bilgi olmak zorunda değil; proje/sözleşme DEĞERİ ile koşul KURALI da ayrı şeylerdir. Bu "risk, kanıtlanmadı".
4. **v4 §3.6 rol**: Sorumlu Türü zaten "Görev fonksiyonu / Proje tarafı rolü" seçenekli bir atama KATEGORİSİDİR (yeniden adlandırılmamalı). Eksik olan ayrı alanlar: Sorumlu Fonksiyon (Hukuk, Finans...) ve Gerekli Proje Tarafı Rolü. Alan, ilk gerçek kullanımda eklenir (hayalet alan riski). Sorumlu Rol (bu kalıpta) metni veri eşlemesi bitmeden silinmez (Kademe C).
5. **v4 §7 sürüm**: Proje Türleri tablosunda Sürüm alanı YOK; Süreç Kalıpları satırlarında var (hepsi "0.1-taslak"). Seçenekler: (1) Proje Türü sürümü, (2) satır sürümlerinin birleşimi (zayıf), (3) Yayın Sürümü + değişmez manifest (kopyalanan her adım kaynak Kalıp Satırı UUID'si ve sürümünü taşır). Önerim (3), olmazsa (1) + UUID kopyası.
6. **Kalıp K57'nin kopyası**: DOĞRULANDI-CANLI: CN-01..40 = eski adım ID 1-40 (Sıra No ve Sorumlu Rol 40/40 aynı). K57 bir DEMO projedir. Yani "Çin makine ithalatı" türü bugün genel tür değil, K57 kalıbıdır. 11 kalıp adında (CN-03, 08, 09, 10, 14, 16, 18, 32, 33, 34, 39) ve 3 düğümde (SDG-015, 040, 045) özel ad var. Türler arası paylaşılan düğüm yalnız 3 (SDG-007/008/009).
7. **38 adım kalıpsız**: Eski adım ID 41-48 (8 varlık olayı, BUS-001) ve ID 49-78 (30 demo adım) hiçbir kalıba karşılık gelmiyor. Eşleme kuralı karar ister (varlık olayı kalıp değil örnek veri olabilir).
8. **Dal koşulları serbest metin**: sistem okuyamaz; "Zorunlu" tutarlı (dallı 27 satır false) ama CN-13 Zorunlu=true + koşul çelişkisi. GPT dışı rapordaki "CN-20 Zorunlu tutarsız" iddiası canlı veriyle DESTEKLENMEDİ.
9. **Veri kalitesi**: ID 52 "Tamam" ama Kanıt Belgesi yok ("dosya henüz eklenmedi"); ID 33 vadesi 2026-12-15 ama Geçerli=false.
10. **Oturum kilidi (v4'te yok)**: "Devam ediyor varsa dur" kuralı kesilen oturumun açık kalan satırı yüzünden herkesi kilitler (şu an ID 56, 58, 59 açık). Öneri (SYS-009'a eklemek onay ister): son değişiklik taze (geçici 2 saat) ve sahibi belliyse dur ve kullanıcıya sor; bayatsa kullanıcıya bildir, onayıyla devral. Bir YZ başka YZ'nin oturumunu kapatmaz.
11. **Hafif düzeltme v4 §5**: "EXW'de ihracat gümrüğü alıcıya geçebilir" yerine "EXW'de ihracat formaliteleri esas olarak alıcıya aittir; sözleşme/yerel kural ayrıca doğrulanır". CN-19 (alıcı sigortası) koşulunda DAP kalması ticari doğrulama ister, DAP'ta taşıma riski varışa kadar satıcıdadır.

## C. Tek karar listesi (v4 §8'in 13 maddesi + envanter §7 birleştirildi, tekrarsız)

Cevaplanmayan madde "Bilinmiyor / karar bekliyor" kalır. Hiçbiri uygulanmadı.
1. CN-13: A (iç leasing), B (operasyonel kiralama), C (satış), D (finance lease) modellerinde tahsilat ve bakım adımı nasıl çalışsın; satır bölünsün mü (tahsilat / bakım / A için Eximbank taksit devri)?
2. CN-08/CN-15: EXW'de ihracat beyanı tek iş mi, iki iş mi; CN-08 Khorgos güzergâhına özgüyse ANA/zorunlu kalsın mı?
3. CN-19: alıcı sigortası koşulunda DAP kalsın mı? Sigorta yükümü ticari tercih mi, sözleşme yükümü mü?
4. CN-20 ve teslim kanıtı: DAP/DPU/DDP ve yerel "sınır teslimi" için ayrı teslim/boşaltma kanıtı gerekli mi?
5. "Sınır Teslimi" hangi yerel iş terimi? Resmi Incoterm listesinden ayrı mı tutulsun?
6. CPT/DPU/FAS/CFR dalları açılsın mı, hangi sorumlularla? (4 demo proje, 12 adım bunları bugün elle taşıyor)
7. 11 kalıptaki SINOMACH/SPC: firma mı, proje tarafı rolü mü, görev fonksiyonu mu (satır satır)?
8. K57 özel adları (11 kalıp, 3 düğüm) genelleştirilsin mi, yoksa proje/ülke parametresi mi olsun?
9. "Tamam" için hangi adımlarda Kanıt Belgesi zorunlu (ID 52 örneği)?
10. Kalıp sürümü projede nasıl sabitlensin (B.5 seçenekleri)?
11. Dal modeli: metin anahtarı mı (iki pilot A ile), Dal Tanımları tablosu mu, alt proje mi? (DEC-SYS-013: yeni tablo yalnız kanıtlı ihtiyaçta)
12. Proje Tarafları.Pay Oranı (%): rol oranı mı, ortaklık payı mı; ayrıştırılsın mı?
13. Incoterm tek doğruluk kaynağı proje mi, sözleşme mi, sevkiyat bacağı mı? Bir projede birden çok Incoterm olabilir mi? (Sözleşmeler tablosunda Incoterm alanı yok; konum kararı "sen seç" demiştin, öneri: Sözleşme veya Sevkiyat bacağı, kesin karar pilotla)
14. Uygulanmaz formül düzeltmesi (B.1) onaylanıyor mu?
15. Önceki Adım doldurma, Süreç Modülü doldurma, 78 adım eşleme, Proje Dalları pilot kayıtları: kararlardan sonra ayrı onayla başlasın mı?
16. Ayrıca: taze tam yedek (son 02.12, Kademe C için ≤7 gün şart), Git dalları birleştirme (c30eb53, dd872bd, GPT 0121ab6), oturum kilidi kuralı.

## D. Güvenli uygulama sırası (GPT v4 §9 ile uyumlu, kademeli)

1. Kararlar (C). 2. İki pilot masa başı tasarım: Rusya→Kazakistan buğday ve Çin makine/leasing. 3. Kalıp/düğüm anlam doğrulaması. 4. Graf mantığı testi (ardışık, paralel, VE, VEYA, koşullu). 5. Formül regresyon testi (Uygulanmaz dahil). 6. Sürüm sabitleme ve demo kopyalama. 7. Proje izolasyon testi. 8. Git/KNW/Yedek.gs senkronu (ayrı dal, PR). 9. Başka YZ'yle bağımsız kabul. Her adımda: etki analizi, geri alma adımı, SYS kaydı; hiçbir şey gerçek sonuç olmadan TEST EDİLDİ yazılmaz.

## E. Devir boşluğu ve çözümü

GPT v3/envanter/dış-test özetine erişemedi çünkü bunlar yalnız Claude Projects'te duruyordu. Çözüm: v3 tasarım ve 78/52/46 envanteri bu dala kopyalandı (`01_SYSTEM_TREE/process_arch_sources/`). Dış test özeti (`claude/dis_test_analiz_ozeti_20261209.md`) yalnız Claude Projects'te kaldı; içindeki doğrulanmış bulgular envanterde (§5) ve bu belgede tekrarlandı, kalanı BEYAN olup asıl kaynağı kullanıcının yüklediği test dosyalarıdır. Kural (ÖNERİ): devir için gereken her belge, her YZ'nin okuyabildiği yerde (Git dalı + Baserow'da konum işaretçisi) bulunmalı. Ayrıntı: `06_TASKS_AND_HANDOVER/PROCESS_ARCH_HANDOVER_20261210.md`.
