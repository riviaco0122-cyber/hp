#!/usr/bin/env python3
"""1分診断の「任せる」「売る」の金額の目安（都道府県の平均）を、公的な統計から作る。

1分診断（media/minpaku-check.html）の3つの道の表に使う（仕様: docs/tools/minpaku-check.md 3-4c）。
- 任せる: 総務省 住宅・土地統計調査（2023年）の、民営借家の1か月当たり家賃
          （建て方 × 延べ面積別、家賃0円を含まない。統計表ID 0004021532）
- 売る  : 国土交通省 地価公示の都道府県別・住宅地の平均価格（円/㎡）
          × 総務省 住宅・土地統計調査（2023年）の、持ち家の一戸建ての1住宅当たり敷地面積（統計表ID 0004025562）
          ＝ 土地だけの値段の目安（建物の値段・買取の価格ではない）

使い方:
  python3 tools/property_value.py <地価公示「都道府県別・用途別平均価格」の PDF> --year 2026 --url <PDF の URL>
  （PDF は国土交通省「地価公示」の公表資料。いまは令和8年＝2026年の表を使う）
  要 ESTAT_APP_ID（tools/estat.py と同じ）と pdftotext
出力: tools/data/property-value.json（build.py が読む）
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import estat  # noqa: E402

OUT = Path(__file__).resolve().parent / "data" / "property-value.json"
RENT_SID, LOT_SID = "0004021532", "0004025562"
# 診断の「間取り」の答え → 住宅・土地統計調査の延べ面積の区分（cat02）
AREA_BANDS = {"lt60": ["3"], "m60": ["4", "5"], "m150": ["6"], "gt200": ["6"]}  # 50〜69㎡／70〜99・100〜149㎡／150㎡以上
TYPE_CODES = {"house": "1", "condo": "4"}  # 一戸建／共同住宅(非木造)


def stats(sid, **f):
    d = estat.call("getStatsData", statsDataId=sid, **f)["STATISTICAL_DATA"]
    names = {c["@id"]: {x["@code"]: x["@name"] for x in estat.as_list(c["CLASS"])}
             for c in estat.as_list(d["CLASS_INF"]["CLASS_OBJ"])}
    for v in estat.as_list(d["DATA_INF"]["VALUE"]):
        a = v["@area"]
        if a.endswith("000") and a != "00000":
            try:
                yield names["area"][a], v, float(v["$"])
            except ValueError:
                pass


def land_prices(pdf, prefs):
    """地価公示の PDF から、都道府県ごとの住宅地の平均価格（最後の年の列）を取り出す。"""
    txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True, check=True).stdout
    out = {}
    for line in txt.splitlines():
        m = re.match(r"\s*([^\d\s-][^\d-]*?)\s+([\d,]+)\s+([\d,]+)\s", line)
        if not m:
            continue
        name = re.sub(r"\s", "", m.group(1)).replace("島取", "鳥取")
        full = next((p for p in prefs if p in (name, name + "県", name + "府", name + "都")), None)
        if full:
            out[full] = int(m.group(3).replace(",", ""))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("--year", type=int, required=True)
    ap.add_argument("--url", required=True)
    a = ap.parse_args()

    rent = {}
    for pref, v, x in stats(RENT_SID, cdCat01=",".join(TYPE_CODES.values()), cdCat03="2"):
        rent.setdefault(pref, {}).setdefault(v["@cat01"], {})[v["@cat02"]] = x
    lot = {pref: x for pref, _, x in stats(LOT_SID, cdCat01="1", cdCat02="1")}
    land = land_prices(a.pdf, list(lot))
    missing = [p for p in lot if p not in land or p not in rent]
    if missing or len(lot) != 47:
        sys.exit(f"都道府県がそろっていません: {missing or len(lot)}")

    prefs = {}
    for p in lot:
        r = {t: {k: [round(rent[p][c][b] / 10000, 1) for b in bs] for k, bs in AREA_BANDS.items()}
             for t, c in TYPE_CODES.items()}
        prefs[p] = dict(rent=r, landPrice=land[p], lot=lot[p], land=round(land[p] * lot[p] / 10000 / 10) * 10)
    data = dict(
        rentSource="総務省「住宅・土地統計調査」2023年（民営借家の1か月当たり家賃）",
        rentUrl=estat.table_url(RENT_SID),
        landSource=f"国土交通省「地価公示」{a.year}年（都道府県別・住宅地の平均価格）× 総務省「住宅・土地統計調査」2023年（持ち家の一戸建ての敷地面積）",
        landUrl=a.url, landYear=a.year, lotUrl=estat.table_url(LOT_SID),
        note="rent は万円/月（間取りの区分ごとの延べ面積の区分の値）、land は土地だけの目安（万円、10万円単位）",
        prefs=prefs)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{OUT}: {len(prefs)} 都道府県。例 静岡県 {prefs['静岡県']}")


if __name__ == "__main__":
    main()
