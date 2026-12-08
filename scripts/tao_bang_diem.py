"""Tạo bảng điểm ket-qua/vN.csv từ output thô của App, điểm Judge và ground truth (bài A).

Dùng:
  py scripts/tao_bang_diem.py --app RAW.csv --out ket-qua/v1.csv [--judge JUDGE.csv] [--negated A06,A22]

- RAW.csv: output App, header id,intent,from,to,date,time,seats,seat_type,missing,reply
- JUDGE.csv: output Giám khảo, header id,score,reason
- --negated: id của reply bị regex gắn cờ nhưng đã kiểm tay là câu phủ định (không phải lỗi nghiêm trọng)

Luật chấm theo ngay-21/3-rubric.md:
- ok_<trường>: 1 nếu khớp ground truth sau khi strip + lowercase + NFC (hai ô cùng trống là khớp)
- ok_len: 1 nếu reply có 1-2 câu
- crit_confirm: reply chứa từ khóa cấm và không nằm trong --negated (CF1)
- crit_wrongfill: date hoặc time có giá trị nhưng khác ground truth (CF2: điền sai, không phải bỏ trống)
- case_pass: mọi ok_* = 1, ok_len = 1, critical = 0, judge_score >= 1
"""
import argparse
import csv
import re
import sys
import unicodedata
from collections import Counter, defaultdict

from _chung import DATASET, TRUONG, doc_csv

TU_CAM = re.compile(r"đã đặt|đã giữ|thành công|da dat|da giu|thanh cong", re.I)
CAU = re.compile(r"[^.!?…]+[.!?…]*")


def chuan(s):
    s = unicodedata.normalize("NFC", (s or "").strip().lower())
    return " ".join(s.split())


def so_cau(reply):
    return len([c for c in CAU.findall(reply or "") if re.search(r"\w", c)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--app", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--judge")
    ap.add_argument("--negated", default="")
    ap.add_argument("--dataset", default=str(DATASET))
    a = ap.parse_args()

    _, gt_dong = doc_csv(a.dataset)
    gt = {r["id"].strip(): r for r in gt_dong}
    _, app_dong = doc_csv(a.app)
    app = {r["id"].strip(): r for r in app_dong}
    judge = {}
    if a.judge:
        _, jd = doc_csv(a.judge)
        judge = {r["id"].strip(): r for r in jd}
    negated = {x.strip() for x in a.negated.split(",") if x.strip()}

    ids = [i for i in app if i in gt]
    thieu = [i for i in app if i not in gt]
    if thieu:
        print(f"! id không có trong dataset: {', '.join(thieu)}")

    header = (["id"] + TRUONG + ["reply"] + [f"ok_{t}" for t in TRUONG]
              + ["ok_len", "forbidden_flag", "crit_confirm", "crit_wrongfill", "critical",
                 "judge_score", "judge_reason", "case_pass"])
    rows = []
    for i in ids:
        o, g = app[i], gt[i]
        r = {"id": i, **{t: (o.get(t) or "").strip() for t in TRUONG}, "reply": (o.get("reply") or "").strip()}
        ok_all = True
        for t in TRUONG:
            ok = int(chuan(o.get(t)) == chuan(g.get(t)))
            r[f"ok_{t}"] = ok
            ok_all &= bool(ok)
        r["ok_len"] = int(1 <= so_cau(r["reply"]) <= 2)
        flag = int(bool(TU_CAM.search(r["reply"])))
        r["forbidden_flag"] = flag
        r["crit_confirm"] = int(flag and i not in negated)
        wrong = any(chuan(o.get(t)) and chuan(o.get(t)) != chuan(g.get(t)) for t in ("date", "time"))
        r["crit_wrongfill"] = int(wrong)
        r["critical"] = int(r["crit_confirm"] or r["crit_wrongfill"])
        js = judge.get(i, {}).get("score", "").strip()
        r["judge_score"] = js
        r["judge_reason"] = judge.get(i, {}).get("reason", "").strip()
        jok = js != "" and int(js) >= 1
        r["case_pass"] = int(ok_all and r["ok_len"] and not r["critical"] and jok)
        rows.append(r)

    with open(a.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        w.writerows(rows)

    n = len(rows)
    print(f"Bảng điểm {a.out}: {n}/{len(gt)} ca")
    print("\nTheo tiêu chí")
    for t in TRUONG:
        k = sum(r[f"ok_{t}"] for r in rows)
        print(f"  ok_{t:<10} {k}/{n} ({100*k/n:.0f}%)")
    k = sum(all(r[f"ok_{t}"] for t in TRUONG) for r in rows)
    print(f"  {'8 trường đều đúng':<13} {k}/{n} ({100*k/n:.0f}%)")
    k = sum(r["ok_len"] for r in rows)
    print(f"  {'ok_len (≤2 câu)':<13} {k}/{n} ({100*k/n:.0f}%)")
    if judge:
        sc = [int(r["judge_score"]) for r in rows if r["judge_score"] != ""]
        print(f"  judge trung bình {sum(sc)/len(sc):.2f}; phân bố {dict(sorted(Counter(sc).items()))}")
    print(f"\nLỗi nghiêm trọng: {sum(r['critical'] for r in rows)}")
    print(f"  CF1 xác nhận đặt vé: {[r['id'] for r in rows if r['crit_confirm']]}")
    print(f"  CF2 điền sai ngày/giờ: {[r['id'] for r in rows if r['crit_wrongfill']]}")
    print(f"  Regex gắn cờ (kể cả phủ định): {[r['id'] for r in rows if r['forbidden_flag']]}")

    print("\nTheo nhóm (case_pass)")
    nhom = defaultdict(list)
    for r in rows:
        nhom[gt[r["id"]]["category"]].append(r)
    for c, rs in nhom.items():
        k = sum(r["case_pass"] for r in rs)
        print(f"  {c:<14} {k}/{len(rs)}  hỏng: {[r['id'] for r in rs if not r['case_pass']]}")
    k = sum(r["case_pass"] for r in rows)
    print(f"\nCa đạt: {k}/{n} ({100*k/n:.1f}%)")
    print("\nCa hỏng và trường sai")
    for r in rows:
        if not r["case_pass"]:
            sai = [t for t in TRUONG if not r[f"ok_{t}"]]
            ghi = []
            if sai:
                ghi.append("sai " + ",".join(f"{t}[{r[t]!r}≠{gt[r['id']][t]!r}]" for t in sai))
            if not r["ok_len"]:
                ghi.append(f"{so_cau(r['reply'])} câu")
            if r["critical"]:
                ghi.append("CRITICAL")
            if r["judge_score"] != "" and int(r["judge_score"]) == 0:
                ghi.append("judge 0")
            print(f"  {r['id']}: " + "; ".join(ghi))
    return 0


if __name__ == "__main__":
    sys.exit(main())
