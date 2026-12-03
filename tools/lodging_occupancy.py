#!/usr/bin/env python3
"""宿泊旅行統計調査（観光庁・年確定値）の Excel から、都道府県別の客室稼働率を取り出す。

1分診断（media/minpaku-check.html）の売上の目安に使う（仕様: docs/tools/minpaku-check.md 3-3）。
- 第8表(年計)  : 全体の客室稼働率（その県の宿の需要の強さ）と、簡易宿所の客室稼働率
- 第8表(1〜12月): 簡易宿所の月別の客室稼働率（季節の波）

使い方:
  python3 tools/lodging_occupancy.py <ダウンロードした xlsx> --year 2025 --stat-inf-id 000040475399
  （xlsx は e-Stat「宿泊旅行統計調査（年確定値）_年次_<年>」の「集計結果」。URL は下の SOURCE_URL）
出力: tools/data/lodging-occupancy.json（build.py が読む）
依存: openpyxl
"""
import argparse
import json
import re
from pathlib import Path

import openpyxl

OUT = Path(__file__).resolve().parent / "data" / "lodging-occupancy.json"
SOURCE_URL = "https://www.e-stat.go.jp/stat-search/file-download?&statInfId={}&fileKind=0"
COL_ALL = 1      # 客室稼働率（全体）
COL_KANI = 20    # 宿泊施設タイプ「簡易宿所」


def num(v):
    return float(v) if isinstance(v, (int, float)) else None


def rows_by_pref(ws):
    out = {}
    for r in ws.iter_rows(values_only=True):
        name = r[0] if r else None
        if isinstance(name, str):
            m = re.match(r"^\s*\d{2}(\S+[都道府県])$", name.replace("　", " "))
            if m:
                out[m.group(1)] = r
            elif name.strip() == "全国":
                out["全国"] = r
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("xlsx")
    ap.add_argument("--year", type=int, required=True)
    ap.add_argument("--stat-inf-id", required=True)
    a = ap.parse_args()
    wb = openpyxl.load_workbook(a.xlsx, read_only=True)
    year = rows_by_pref(wb["第8表(年計)"])
    months = [rows_by_pref(wb[f"第8表({m}月)"]) for m in range(1, 13)]
    prefs = {}
    for name, r in year.items():
        prefs[name] = {
            "all": num(r[COL_ALL]),
            "kani": num(r[COL_KANI]),
            "kaniMonthly": [num(mo[name][COL_KANI]) if name in mo else None for mo in months],
        }
    assert len(prefs) == 48, f"都道府県＋全国で48件のはずが {len(prefs)} 件"
    data = {
        "year": a.year,
        "source": f"観光庁「宿泊旅行統計調査」{a.year}年（年確定値）第8表 客室稼働率（施設所在地・宿泊施設タイプ別）",
        "url": SOURCE_URL.format(a.stat_inf_id),
        "note": "kani＝宿泊施設タイプ「簡易宿所」の客室稼働率（%）。all＝全タイプの客室稼働率（%）。None は公表なし（「-」）。",
        "prefs": prefs,
    }
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {OUT}（{len(prefs)} 件）")


if __name__ == "__main__":
    main()
