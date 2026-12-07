/**
 * CIN EXIM - Baserow -> Drive JSON yedegi.  TASLAK, HICBIR YERDE DENENMEDI.
 * Yazan: Claude (CLAUDE-20261207-007). Kaynak: SYS-008 ID 97, SYS-010 ID 47 niyeti.
 *
 * KURULUM (kullanici):
 *  1) Apps Script > Proje Ayarlari > Betik Ozellikleri: BASEROW_DB_TOKEN = Baserow veritabani token'i
 *     (yalniz okuma yetkili). Token'i sohbete ve kayitlara YAZMA.
 *  2) yedekAl'i elle bir kez calistir, Drive izinlerini onayla.
 *  3) Sonucu kontrol et: 03_YEDEK altinda yeni klasor + manifest.json (durum, satir sayilari, sha256).
 *  4) Ancak ondan sonra kurTetikleyici'yi bir kez calistir.
 *
 * DOGRULANMADI: (a) Baserow veritabani token'inin bu veritabaninin tum tablolarini okuyabildigi;
 * (b) /api/database/rows/table/<id>/ uc noktasinin yanit bicimi ve 'next' alani; (c) Apps Script sure siniri
 * (kod 5 dk'da kendini durdurur, kalan tablolari 'ATLANDI_SURE' yazar); (d) Drive klasor kimligi.
 * Yedek gercek ticari veri icerir: klasoru paylasma, Git'e koyma. Betik hicbir dosyayi SILMEZ (Drive kurali 5).
 *
 * KAYNAK: bu Git dosyasi kaynaktir (DEC-SYS-030); Drive 06_OTOMASYON/Yedek.gs ve Apps Script projesindeki kod kopyadir,
 * farkliysa Git gecerlidir. 07.12.2026 CLAUDE-20261207-009 eki: sonuc TAMAM degilse kullaniciya e-posta (bildirim),
 * yerel sahte ortamla (node) mantik denendi; gercek Apps Script/Baserow'da DENENMEDI.
 */
var CONFIG = {
  BASEROW_URL: 'https://api.baserow.io',
  DATABASE_ID: 263856,
  YEDEK_KLASOR_ID: '1hj_5CJk1s2d6xnGwdCmrtZxrUazAivoS', // SURECYONETIM/03_YEDEK (Drive haritasi v0.2)
  SAYFA_BOYUTU: 200,
  SURE_SINIRI_MS: 5 * 60 * 1000,
  TABLOLAR: [
    [1299125,'Firmalar'],[1299126,'Projeler'],[1299127,'Ekipman Lotlari'],[1299128,'Imalat ve Tedarik'],
    [1299129,'Krediler'],[1299130,'Teminatlar'],[1299131,'Sevkiyatlar'],[1299132,'Gumruk Islemleri'],
    [1299133,'Belgeler'],[1299134,'Kira ve Tahsilat Plani'],[1299135,'Giderler ve Vergiler'],
    [1299136,'Bakim ve Yedek Parca'],[1299137,'Surec Adimlari'],[1299810,'Geri Odeme Plani'],
    [1299811,'Yazismalar'],[1299812,'Muafiyetler ve Tesvikler'],[1299813,'Makineler'],
    [1299814,'Hizmet Kayitlari'],[1299815,'Gelir Gider Dengesi'],[1299816,'Kur Takibi'],
    [1301364,'Sozlesmeler'],[1301365,'Tahsisler'],[1301366,'Sigortalar'],
    [1301798,'SYS-001'],[1301799,'SYS-002'],[1301800,'SYS-003'],[1301801,'SYS-004'],[1301802,'SYS-005'],
    [1301803,'SYS-006'],[1301804,'SYS-007'],[1301805,'SYS-008'],[1301819,'SYS-009'],[1301820,'SYS-010'],
    [1301821,'SYS-011'],[1303465,'Senaryolar'],[1303466,'Senaryo Finansman Dilimleri'],
    [1303467,'Senaryo Odeme Plani'],[1303468,'Senaryo Varsayimlari'],[1303469,'Senaryo Degerlendirme'],
    [1303470,'Senaryo Gelir Gider Akisi'],[1306063,'CHAT-001'],[1306064,'CHAT-002'],[1306065,'CHAT-003'],
    [1337015,'KNW-001'],[1337016,'KNW-002'],[1337017,'KNW-003'],[1337018,'KNW-004'],
    [1343542,'KNW-005'],[1343543,'KNW-006'],[1343544,'KNW-007']
  ]
};

