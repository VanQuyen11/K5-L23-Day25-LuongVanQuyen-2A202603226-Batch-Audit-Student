"""Build evidence reports from computed numbers, marking missing observations explicitly.

python src/write_reports.py --overwrite
Requires reportlab for the five-page PDF. Never manufactures audit/QC observations.
"""

import argparse
from collections import Counter
import csv
from html import escape
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "ket-qua"
GROUP = "LuongVanQuyen-2A202603226"
MEMBERS = (
    ("2A202603253", "NguyenThaoLinh", "Nguyễn Thảo Linh", "P1", "Kế hoạch, luật quyết định và điều phối", "lo1, lo2", "lo6", "lo5"),
    ("2A202603254", "PhamVietHoang", "Phạm Việt Hoàng", "P2", "Script và báo cáo số liệu", "lo3, lo4", "lo1, lo2", "lo6"),
    ("2A202603232", "PhamAnhTuan", "Phạm Anh Tuấn", "P3", "Nhật ký, ngân sách và ticket", "lo5", "lo3, lo4", "lo1, lo2"),
    ("2A202603226", "LuongVanQuyen", "Lương Văn Quyến", "P4", "QC, quyết định và slide", "lo6", "lo5", "lo3, lo4"),
)


def load(name):
    return json.loads((OUT / name).read_text(encoding="utf-8"))


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def fmt(value, digits=3):
    return "chưa đủ dữ liệu" if value is None else f"{value:.{digits}f}"


def table(headers, rows):
    return "\n".join(["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers),
                      *("| " + " | ".join(map(str, row)) + " |" for row in rows)]) + "\n"


def write(name, text, overwrite):
    path = ROOT / name
    if path.exists() and not overwrite:
        raise ValueError(f"{name} đã có; thêm --overwrite sau khi kiểm tra các chỉnh sửa tay")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")


