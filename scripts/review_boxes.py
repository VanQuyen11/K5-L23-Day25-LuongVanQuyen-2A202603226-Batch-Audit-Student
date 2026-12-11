"""Guide actual CVAT observations and save only the answers the reviewer enters.

python scripts/review_boxes.py audit --open
python scripts/review_boxes.py qc --open
Open the listed box in CVAT before confirming an observation. q stops safely.
"""

import argparse
import csv
import json
from pathlib import Path
import sys
import webbrowser

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from labkit.qc_contract import FIELDS, LOTS, population, valid_reviews

AUDIT_FIELDS = "lot,frame,box_id,class,pass,reviewer,opened,code,level,scope,fixed,note".split(",")
CODES = {"OK", *(f"E{i}" for i in range(1, 9))}


def read_rows(path):
    if not path.is_file():
        return []
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def save(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def answer(prompt, choices):
    while True:
        value = input(prompt).strip()
        if value.lower() == "q":
            raise KeyboardInterrupt
        for choice in choices:
            if value.upper() == choice.upper():
                return choice
        print("Chọn một trong:", ", ".join(choices), "hoặc q để dừng.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("audit", "qc"))
    parser.add_argument("--open", action="store_true", help="mở URL CVAT bằng trình duyệt trên máy")
    parser.add_argument("--lot", choices=LOTS, action="append")
    parser.add_argument("--queue", type=Path, default=ROOT / "local/audit_queue_v2.csv")
    args = parser.parse_args()
    files = {lot: ROOT / "ket-qua" / f"{lot}_fixed.json" if (ROOT / "ket-qua" / f"{lot}_fixed.json").is_file()
             else ROOT / "data" / lot / "prelabel.json" for lot in LOTS}
    eligible = set(population(files))
    hashes = {row[0]: row[4] for row in eligible}
    docs = {lot: json.loads(path.read_text(encoding="utf-8"))["frames"] for lot, path in files.items()}
    queue = read_rows(args.queue)
    audit_path, qc_path = ROOT / "ket-qua/audit_log.csv", ROOT / "ket-qua/qc.csv"
    audit, qc = read_rows(audit_path), read_rows(qc_path)
    if args.mode == "audit" and not queue:
        parser.error("Chưa có hàng đợi; chạy python src/prepare_review.py --out local/audit_queue_v2.csv")
    reviewed = {(r["lot"], r["frame"], r["box_id"]) for r in valid_reviews(qc, eligible)}
    source = queue if args.mode == "audit" else qc
    try:
        reviewer = answer("Mã vai của người đang trực tiếp xem (P1/P2/P3/P4): ", ("P1", "P2", "P3", "P4"))
        for row in source:
            lot = row["lot"]
            if args.lot and lot not in args.lot:
                continue
            identity = (lot, row["frame"], row["box_id"])
            if args.mode == "qc" and identity in reviewed:
                continue
            if args.mode == "audit" and any(r.get("code") in CODES and tuple(r.get(k, "") for k in ("lot", "frame", "box_id", "pass")) == (*identity, row["pass"]) for r in audit):
                continue
            if row.get("lot_sha256") != hashes.get(lot):
                print(lot, ": nguồn đã thay đổi; dừng để rút/chọn lại mẫu.")
                return 1
            if args.mode == "audit" and sum(r["opened"] == "Y" for r in audit) >= 40:
                print("Đã đủ 40 lượt mở. Không mở thêm box ngoài lượt QC riêng.")
                return 1
            frame = row["frame"]
            box = docs[lot][frame][int(row["box_id"][1:]) - 1]
            index = sorted(docs[lot]).index(frame)
            task, job = 40 + int(lot[2:]), 50 + int(lot[2:])
            url = f"http://localhost:8080/tasks/{task}/jobs/{job}?frame={index}"
            print(f"\n{args.mode.upper()} | {lot} | {frame} | {row['box_id']} | {box['label']} | pp_id={box.get('pp_id', 'không có; tìm theo tọa độ')}")
            print(f"Tâm: ({box['x']:.3f}, {box['y']:.3f}, {box['z']:.3f}); URL: {url}")
            if args.mode == "audit":
                print("Vòng:", row["pass"], "| mã vai được phân:", row["assigned_reviewer"], "| cờ gợi ý:", row["candidate_codes"] or "không")
            if args.open:
                webbrowser.open(url)
            if answer("Bạn đã mở và xem đúng box này? (Y/N/q): ", ("Y", "N")) == "N":
                continue
            if args.mode == "audit":
                recorded = dict.fromkeys(AUDIT_FIELDS, "")
                recorded.update(lot=lot, frame=frame, box_id=row["box_id"], reviewer=reviewer,
                                **{"class": row["class"], "pass": row["pass"]}, opened="Y")
                audit.append(recorded)
                save(audit_path, AUDIT_FIELDS, audit)  # preserve a real opening even if interrupted later
            code = answer("Kết quả (OK hoặc E1..E8; q để dừng): ", CODES)
            level = "" if code == "OK" else answer("Mức lỗi (nang/chinh/nhe): ", ("nang", "chinh", "nhe"))
            note = input("Bằng chứng quan sát/ghi chú: ").strip()
            if args.mode == "audit":
                fixed = answer("Đã sửa box này trong CVAT? (Y/N): ", ("Y", "N"))
                recorded.update(code=code, level=level, note=note, scope="box", fixed=fixed)
                save(audit_path, AUDIT_FIELDS, audit)
            else:
                row.update(reviewer=reviewer, code=code, level=level, note=note)
                save(qc_path, FIELDS, qc)
                reviewed.add(identity)
            print("Đã lưu quan sát thực tế.")
    except KeyboardInterrupt:
        print("\nĐã dừng; các dòng đã lưu được giữ nguyên.")
        return 0
    print("Đã xử lý hết danh sách được chọn. Dòng bỏ qua vẫn chưa được chấm.")
    if args.mode == "audit":
        print("Nếu đã sửa trong CVAT: xuất lại nhãn cuối và rút mẫu QC mới trước khi chạy lượt QC.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
