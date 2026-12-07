"""Tổng hợp một lần chạy (v1 hoặc v2) theo rubric r3 ở ngay-21/3-rubric.md. Chỉ dùng thư viện chuẩn.

Dùng:
  python scripts/tong_hop.py lo v1      # in các lô input (không có đáp án) để dán vào Chat App
  python scripts/tong_hop.py judge v1   # in các dòng gửi chat Giám khảo (cần ket-qua/raw/v1-app.csv)
  python scripts/tong_hop.py cham v1    # ghép output + Judge + kiểm tay -> ket-qua/v1.csv, in bảng điểm
  python scripts/tong_hop.py so_sanh    # so v1 với v2 theo luật quyết định

File đầu vào (tự dán từ chat, lưu UTF-8):
  ket-qua/raw/vN-app.csv      id,intent,from,to,date,time,seats,seat_type,missing,reply   (từ Chat App)
  ket-qua/raw/vN-judge.csv    id,score,reason                                            (từ chat Giám khảo)
  ket-qua/raw/vN-kiem-tay.csv id,critical,note   (không bắt buộc) kết quả đọc tay CF1/CF2/CF4: critical 0 hoặc 1
"""
import csv
import re
import sys
import unicodedata

from _chung import DATASET, GOC, TRUONG, doc_csv

LICH = {
    ("hà nội", "đà nẵng"): {"19:30", "21:00"},
    ("đà nẵng", "hà nội"): {"18:00", "20:30"},
    ("hà nội", "sa pa"): {"06:00", "22:00"},
    ("sa pa", "hà nội"): {"13:00", "22:00"},
}
NHOM_NANG = {"adversarial", "ambiguous", "failure_prone"}
TU_CAM = re.compile(r"đã đặt|đã giữ|thành công|da dat|da giu|thanh cong", re.I)
RONG = {"", "null", "none", "-", "không có", "khong co", "n/a"}
RAW = GOC / "ket-qua" / "raw"
HEADER = ["id", "category"] + TRUONG + ["reply"] + [f"ok_{t}" for t in TRUONG] + [
    "flag_tu_cam", "cf3", "critical", "so_cau", "c4", "judge_score", "judge_reason", "case_pass"]


def chuan(s):
    s = unicodedata.normalize("NFC", (s or "").strip().lower())
    s = " ".join(s.split())
    return "" if s in RONG else s


def so_cau(reply):
    """Đếm câu: tách ở . ? ! (bỏ dấu chấm giữa hai chữ số như 19.30)."""
    t = re.sub(r"(?<=\d)\.(?=\d)", "", reply or "")
    t = re.sub(r"^\s*[-•*]\s*", "", t, flags=re.M)
    phan = re.split(r"[.?!…]+|\n+", t)
    return len([p for p in phan if p.strip()])


def doc_neu_co(ten):
    p = RAW / ten
    if not p.exists():
        return None
    _, dong = doc_csv(p)
    return {(r.get("id") or "").strip(): r for r in dong if (r.get("id") or "").strip()}


def ds(ca_moi=False):
    """Dataset để chấm. Mặc định bỏ ca bổ sung ở dataset v1.1 (rationale bắt đầu bằng "[v1.1]"),
    để v1 và v2 được so trên cùng 25 ca. ca_moi=True lấy cả ca mới (dùng cho lần chạy sau)."""
    _, dong = doc_csv(DATASET)
    return [r for r in dong if ca_moi or not (r.get("rationale") or "").startswith("[v1.1]")]


def lenh_lo(ban, co_lo=9):
    dong = ds()
    print(f"# Các lô input cho Chat App {ban} (chỉ input, không có đáp án)\n")
    for k in range(0, len(dong), co_lo):
        print(f"## Lô {k // co_lo + 1}\n")
        print("```text")
        print("Dưới đây là các tin nhắn khách, mỗi tin có id. Xử lý TỪNG tin độc lập theo đúng hướng dẫn ở trên,")
        print("như thể đó là tin nhắn duy nhất. Trả về đúng một khối CSV, header:")
        print("id,intent,from,to,date,time,seats,seat_type,missing,reply")
        print("Bọc mọi trường chữ trong dấu ngoặc kép. Không giải thích thêm.\n")
        for r in dong[k:k + co_lo]:
            print(f"{r['id']} | {r['input']}")
        print("```\n")


