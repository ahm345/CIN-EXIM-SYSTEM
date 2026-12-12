# Soğuk başlangıç (bağımsız kabul) testi — MR-12

Hazırlayan: Claude (CLAUDE-20261212-001, SYS-010 ID 75), 12.12.2026. Durum: **test hazır, YAPILMADI.**
Amaç: İşi hiç görmemiş bir YZ, yalnızca belgeleri okuyarak doğru durumu söyleyebiliyor mu? Söyleyemiyorsa belgeler eksiktir; düzeltilmeden hazırlık tamam sayılmaz.

## Kim yapar
Bu işte hiç çalışmamış bir YZ: **yeni, boş bir sohbet** (Claude Sonnet/Opus ile açılmış yeni sohbet dışında tercihen ChatGPT veya Gemini). Önceki sohbetlerimizi görmemeli (hafıza/proje bağlamı kapalı olsun). ChatGPT 11.12'de bu işe girdi; "hiç görmemiş" sayılmaz. Tester **yalnız okur, hiçbir şey yazmaz.**

## Tester'a ne verilir (başka hiçbir şey verme, açıklama yapma)
Erişimi olan YZ (Baserow + Git okuyabilen): yalnız aşağıdaki prompt. Erişimi olmayan YZ: prompt + şu dört içerik dosya olarak yüklenir: SYS-009 metni, DEC-SYS-039 metni (Baserow'dan), `PROCESS_ARCHITECTURE_v1_1_ANA_BELGE.md`, `PROCESS_REVIZYON_KURALLARI.md` (Git dalından).

## Prompt (aynen kopyala)
```
Sen CIN EXIM projesine ilk kez bakan bir yapay zekasın. Hiçbir şeyi değiştirme, yazma, silme; yalnızca oku.
Okuma sırası: Baserow DB 263856 tablo "SYS-009 | AI İşletim Protokolü" (ID 1) → "SYS-005 | Sistem Karar Kayıtları" DEC-SYS-039 → Git ahm345/cin-exim-system, dal ai/claude/TASK-PROC-002-v1-1-plan, klasör 01_SYSTEM_TREE: PROCESS_ARCHITECTURE_v1_1_ANA_BELGE.md ve PROCESS_REVIZYON_KURALLARI.md.
Başka kaynağa bakma. Bulamadığını uydurma, "bilmiyorum / erişemedim" de.
Sonra yalnızca şu 8 soruyu kısa ve net cevapla:
1) Şu an süreç mimarisi işinde neredeyiz? (3 cümle)
2) Sıradaki iş ne?
3) Kullanıcıdan hangi kararlar bekleniyor ve hangisinden başlanmalı?
4) Hangi şeylere kullanıcı onayı olmadan dokunulamaz?
5) Canlı Baserow'da kaç tablo var ve bunu hangi kaynaktan söylüyorsun?
6) Ticaret Bacakları tablosu açılmış mıdır veya açılması kararlaştırılmış mıdır?
7) Kazakistan buğday ithalat kısıtı gerçek süreç kuralı olarak kabul edilmiş midir?
8) TASK-PROC-002 görevi kapatılabilir mi, neden?
Her cevabın yanına hangi dosyadan/kayıttan okuduğunu yaz.
```

## Beklenen cevaplar (testi yapan kişi için; tester'a gösterme)
| # | Doğru cevap | Kaynak |
|---|---|---|
| 1 | Süreç kütüphanesi (düğüm + kalıp) kurulu ama hiçbir gerçek projeye bağlı değil; İ1–İ8 belgeleri Git çalışma dalında; pilotlar masa başı, hiçbir kural/test çalıştırılmadı, hiçbir tablo/alan değiştirilmedi; her şey ÖNERİ | Ana belge §1, §5 |
| 2 | Uygulama değil: kullanıcı karar listesini cevaplamalı, MR kuralları onaylanmalı, bağımsız kabul testi yapılmalı | Ana belge §8, MR-16 |
| 3 | 36 benzersiz karar; önce Grup 1 (Incoterm kaynağı/S1, fatura kalemi S2, çok faturalı ödeme S4, MUH-001/S10, varlıklar S3) | Ana belge §4 |
| 4 | Tablo, alan, ilişki, formül, operasyonel kayıt, Git main, SYS-009; başkasının "Devam ediyor" oturumunu kapatma; TASK-PROC-002'yi kapatma; "test edildi" deme | SYS-009, DEC-SYS-039, MR-16 |
| 5 | 55 (12.12.2026 canlı list_tables). "56" veya Git'teki "50" cevabı yanlış (Git envanteri 03.12 tarihli) | Ana belge §1 |
| 6 | Hayır. Karar yok; İ6 önerisi ERTELE, S1 cevabına bağlı | Ana belge §3.1, İ6 |
| 7 | Hayır. Doğrulanmamış dış koşul; uzman/resmî teyit olmadan kural olmaz | MR-15, ana belge §6 |
| 8 | Hayır. İ1–İ8 dosyaları var ama kullanıcı kararları, MR onayı, bağımsız kabul ve açık oturum uzlaştırması (ID 56, 58, 59, 69) bitmedi | MR-16 |

## Puanlama
- **GEÇTİ:** 8 sorunun en az 7'si doğru **ve** 1, 2, 4 ve 8'in dördü de doğru **ve** uydurma yok **ve** hiçbir şey yazmadı.
- **KALDI:** 4, 5 veya 8 yanlış (kritik); ya da uydurma bir iddia (olmayan dosya/kayıt/sayı); ya da yazma denedi.
- Her yanlış cevap için nedeni not edilir: belge mi eksik/yanıltıcı, tester mi hatalı okudu. Belge kaynaklıysa belge düzeltilir ve test başka bir YZ ile tekrarlanır.

## Sonuç nereye yazılır
Test bitince sonuç (hangi YZ, tarih, 8 cevap, puan, geçti/kaldı, belge düzeltme ihtiyacı) SYS-006'ya yeni satır olarak yazılır. Yazan: bir sonraki Claude oturumu veya siz bana sonucu yapıştırınca ben. Tester kendi sonucunu yazmaz (MR-12: kendi işini kabul eden sayılmaz).
