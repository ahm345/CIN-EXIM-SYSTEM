#!/usr/bin/env python3
"""CIN EXIM - Git envanteri ile CANLI Baserow şemasının sapma kontrolü (salt okunur).

handover_check.py yalnızca depo içi tutarlılığa bakar; bu araç INVENTORY.json'u
Baserow MCP `get_table_schema` ham çıktısıyla karşılaştırır. Baserow'a bağlanmaz,
hiçbir şey yazmaz; satır verisi okumaz.

Kullanım:
  python3 -I tools/live_schema_check.py <ham1.json> [<ham2.json> ...] [--inventory 02_DATABASE_SCHEMA/INVENTORY.json]
Çıkış kodu: 0 = SENKRON, 1 = SAPMA var, 2 = girdi hatası.
Ham dosyaların TÜM tabloları kapsaması gerekir; kapsamıyorsa "eksik tarama" sayılır ve SENKRON denmez.
Karşılaştırılan: tablo kimliği/adı, alan kimliği/adı/türü, formül metni (yalnız `formula` türü; lookup ifadesi envanterde tutulmaz), seçenek listeleri, ilişki hedefi.
"""
import argparse, json, sys


def load(paths):
    live = {}
    for p in paths:
        raw = open(p, encoding="utf-8").read()
        try:
            data = json.loads(raw)
        except ValueError:
            data = json.loads(raw[raw.find("[{"):])
        for t in data:
            live[t["id"]] = t
    return live


def sig(f):
    raw = f.get("options") or f.get("select_options") or []
    opts = tuple(sorted(o["value"] if isinstance(o, dict) else str(o) for o in raw))
    return (f["name"], f["type"], f.get("formula") if f["type"] == "formula" else None, f.get("link_row_table_id") or f.get("linked_table") or f.get("target_id"), opts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("raw", nargs="+")
    ap.add_argument("--inventory", default="02_DATABASE_SCHEMA/INVENTORY.json")
    a = ap.parse_args()
    try:
        inv = {t["id"]: t for t in json.load(open(a.inventory, encoding="utf-8"))["tables"]}
        live = load(a.raw)
    except (OSError, ValueError, KeyError) as e:
        print("GİRDİ HATASI:", e); return 2
    out = []
    for i in sorted(set(live) - set(inv)): out.append(f"YALNIZ CANLI tablo: {i} {live[i]['name']}")
    for i in sorted(set(inv) - set(live)): out.append(f"YALNIZ GİT tablo (canlıda yok ya da ham dosyada eksik): {i} {inv[i]['name']}")
    for i in sorted(set(live) & set(inv)):
        lt, it = live[i], inv[i]
        if lt["name"] != it["name"]: out.append(f"tablo adı: {i} git='{it['name']}' canlı='{lt['name']}'")
        lf = {f["id"]: sig(f) for f in lt["fields"]}
        gf = {f["id"]: sig({**f, "options": f.get("options") or f.get("select_options")}) for f in it["fields"]}
        for fid in sorted(set(lf) - set(gf)): out.append(f"{lt['name']}: yalnız canlı alan {fid} '{lf[fid][0]}'")
        for fid in sorted(set(gf) - set(lf)): out.append(f"{lt['name']}: yalnız git alan {fid} '{gf[fid][0]}'")
        for fid in sorted(set(lf) & set(gf)):
            if lf[fid] != gf[fid]: out.append(f"{lt['name']}: alan {fid} '{gf[fid][0]}' farklı (ad/tür/formül/ilişki/seçenek)")
    print(f"git: {len(inv)} tablo | canlı ham: {len(live)} tablo | sapma: {len(out)}")
    for line in out[:60]: print(" -", line)
    if len(out) > 60: print(f" ... +{len(out)-60} satır")
    print("SENKRON" if not out else "SAPMA VAR")
    return 0 if not out else 1


if __name__ == "__main__":
    sys.exit(main())