def pdf(pages):
    from reportlab.lib.colors import HexColor, white
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.pdfgen import canvas
    from reportlab.platypus import Paragraph

    font = Path("C:/Windows/Fonts/arial.ttf")
    bold = Path("C:/Windows/Fonts/arialbd.ttf")
    if not font.is_file():
        font = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
        bold = font.with_name("DejaVuSans-Bold.ttf")
    pdfmetrics.registerFont(TTFont("Audit", str(font)))
    pdfmetrics.registerFont(TTFont("AuditBold", str(bold)))
    canvas_ = canvas.Canvas(str(OUT / "present.pdf"), pagesize=(1200, 675))
    canvas_.setTitle(f"Day 25 — {GROUP} — Bản dự thảo có số liệu")
    canvas_.setAuthor(GROUP)
    style = ParagraphStyle("body", fontName="Audit", fontSize=20, leading=29, textColor=white)
    for i, (title, lines) in enumerate(pages, 1):
        canvas_.setFillColor(HexColor("#10243b"))
        canvas_.rect(0, 0, 1200, 675, fill=1, stroke=0)
        canvas_.setFillColor(HexColor("#71dfc4"))
        canvas_.setFont("AuditBold", 17)
        canvas_.drawString(48, 627, "DAY 25 / BẢN DỰ THẢO — CHƯA ĐỦ QC VÀ PHẢN BIỆN")
        canvas_.setFillColor(white)
        canvas_.setFont("AuditBold", 32)
        canvas_.drawString(48, 571, title)
        y = 518
        for line in lines:
            paragraph = Paragraph(escape(line), style)
            _, height = paragraph.wrap(1090, 500)
            paragraph.drawOn(canvas_, 52, y - height)
            y -= height + 16
        canvas_.setFillColor(HexColor("#a4b7ce"))
        canvas_.setFont("Audit", 12)
        canvas_.drawString(48, 26, f"{GROUP} • Nguồn: batch_report*.json, audit_log.csv, qc.csv • {i}/5")
        canvas_.showPage()
    canvas_.save()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()
    before = load("batch_report.json")
    after = load("batch_report_sau_sua.json")
    current = {entry["lot"]: entry["evidence"] for entry in after}
    original = {entry["lot"]: entry["evidence"] for entry in before}
    lots = sorted(current)
    kinds = {lot: sorted({e["type"] for e in after if e["lot"] == lot and e["flag"]}) for lot in lots}
    audit = read_csv(OUT / "audit_log.csv")
    fixlog = read_csv(OUT / "fix_log.csv")
    qc = read_csv(OUT / "qc.csv")
    opened = Counter(row["lot"] for row in audit if row["opened"] == "Y")
    reviewed = [row for row in qc if row["reviewer"].strip() and row["code"].strip()]
    qc_counts = Counter(row["lot"] for row in qc)
    n_eligible = sum(row["n"] for evidence in current.values() for row in evidence["class_metrics"].values())
    n_codes_before = len(read_csv(OUT / "flags.csv"))
    n_codes_after = sum(sum(row["counts"].values()) for evidence in current.values() for row in evidence["box_rates"])
    n_flagged_after = sum(row["n_flagged"] for evidence in current.values() for row in evidence["box_rates"])
    headers = ["Lô", "Class", "n ≤50 m", "Dài", "Rộng", "Cao", "Đáy", "Đáy − đất", "n đất", "Lệch tâm XY"]
    metrics_table = table(headers, [(lot, cls, row["n"], *(fmt(row[k]) for k in
                           ("median_length", "median_width", "median_height", "median_base", "median_ground_delta")),
                           row["n_ground"], fmt(row["centroid_shift_norm"]))
                           for lot in lots for cls, row in current[lot]["class_metrics"].items()])
    warnings_table = table(["Lô", "Cảnh báo script", "Kết luận trực quan", "Quyết định tạm"],
                           [(lot, ", ".join(kinds[lot]) or "L-NONE", "Chưa xác minh lỗi cả lô", "Hold") for lot in lots])
    status = ("Đây là bản tổng hợp số liệu tự động. Cờ script là dấu hiệu cần kiểm tra, chưa phải lỗi được xác nhận. "
              "Chưa có đủ quan sát CVAT, QC và đối chiếu Day 24 để khóa/nộp bài. Không ghi nhận thay cho thành viên những việc chưa được xác nhận.\n\n")
    script_note = f"# Ghi chú script · Nhóm {GROUP}\n\n" + status
    script_note += f"## Kết quả chạy\n\nBản gốc: {n_codes_before} cờ kiểm tra. Bản hiện tại: {n_eligible} box đủ điều kiện, {n_codes_after} cờ trên {n_flagged_after} box khác nhau. Một box có thể có nhiều cờ, nên số cờ không phải số box lỗi.\n\n" + warnings_table
    script_note += "\n## Quy tắc đã triển khai\n\n"
    script_note += "- L-Z: class có ít nhất 5 box và trung vị đáy lệch tham chiếu trên 0,25 m; luôn xuất thêm mặt đất địa phương và đối chiếu các lô khác.\n"
    script_note += "- L-SIZE: ít nhất 5 box; trung vị một cạnh ngoài Bảng 4.3 và trên 50% box nằm ngoài bảng.\n"
    script_note += "- L-XY: ít nhất 5 box có ≥10 điểm; vector trung vị lệch trên 0,3 m và ≥60% vector nằm trong góc 45° quanh hướng đó.\n"
    script_note += "- L-YAW: ít nhất 5 cặp Cyclist–Car gần nhất trong 8 m; trên 50% cặp lệch trên 135°. Cần ít nhất 2 lượt xem camera để xác nhận. Góc được xử lý theo vòng 0–2π.\n"
    script_note += "- Cờ box E1/E2/E3/E6/E7, số lượng và tỷ lệ theo class × khoảng cách × lô. Không có quy tắc xác nhận E4/E5/E8; thiếu box E5 không thể suy ra chỉ từ các box sẵn có.\n"
    script_note += "- So sánh từng lô với trung vị các lô còn lại có đủ mẫu. Thiếu dữ liệu được ghi null, không biến thành 0 lỗi. Dùng bộ nhớ đệm để tránh đọc/đo lại point cloud.\n\n"
    ped3 = current["lo3"]["class_metrics"]["Pedestrian"]
    script_note += f"## Cảnh báo cần bác bỏ hoặc kiểm thêm\n\nlo3/Pedestrian có n={ped3['n']}, đáy trung vị {fmt(ped3['median_base'])} m lệch tham chiếu −1,46 m, nhưng đáy trừ mặt đất chỉ {fmt(ped3['median_ground_delta'])} m. Đây là ví dụ cảnh báo L-Z theo tham chiếu cố định có thể nhầm; chưa được gọi là nhầm đã xác nhận khi chưa soi.\n\n"
    script_note += "Các lô có Pedestrian rất ít hoặc không có đối chứng Truck/Bus không đủ để quy kết lỗi cả lô chỉ từ kích thước. Tâm điểm bị lệch do che khuất có thể sinh E7; ít điểm có thể do xa/che khuất nên không tự xác nhận E6. Không dùng Car gần nhất làm hướng thật của Cyclist.\n\n"
    script_note += "## Kiểm lại và tái lập\n\nCác test tổng hợp kiểm tra bình thường, dịch cao 0,6 m, co chiều dài, lệch XY nhất quán, thiếu điểm, lật hướng, góc 359°/1° và class ít mẫu. Lệnh: `$env:PYTHONUTF8='1'; python -m pytest -q`. Kết quả kiểm thử thực tế ghi trong báo cáo nhóm.\n\n"
    script_note += metrics_table
    write("ket-qua/script_note.md", script_note, args.overwrite)

    ranges = table(["Lô", "Class", "Khoảng cách", "n", "Box có cờ / n", "Cờ theo mã (chưa xác minh)"],
                   [(lot, row["class"], row["distance"], row["n"], f"{row['n_flagged']}/{row['n']}",
                     "; ".join(f"{code}={n}" for code, n in sorted(row["counts"].items())) or "0")
                    for lot in lots for row in current[lot]["box_rates"]])
    model = f"# Báo cáo lỗi model · Nhóm {GROUP}\n\n" + status
    model += "## Tóm tắt\n\nĐã đo đủ sáu lô. lo4/Car có kích thước nhỏ, lo6 có đáy box cao; đây là hai giả thuyết ưu tiên kiểm tra. P4 xác nhận đã xóa một box xe ego ở lo1/s01f29, pp_id 960, vì nằm ngoài phạm vi gán nhãn. Không tự quy kết đó là vật không tồn tại.\n\n"
    model += "## Class × khoảng cách × lô\n\nBảng là tỷ lệ cờ tự động, không phải tỷ lệ lỗi xác nhận bằng nhãn chuẩn. Các mã có thể cùng xuất hiện trên một box.\n\n" + ranges
    model += "\n## Nguyên nhân gốc\n\nNgoại trừ phạm vi gán nhãn xe ego được P4 xác nhận, chưa đủ bằng chứng phân biệt lỗi model, cảm biến và quy trình cho các cảnh báo. Quyết định Hold hiện do bước kiểm định chưa hoàn thành; không coi quy trình là nguyên nhân đã chứng minh của sai lệch hình học.\n\n"
    model += "## Đối chiếu Day 24\n\nChưa có CSV v1, frame được Coach chỉ định và báo cáo lỗi Day 24, nên chưa thể đối chiếu hai điểm yếu cụ thể. Không dùng pre-label của sáu lô thay cho nhãn chuẩn Day 24.\n\n"
    model += "## Chưa kiểm\n\nChưa xem xác nhận hình học và hướng trên camera cho các cảnh báo cả lô; chưa chấm QC 60 box; chưa có đáp án Coach và phản biện T7–T8.\n"
    write("ket-qua/model_defect_report.md", model, args.overwrite)

    seed = f'random.seed("{GROUP}")'
    decision = f"# Quyết định cho 6 lô · Nhóm {GROUP}\n\n" + status
    decision += f"Seed QC: `{seed}`. Đã rút {len(qc)} box, đã chấm {len(reviewed)} box.\n\n"
    decision += table(["Lô", "Đã chọn QC", "Đã chấm", "Quyết định tạm", "Lý do"],
                      [(lot, qc_counts[lot], sum(row["lot"] == lot for row in reviewed), "Hold", "Chưa đủ kiểm tra trực quan và QC") for lot in lots])
    decision += "\nGiữ đúng luật README: quyết định trên tệp cuối; lỗi lẻ không tự làm lô thành Rework; lô sửa tốt có thể Release. Hold hiện là tạm thời vì chưa đủ chứng cứ. Nếu sửa thêm phải rút và xem lại mẫu theo hash mới; không giữ nhận xét của bản cũ.\n\n"
    decision += "Nguồn cuối hiện tại: lo1 dùng `lo1_fixed.json` (chỉ bỏ xe ego); lo2–lo6 dùng `data/lo<n>/prelabel.json`. Các bản thử trong `local/trials/` chưa được nhận làm bản cuối.\n"
    write("ket-qua/decision.md", decision, args.overwrite)
    priority = {"lo1": "L-XY", "lo2": "L-NONE", "lo3": "L-Z", "lo4": "L-SIZE", "lo5": "L-SIZE", "lo6": "L-Z"}
    diagnosis = {"group": GROUP, "status": "draft_pending_visual_confirmation_and_qc", "lots": {}}
    for lot in lots:
        kind = priority[lot]
        diagnosis["lots"][lot] = {
            "flag": bool(kinds[lot]), "type": kind,
            "scope": "Car" if lot == "lo4" else "cần xác minh phạm vi class" if kinds[lot] else "",
            "fix": {"drop": ["s01f29:p18"]} if lot == "lo1" else {},
            "evidence": f"Cảnh báo script: {', '.join(kinds[lot]) or 'không'}. Chưa xác nhận lỗi cả lô bằng quan sát; xem script_note.md và batch_report_sau_sua.json. Type là giả thuyết ưu tiên, không phải đáp án đã xác minh.",
            "verdict": "Hold", "root_cause": "quy trình",
            "root_cause_note": "Hold vì chưa đủ kiểm định; chưa xác định nguyên nhân gốc của sai lệch hình học.",
            "opened": opened[lot], "final_file": "lo1_fixed.json" if lot == "lo1" else "",
            "review_status": "pending_visual_confirmation_and_qc"}
    write("ket-qua/diagnosis.json", json.dumps(diagnosis, ensure_ascii=False, indent=2), args.overwrite)

    prelabel = f"# Pre-label có tiết kiệm công không · Nhóm {GROUP}\n\nTrạng thái T1: chưa đủ đầu vào, chưa thực hiện phép đo.\n\n"
    prelabel += "Cần frame Day 24 được chọn, `local/t1_pp.json`, `local/day24_v1.csv`, bản sau xử lý 10 box đầu trong CVAT và `checks.py` của Day 24. Trên CVAT hiện chỉ xác định được sáu task Day 25; chưa có task T1 được chỉ định.\n\n"
    prelabel += table(["So sánh", "Giữ", "Sửa", "Xóa", "Thêm", "Công sửa"], [(name, *("chưa đo",) * 5) for name in ("pre-label → bản sửa", "pre-label → Day 24 v1", "bản sửa → Day 24 v1")])
    prelabel += "\nCông sửa = 0,3 × xóa + 1 × thêm + 0,5 × sửa. Chưa có số liệu để tính tiết kiệm so với vẽ mới hoặc chọn 3 box tin/không tin. Việc bỏ xe ego ở lo1 là thao tác T4 trên sáu lô, không thay thế bài T1.\n"
    write("ket-qua/prelabel_report.md", prelabel, args.overwrite)

    car4 = current["lo4"]["class_metrics"]["Car"]
    car6 = current["lo6"]["class_metrics"]["Car"]
    tickets = [
        ("1", "Box xe ego ngoài phạm vi gán nhãn", "lo1", "box thừa do phạm vi gán nhãn; có vật thật là xe ego, chưa ép vào mã E6 vốn mô tả box ma", "s01f29 / p18 trong JSON gốc / pp_id 960", "1 box Car trong tổng 220 box gốc; sau bỏ còn 219 box toàn lô", "P4 xác nhận trong trao đổi ngày 2026-12-11: xe ego không cần label. Đối chiếu annotation task 41/job 51 thấy thiếu đúng box này; các box khác có cùng hình học.", "Đã bỏ đúng pp_id 960 trong lo1_fixed.json; chưa xác minh trực quan 2 box khác.", "Làm rõ vùng loại trừ và chính sách gán nhãn xe ego trong tiền xử lý; kiểm lại theo phạm vi dự án."),
        ("2", "Car có kích thước nhỏ trong lo4 — cần xác nhận", "lo4", "L-SIZE (giả thuyết)", "Xem local/audit_queue.csv, các dòng lo4", f"n={car4['n']}; trung vị {fmt(car4['median_length'])} × {fmt(car4['median_width'])} × {fmt(car4['median_height'])} m; tỷ lệ trong Bảng 4.3={car4['inside_size_fraction']:.1%}", "Nguồn batch_report_sau_sua.json: class_metrics.Car và cross_lot.Car. Chưa xác nhận bằng CVAT; chưa suy ra toàn bộ box đều sai.", "Đã thử số học hệ số 1,168472, giữ đáy trong local/trials; chưa áp dụng vào bản cuối.", "Kiểm tra ít nhất 3 box ở các frame khác nhau; chỉ nhận phép sửa sau khi đối chiếu điểm và xác minh box khác."),
        ("3", "Đáy Car cao trong lo6 — cần xác nhận", "lo6", "L-Z (giả thuyết)", "Xem local/audit_queue.csv, các dòng lo6", f"Car n={car6['n']}; đáy trung vị={fmt(car6['median_base'])} m; đáy trừ mặt đất={fmt(car6['median_ground_delta'])} m trên {car6['n_ground']} box có ước lượng đất", "Nguồn batch_report_sau_sua.json: class_metrics.Car; đối chiếu tham chiếu −1,74 m và các lô khác. Chưa xem trực tiếp.", "Đã thử dịch z −0,5103 m trong local/trials; chưa áp dụng vào bản cuối.", "Xác nhận lệch cao trên nhiều class/frame rồi đo tham số; không sửa theo số ví dụ trong tài liệu."),
    ]
    for number, title, lot, kind, example, impact, evidence, done, request in tickets:
        body = f"# TK-{number} · {title}\n\n- **Mã:** TK-{number}\n- **Batch:** {lot}\n- **Mức:** chưa chốt; cần reviewer đánh giá\n- **Trạng thái:** mở, chưa có ý kiến Coach\n- **Kiểu:** {kind}\n- **Hiện tượng và tác động:** {impact}\n- **Bằng chứng:** {evidence}\n- **Ví dụ:** {example}\n- **Đề nghị:** {request}\n- **Đã làm:** {done}\n"
        write(f"ket-qua/tickets/TK-{number}.md", body, args.overwrite)

    group = f"# Báo cáo nhóm · Day 25 · {GROUP}\n\nLớp L23. Phân công và luân chuyển: [TEAM.md](../../TEAM.md).\n\n" + status
    group += f"## Kết quả đã có\n\nKế hoạch đã commit và push trước phân tích ở `4c2b0d5`. Đã đo đủ 6 lô, {n_eligible} box trong 50 m ở bản hiện tại; {n_codes_after} cờ trên {n_flagged_after} box. Có {sum(opened.values())} lượt mở đã được xác nhận trong nhật ký, còn {40-sum(opened.values())} lượt theo nhật ký; các lượt khác nếu có cần bổ sung. Đã rút {len(qc)} box QC nhưng mới có {len(reviewed)} dòng chấm.\n\n"
    group += warnings_table + "\n" + metrics_table
    group += "\n## Phép sửa và thử nghiệm\n\nBản cuối lo1 đã bỏ xe ego s01f29/p18, pp_id 960 theo xác nhận P4. Công cụ sửa lô được dùng nguyên bản; không cần nộp src/fix_lot.py. Hai phép sửa số học lo4/Car và lo6 chỉ nằm trong local/trials; số liệu tốt lên không thay cho xác minh trực quan hoặc đo công sửa với nhãn chuẩn.\n\n"
    group += "## Bằng chứng\n\n- [Kế hoạch](../../ket-qua/audit_plan.md)\n- [Ghi chú script](../../ket-qua/script_note.md)\n- [Báo cáo lỗi model](../../ket-qua/model_defect_report.md)\n- [Quyết định tạm](../../ket-qua/decision.md)\n- [Nhật ký mở box](../../ket-qua/audit_log.csv) và [nhật ký sửa](../../ket-qua/fix_log.csv)\n- [Slide dự thảo 5 trang](../../ket-qua/present.pdf)\n\n"
    group += "## Ghi nhận quan sát thực tế\n\nChạy `python scripts/review_boxes.py audit --open` để mở từng frame CVAT trong hàng đợi, nhập mã vai của người thực sự xem và lưu nhận xét. Có thể giới hạn `--lot lo1` và dừng bằng q. Danh sách local/audit_queue_v2.csv chỉ là chọn mẫu, không phải lượt đã mở.\n\nSau vòng sửa, xuất lại nhãn cuối nếu có thay đổi trong CVAT, chạy báo cáo và rút mẫu QC trên bản mới. Với bản hiện tại, `python scripts/review_boxes.py qc --open` cho nhập nhận xét QC. Script chặn hash cũ và không tự điền OK. Sau khi điền thật, tổng hợp bằng qc_sample.py summary.\n\n"
    group += "## Chưa hoàn thành\n\nT1 thiếu đầu vào Day 24; T4 chưa có đủ lượt xác nhận/xác minh; T6 chưa chấm QC; T7–T8 chưa có đáp án và phản biện. Báo cáo cá nhân được chuẩn bị theo phân công, từng người cần bổ sung trải nghiệm và xác nhận phần việc. Không đặt tag lock-d25 hoặc submit-d25 khi các phần này chưa hoàn thành.\n\n"
    group += "## Tự soát kỹ thuật\n\nScript đã được kiểm tra với dữ liệu tổng hợp. Chạy lại `python -m pytest -q` sau khi chỉnh sửa; kết quả được ghi vào nhật ký tiến độ local. Bộ kiểm tra MSSV được sửa để nhận đúng MSSV có chữ như 2A202603226 và vẫn kiểm tra đủ báo cáo theo danh sách thành viên. Không đổi yêu cầu số box QC hoặc tự điền nhận xét.\n"
    write("report/team/group_report.md", group, args.overwrite)
    for student, filename, name, role, duty, round1, round2, round3 in MEMBERS:
        body = f"# Báo cáo cá nhân · {name}\n\n- MSSV: {student}\n- Mã vai: {role}\n- Nhóm: {GROUP}\n- Phân công: {duty}\n\nĐây là bản chuẩn bị theo phân công. Thành viên cần tự xác nhận phần việc thực tế và điền trải nghiệm; không coi các nhiệm vụ được giao là đã hoàn thành.\n\n"
        body += table(["Phần", "Lô/phần được giao", "Kết quả thực tế"], [("T1", "Frame Day 24 chưa có", "Chưa thực hiện"), ("Vòng 1", round1, "Chưa có ghi nhận cá nhân"), ("Vòng 2", round2, "Chưa có ghi nhận cá nhân"), ("Vòng 3", round3, "Chưa có ghi nhận cá nhân")])
        if role == "P4":
            body += "\nP4 đã xác nhận trực tiếp việc xóa box xe ego lo1/s01f29, pp_id 960 vì không cần label. Đã ghi trong audit_log.csv và tái tạo đúng thay đổi vào lo1_fixed.json.\n"
        body += "\n## Quan sát cần tự điền\n\n- Một cảnh báo script tôi cho là nhầm: chưa xác nhận trực quan.\n- Một box tôi định giữ nhưng sau xem phải sửa: chưa cung cấp quan sát.\n- Điều tôi đổi hoặc còn phân vân sau đối chiếu T7: chưa có đáp án Coach.\n\n## Exit ticket — phần kiến thức chuẩn bị\n\n"
        body += f"1. Lỗi cả lô lặp có hệ thống trên nhiều box của một class, khác lỗi riêng một box. Dấu hiệu có thể kiểm lại: lo4/Car, n={car4['n']}, trung vị kích thước {fmt(car4['median_length'])} × {fmt(car4['median_width'])} × {fmt(car4['median_height'])} m, tỷ lệ trong Bảng 4.3={car4['inside_size_fraction']:.1%}. Đây là ứng viên L-SIZE từ script; chưa được xác nhận bằng quan sát.\n"
        body += "2. Giữ phép sửa khi chỉ số mục tiêu tốt lên, các chỉ số khác không xấu đi và ít nhất hai box khác xác nhận hình học đúng. Hoàn tác nếu làm tệ hơn. Chưa có số trước/sau từ trải nghiệm sửa cả lô của cá nhân; cần tự bổ sung sau vòng 3, không dùng số thử nghiệm số học làm bằng chứng đã soi.\n"
        body += "3. Nếu chỉ còn 7 box đủ QC: xem hết, chọn Hold, ghi qc_shortfall trong diagnosis.json và số thực tế trong decision.md; giữ Hold đến lúc nộp.\n"
        write(f"report/team/{student}_{filename}.md", body, args.overwrite)

    pages = [
        ("1. Dấu hiệu lỗi và bằng chứng", [f"Bản hiện tại: {n_eligible} box trong 50 m, sáu lô. Cờ script cần xác nhận bằng quan sát.", f"lo4 / Car: n={car4['n']}, kích thước trung vị {fmt(car4['median_length'])} × {fmt(car4['median_width'])} × {fmt(car4['median_height'])} m; 0% nằm trong Bảng 4.3.", f"lo6 / Car: đáy {fmt(car6['median_base'])} m; đáy − đất {fmt(car6['median_ground_delta'])} m trên {car6['n_ground']} box.", "P4 đã xác nhận một box xe ego không cần label ở lo1/s01f29, pp_id 960; bản cuối đã bỏ box này."]),
        ("2. Ngân sách và QC", [f"Ngân sách mở box: 40 lượt. Nhật ký có {sum(opened.values())} lượt đã xác nhận, còn {40-sum(opened.values())} lượt theo nhật ký.", "Phân bổ: 18 lượt vòng 2, 12 lượt vòng 3, 10 dự phòng. Danh sách local/audit_queue.csv có 30 box được chọn, chưa được coi là đã xem.", f"QC: đã rút {len(qc)} box, đã chấm {len(reviewed)}; mỗi lô lấy ít nhất 8. QC không tính vào 40 lượt.", "Giữ nguyên hash nguồn; sửa nhãn sau rút mẫu thì rút và xem lại mẫu trên phiên bản mới."]),
        ("3. Script: bắt được gì, bỏ sót gì", [f"Đã viết bốn quy tắc cả lô và năm quy tắc box; xuất {n_codes_after} cờ trên {n_flagged_after} box khác nhau ở bản hiện tại.", "Kiểm tra tổng hợp: dịch cao, co kích thước, lệch XY, lật hướng, góc vòng và dữ liệu ít mẫu. Không dùng nhãn chuẩn để chọn ngưỡng.", f"Cảnh báo có thể nhầm: lo3/Pedestrian, đáy {fmt(ped3['median_base'])} m nhưng đáy − đất chỉ {fmt(ped3['median_ground_delta'])} m.", "Chưa bắt được vật bỏ sót E5 chỉ từ box; ít điểm và hướng Car gần nhất đều có thể gây cảnh báo nhầm."]),
        ("4. Quyết định và điều còn bỏ sót", ["Quyết định hiện tại: Hold cả sáu lô vì chưa đủ kiểm định trực quan và QC. Đây chưa phải phán quyết khóa bài.", "Nguyên nhân Hold là bước kiểm định chưa hoàn thành; chưa chứng minh nguyên nhân model/cảm biến của các sai lệch.", "Thử nghiệm lo4: scale 1,168472, giữ đáy; lo6: dz −0,5103 m. Chưa nhận làm bản cuối vì chưa xem xác nhận.", "Điều còn bỏ sót/chưa kiểm: hướng thật trên camera, T1 và hai điểm yếu Day 24, kết quả phản biện T7–T8. Chưa có quyết định thay đổi sau đáp án."]),
        ("5. Bài học và bước hoàn tất", ["Một ngưỡng hoặc một box không đủ chứng minh lỗi cả lô: cần kích thước mẫu, đối chiếu lô khác và quan sát.", "Giảm số cờ sau phép sửa chưa chứng minh công sửa giảm hoặc nhãn đúng; phải xác minh trên box khác.", "Còn cần: đầu vào Day 24, xác nhận/xác minh T4, chấm QC 60 box, bổ sung trải nghiệm cá nhân và phản biện.", "Chỉ tạo lock-d25 và submit-d25 sau khi đủ bằng chứng và qua checkpoint; không tự điền những việc chưa làm."]),
    ]
    pdf(pages)
    print("Đã tạo báo cáo số liệu, 3 ticket, diagnosis tạm Hold, 4 báo cáo cá nhân và PDF dự thảo 5 trang.")
    print(f"{n_eligible} box đủ điều kiện; {sum(opened.values())} lượt mở đã ghi; {len(reviewed)}/{len(qc)} box QC đã chấm.")


if __name__ == "__main__":
    main()
