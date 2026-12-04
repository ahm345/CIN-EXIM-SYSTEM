#!/usr/bin/env python3
"""Seviye 0 senkron kontrolü (salt okunur; yalnız --update ile SYNC_STATE.json yazar).

Kullanım:
  python3 -I tools/sync_check.py --tables list_tables.json [--protocol-version 1.10]
        [--backup-date 2026-12-02] [--last-struct-change YYYY-MM-DD]
        [--git-main SHA] [--update --now 2026-12-04T07:30:00+03:00]

--tables : Baserow list_tables çıktısı (JSON liste; her öğede id ve name).
Çıkış kodu: 0 değişiklik yok, 1 değişiklik var, 2 girdi hatası.
Saat uydurulmaz: --now yalnız --update ile ve dışarıdan verilir.
Sınır: tablo içi alan değişikliği Seviye 0'da görünmez (bkz. 05_AI_PROTOCOLS/SOURCE_OF_TRUTH.md).
"""
import argparse, hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
STATE = os.path.join(ROOT, "06_TASKS_AND_HANDOVER", "SYNC_STATE.json")


def load_tables(path):
    txt = open(path, encoding="utf-8").read()
    i = txt.find("[")
    data = json.loads(txt[i:])
    items = []
    for x in data:
        items.append((int(x["id"]), str(x["name"])))
    return sorted(items)


def fp(items):
    return hashlib.sha256(json.dumps(items, ensure_ascii=False).encode("utf-8")).hexdigest()[:12]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tables", required=True)
    ap.add_argument("--protocol-version")
    ap.add_argument("--backup-date")
    ap.add_argument("--last-struct-change")
    ap.add_argument("--git-main")
    ap.add_argument("--update", action="store_true")
    ap.add_argument("--now")
    a = ap.parse_args()
    try:
        items = load_tables(a.tables)
        st = json.load(open(STATE, encoding="utf-8"))
    except Exception as e:
        print("GIRDI HATASI:", e)
        return 2
    changed = []
    cur_fp = fp(items)
    old_ids = {tuple(x) for x in st.get("tables", [])}
    new_ids = set(items)
    if cur_fp != st.get("tables_fp"):
        added = sorted(new_ids - old_ids)
        removed = sorted(old_ids - new_ids)
        changed.append(("G1 şema (tablo kümesi)", f"eklenen={added} silinen/değişen={removed}"))
    else:
        print(f"G1 şema: aynı ({len(items)} tablo, parmak izi {cur_fp})")
    for key, val, label in (("protocol_version", a.protocol_version, "G2 protokol sürümü"),
                            ("git_main", a.git_main, "G3 Git main")):
        if val is None:
            print(f"{label}: değerlendirilmedi (argüman verilmedi)")
        elif val != st.get(key):
            changed.append((label, f"durumda={st.get(key)} canlı={val}"))
        else:
            print(f"{label}: aynı ({val})")
    bd = a.backup_date or st.get("backup_date")
    sc = a.last_struct_change or st.get("last_struct_change")
    if bd and sc:
        if bd < sc:
            changed.append(("G4 yedek", f"yedek {bd} son yapısal değişiklikten {sc} ESKİ"))
        else:
            print(f"G4 yedek: {bd} >= son yapısal değişiklik {sc}")
    else:
        print(f"G4 yedek: değerlendirilemedi (yedek={bd}, son yapısal değişiklik={sc})")
    for g, d in changed:
        print("DEĞİŞTİ:", g, "->", d)
    if a.update:
        if not a.now:
            print("--update için --now gerekir (saat uydurulmaz)")
            return 2
        st.update({"tables": [list(x) for x in items], "tables_fp": cur_fp, "table_count": len(items), "synced_at": a.now})
        if a.protocol_version: st["protocol_version"] = a.protocol_version
        if a.git_main: st["git_main"] = a.git_main
        if a.backup_date: st["backup_date"] = a.backup_date
        if a.last_struct_change: st["last_struct_change"] = a.last_struct_change
        json.dump(st, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("SYNC_STATE.json güncellendi")
    print("SONUÇ:", "SAPMA" if changed else "SENKRON")
    return 1 if changed else 0


if __name__ == "__main__":
    sys.exit(main())