function yedekAl() {
  var baslangic = Date.now();
  var token = PropertiesService.getScriptProperties().getProperty('BASEROW_DB_TOKEN');
  if (!token) { throw new Error('BASEROW_DB_TOKEN betik ozelligi yok.'); }
  var damga = Utilities.formatDate(new Date(), 'Europe/Istanbul', 'yyyy-MM-dd_HHmm');
  var klasor = DriveApp.getFolderById(CONFIG.YEDEK_KLASOR_ID)
      .createFolder(damga + '_baserow-' + CONFIG.DATABASE_ID + '_betik');
  var tablolar = [], hatali = 0, toplamSatir = 0;

  CONFIG.TABLOLAR.forEach(function (t) {
    var kayit = { id: t[0], ad: t[1], durum: '', satir: 0, bayt: 0, sha256: '', hata: '' };
    if (Date.now() - baslangic > CONFIG.SURE_SINIRI_MS) {
      kayit.durum = 'ATLANDI_SURE'; hatali++; tablolar.push(kayit); return;
    }
    try {
      var sonuc = tumSatirlar_(t[0], token);
      var metin = JSON.stringify(sonuc.satirlar);
      klasor.createFile(t[0] + '.json', metin, MimeType.PLAIN_TEXT);
      kayit.satir = sonuc.satirlar.length;
      kayit.bayt = Utilities.newBlob(metin).getBytes().length;
      kayit.sha256 = hex_(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, metin, Utilities.Charset.UTF_8));
      if (sonuc.beklenen !== kayit.satir) {
        kayit.durum = 'SAYIM_FARKLI'; kayit.hata = 'count=' + sonuc.beklenen + ' alinan=' + kayit.satir; hatali++;
      } else { kayit.durum = 'TAMAM'; }
      toplamSatir += kayit.satir;
    } catch (e) {
      kayit.durum = 'HATA'; kayit.hata = String(e).substring(0, 200); hatali++;
    }
    tablolar.push(kayit);
  });

  var manifest = {
    olusturma: new Date().toISOString(), veritabani: CONFIG.DATABASE_ID,
    sonuc: hatali === 0 ? 'TAMAM' : 'EKSIK', tablo: tablolar.length, hatali: hatali, toplamSatir: toplamSatir,
    tablolar: tablolar
  };
  klasor.createFile('manifest.json', JSON.stringify(manifest, null, 1), MimeType.PLAIN_TEXT);
  if (manifest.sonuc !== 'TAMAM') { bildir_('Yedek EKSIK: ' + hatali + ' tablo sorunlu', klasor.getUrl()); }
  Logger.log('Yedek: ' + manifest.sonuc + ', tablo=' + manifest.tablo + ', hatali=' + hatali + ', satir=' + toplamSatir);
  return manifest.sonuc;
}

function tumSatirlar_(tabloId, token) {
  var satirlar = [], sayfa = 1, beklenen = null;
  while (true) {
    var url = CONFIG.BASEROW_URL + '/api/database/rows/table/' + tabloId +
        '/?user_field_names=true&size=' + CONFIG.SAYFA_BOYUTU + '&page=' + sayfa;
    var yanit = UrlFetchApp.fetch(url, { headers: { Authorization: 'Token ' + token }, muteHttpExceptions: true });
    if (yanit.getResponseCode() !== 200) { throw new Error('HTTP ' + yanit.getResponseCode() + ' tablo ' + tabloId); }
    var veri = JSON.parse(yanit.getContentText());
    if (beklenen === null) { beklenen = veri.count; }
    satirlar = satirlar.concat(veri.results);
    if (!veri.next) { break; }
    sayfa++;
  }
  return { satirlar: satirlar, beklenen: beklenen };
}

function hex_(bayt) {
  return bayt.map(function (b) { return ('0' + (b & 0xff).toString(16)).slice(-2); }).join('');
}

/** Yalniz elle bir kez calistirilir, yedekAl basarili denemeden SONRA. Haftalik pazartesi 03:00. */
function kurTetikleyici() {
  ScriptApp.newTrigger('yedekAl').timeBased().onWeekDay(ScriptApp.WeekDay.MONDAY).atHour(3).create();
}

/** Hata bildirimi: betigi calistiran hesabin e-postasina kisa not (kimlik bilgisi icermez). */
function bildir_(konu, ek) {
  try { MailApp.sendEmail(Session.getEffectiveUser().getEmail(), 'CIN EXIM: ' + konu, 'Ayrinti: ' + ek); } catch (e) { Logger.log('Bildirim gonderilemedi: ' + e); }
}
