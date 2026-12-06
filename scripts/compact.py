"""RAMIS(原子力規制委員会 放射線モニタリング情報共有・公表システム)の地図用データを、
アプリ用の小さなJSONに変換する。

使い方: python3 compact.py 出力.json 入力1.json 入力2.json ...
"""
import json
import sys
from datetime import datetime, timedelta

dst, srcs = sys.argv[1], sys.argv[2:]
stations = {}
for src in srcs:
    try:
        rows = json.load(open(src, encoding="utf-8")).get("data") or []
    except (OSError, ValueError):
        continue
    for r in rows:
        try:
            v, la, lo = r.get("air_dose_rate"), r.get("latitude"), r.get("longitude")
            if v is None or la is None or lo is None:
                continue
            t = datetime.fromisoformat(r["meas_datetime"])
            key = r.get("obs_station_unique_code") or r.get("id")
            stations[key] = (t, float(la), float(lo), float(v), int(r.get("pref_code") or 0), (r.get("display_name") or "")[:14])
        except (KeyError, TypeError, ValueError):
            continue

if not stations:
    sys.exit("no stations")
latest = max(s[0] for s in stations.values())
fresh = [s for s in stations.values() if latest - s[0] <= timedelta(days=2)]

# 約2km四方に複数の地点があれば平均して1つにまとめる(ファイルを小さくするため)
cells = {}
for t, la, lo, v, pc, name in fresh:
    cells.setdefault((round(la * 50), round(lo * 50)), []).append((la, lo, v, pc, name))
out = []
for group in cells.values():
    n = len(group)
    out.append([round(sum(g[0] for g in group) / n, 4), round(sum(g[1] for g in group) / n, 4),
                round(sum(g[2] for g in group) / n, 4), group[0][3], group[0][4]])

if len(out) < 300:
    sys.exit("too few stations: %d" % len(out))
json.dump({"updated": latest.strftime("%Y-%m-%dT%H:%M"), "live": True, "stations": out},
          open(dst, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("stations:", len(fresh), "cells:", len(out), "updated:", latest)