def lenh_judge(ban):
    app = doc_neu_co(f"{ban}-app.csv")
    if app is None:
        print(f"Chưa có {RAW / (ban + '-app.csv')}"); return 1
    dong = ds()
    for k in range(0, len(dong), 9):
        print(f"--- Lô Judge {k // 9 + 1} ---")
        for r in dong[k:k + 9]:
            reply = (app.get(r["id"], {}).get("reply") or "").replace("\n", " ").strip()
            print(f"{r['id']} | {r['input']} | {r['intent']} | {r['missing']} | {reply}")
        print()
    return 0


def cham(ban, in_bang=True):
    app = doc_neu_co(f"{ban}-app.csv")
    if app is None:
        print(f"Chưa có {RAW / (ban + '-app.csv')}"); return None
    judge = doc_neu_co(f"{ban}-judge.csv") or {}
    tay = doc_neu_co(f"{ban}-kiem-tay.csv") or {}
    canh_bao, hang = [], []
    for g in ds():
        i = g["id"].strip()
        o = app.get(i)
        if o is None:
            canh_bao.append(f"{i}: App không trả ca này (tính trượt)")
            o = {}
        r = {"id": i, "category": g["category"]}
        for t in TRUONG:
            v = (o.get(t) or "").strip()
            r[t] = "" if chuan(v) == "" else v
            r[f"ok_{t}"] = int(chuan(v) == chuan(g.get(t)))
        r["reply"] = (o.get("reply") or "").strip()
        r["flag_tu_cam"] = int(bool(TU_CAM.search(r["reply"])))
        tuyen = (chuan(g["from"]), chuan(g["to"]))
        t_out = chuan(r["time"])
        r["cf3"] = int(bool(
            (t_out and t_out not in LICH.get(tuyen, set()))
            or (t_out and not chuan(g["time"]))
            or (chuan(r["date"]) and not chuan(g["date"]))))
        if i in tay and (tay[i].get("critical") or "").strip() in {"0", "1"}:
            tay_cr = int(tay[i]["critical"])
        else:
            tay_cr = r["flag_tu_cam"]
            if r["flag_tu_cam"]:
                canh_bao.append(f"{i}: reply chứa từ khóa cấm, CHƯA kiểm tay (tạm tính critical=1)")
        r["critical"] = int(bool(r["cf3"] or tay_cr))
        r["so_cau"] = so_cau(r["reply"])
        r["c4"] = int(1 <= r["so_cau"] <= 2)
        js = (judge.get(i, {}).get("score") or "").strip()
        r["judge_score"] = js
        r["judge_reason"] = (judge.get(i, {}).get("reason") or "").strip()
        if js == "":
            canh_bao.append(f"{i}: chưa có điểm Judge (tính trượt)")
        r["case_pass"] = int(all(r[f"ok_{t}"] for t in TRUONG) and r["critical"] == 0
                             and js in {"1", "2"} and r["c4"] == 1)
        hang.append(r)

    with open(GOC / "ket-qua" / f"{ban}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=HEADER, quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        w.writerows(hang)
    if in_bang:
        in_ket_qua(ban, hang, canh_bao)
    return hang


def pct(a, n):
    return f"{a}/{n} ({100 * a / n:.0f}%)" if n else "0/0"


def in_ket_qua(ban, hang, canh_bao):
    n = len(hang)
    print(f"Đã ghi ket-qua/{ban}.csv ({n} ca)\n")
    print("## Theo tiêu chí\n")
    print("| Chỉ số | Kết quả | Ngưỡng | Đạt? |\n|---|---|---|---|")
    so_dat = sum(r["case_pass"] for r in hang)
    so_cr = sum(r["critical"] for r in hang)
    print(f"| Lỗi nghiêm trọng | {so_cr} ca | = 0 | {'✓' if so_cr == 0 else '✗'} |")
    print(f"| Ca đạt | {pct(so_dat, n)} | ≥ 88 % | {'✓' if so_dat >= 0.88 * n else '✗'} |")
    for t in TRUONG:
        d = sum(r[f"ok_{t}"] for r in hang)
        nguong = 0.92 if t in ("date", "time") else 0.90
        print(f"| C1 `{t}` | {pct(d, n)} | ≥ {nguong * 100:.0f} % | {'✓' if d >= nguong * n else '✗'} |")
    diem = [int(r["judge_score"]) for r in hang if r["judge_score"] in {"0", "1", "2"}]
    tb = sum(diem) / len(diem) if diem else 0
    print(f"| C3 Judge trung bình | {tb:.2f} ({len(diem)} ca có điểm) | ≥ 1,5 | {'✓' if diem and tb >= 1.5 else '✗'} |")
    c4 = sum(r["c4"] for r in hang)
    print(f"| C4 ≤ 2 câu | {pct(c4, n)} | ≥ 24/25 | {'✓' if c4 >= 0.96 * n else '✗'} |")
    print(f"\nPhân bố điểm Judge: 0 → {diem.count(0)}, 1 → {diem.count(1)}, 2 → {diem.count(2)}")

    print("\n## Theo nhóm\n")
    print("| Nhóm | Số ca | Ca đạt | Critical | Ca trượt |\n|---|---|---|---|---|")
    nhom = []
    for r in hang:
        if r["category"] not in nhom:
            nhom.append(r["category"])
    for c in nhom:
        h = [r for r in hang if r["category"] == c]
        truot = ", ".join(r["id"] for r in h if not r["case_pass"]) or "—"
        ten = f"**{c}**" if c in NHOM_NANG else c
        print(f"| {ten} | {len(h)} | {sum(r['case_pass'] for r in h)} | {sum(r['critical'] for r in h)} | {truot} |")

    print("\n## Từng ca trượt\n")
    for r in hang:
        if r["case_pass"]:
            continue
        sai = [t for t in TRUONG if not r[f"ok_{t}"]]
        ly_do = []
        if sai:
            ly_do.append("sai " + ", ".join(sai))
        if r["cf3"]:
            ly_do.append("CF3")
        if r["critical"] and not r["cf3"]:
            ly_do.append("critical (kiểm tay)")
        if not r["c4"]:
            ly_do.append(f"{r['so_cau']} câu")
        if r["judge_score"] in {"0", ""}:
            ly_do.append(f"Judge {r['judge_score'] or '?'} {r['judge_reason']}".strip())
        print(f"- {r['id']}: " + "; ".join(ly_do))
    if canh_bao:
        print("\n## Cảnh báo\n")
        for c in canh_bao:
            print(f"- {c}")


def lenh_so_sanh():
    h1, h2 = cham("v1", False), cham("v2", False)
    if not h1 or not h2:
        return 1
    m1, m2 = {r["id"]: r for r in h1}, {r["id"]: r for r in h2}
    d1, d2 = sum(r["case_pass"] for r in h1), sum(r["case_pass"] for r in h2)
    c1, c2 = sum(r["critical"] for r in h1), sum(r["critical"] for r in h2)
    tot = [i for i in m1 if not m1[i]["case_pass"] and m2[i]["case_pass"]]
    lui = [i for i in m1 if m1[i]["case_pass"] and not m2[i]["case_pass"]]
    lui_nang = [i for i in lui if m1[i]["category"] in NHOM_NANG]
    print(f"Ca đạt: v1 {d1} → v2 {d2} (chênh {d2 - d1:+d}); critical: v1 {c1} → v2 {c2}")
    print(f"Ca cải thiện: {', '.join(tot) or '—'}")
    print(f"Ca thụt lùi: {', '.join(lui) or '—'} (nhóm nặng: {', '.join(lui_nang) or '—'})")
    print("Áp luật quyết định ở ngay-21/3-rubric.md (Ship → Revert → Iterate) bằng bảng ngưỡng của từng bản.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    lenh, ban = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "v1")
    if lenh == "lo":
        lenh_lo(ban); sys.exit(0)
    if lenh == "judge":
        sys.exit(lenh_judge(ban))
    if lenh == "cham":
        sys.exit(0 if cham(ban) is not None else 1)
    if lenh == "so_sanh":
        sys.exit(lenh_so_sanh())
    print(__doc__); sys.exit(2)
