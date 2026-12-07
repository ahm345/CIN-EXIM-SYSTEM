#!/usr/bin/env python3
"""CIN EXIM - Baserow'dan SALT OKUNUR şema çekici (yalnız standart kütüphane).

DURUM: TASLAK. Yerel sahte sunucuyla denendi; GERÇEK Baserow'a karşı DENENMEDİ (SYS-008 ID 97).
Satır verisi OKUMAZ, hiçbir şey YAZMAZ (Baserow'a yalnız GET; oturum açma hariç POST).

Ortam değişkenleri:
  BASEROW_URL        örn. https://api.baserow.io  (sonunda / olmasın)
  BASEROW_DB_ID      varsayılan 263856
  BASEROW_JWT        hazır JWT (varsa), yoksa:
  BASEROW_EMAIL, BASEROW_PASSWORD   (salt okunur kullanıcı önerilir; GitHub secret olarak verilir)
Kullanım:
  python3 -I tools/baserow_fetch.py tables out_list_tables.json   -> [{"id":..,"name":..}] (sync_check girdisi)
  python3 -I tools/baserow_fetch.py schema out_schema.json        -> [{"id","name","fields":[..]}] (live_schema_check girdisi)
Kimlik bilgisi asla ekrana veya dosyaya yazılmaz. Çıkış: 0 başarı, 1 kimlik/ayar yok, 2 ağ/yanıt hatası.
"""
import json, os, sys, urllib.request, urllib.error


def call(url, token=None, body=None):
    h = {"Content-Type": "application/json"}
    if token:
        h["Authorization"] = "JWT " + token
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers=h, method="POST" if body is not None else "GET")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def get_token(base):
    t = os.environ.get("BASEROW_JWT")
    if t:
        return t
    em, pw = os.environ.get("BASEROW_EMAIL"), os.environ.get("BASEROW_PASSWORD")
    if not (em and pw):
        raise SystemExit("KİMLİK YOK: BASEROW_JWT veya BASEROW_EMAIL+BASEROW_PASSWORD verilmeli")
    r = call(base + "/api/user/token-auth/", body={"email": em, "password": pw})
    t = r.get("access_token") or r.get("token")  # sürüme göre ad değişebilir (DOĞRULANMADI)
    if not t:
        raise SystemExit("KİMLİK HATASI: yanıtta token alanı yok (alanlar: %s)" % sorted(r))
    return t


def list_tables(base, tok, db):
    apps = call(base + "/api/applications/", tok)
    for a in apps:
        if a.get("id") == db:
            return [{"id": t["id"], "name": t["name"]} for t in a.get("tables", [])]
    raise SystemExit("veritabanı %s uygulamalar listesinde yok" % db)


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("tables", "schema"):
        print(__doc__); return 2
    base = os.environ.get("BASEROW_URL", "").rstrip("/")
    if not base:
        print("BASEROW_URL yok"); return 2
    db = int(os.environ.get("BASEROW_DB_ID", "263856"))
    try:
        tok = get_token(base)
        tables = list_tables(base, tok, db)
        if sys.argv[1] == "schema":
            for t in tables:
                t["fields"] = call("%s/api/database/fields/table/%d/" % (base, t["id"]), tok)
    except (urllib.error.URLError, OSError, ValueError) as e:
        print("AĞ/YANIT HATASI:", type(e).__name__, str(e)[:200]); return 2
    json.dump(tables, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False)
    print("tablo:", len(tables), "->", sys.argv[2])
    return 0


if __name__ == "__main__":
    sys.exit(main())
