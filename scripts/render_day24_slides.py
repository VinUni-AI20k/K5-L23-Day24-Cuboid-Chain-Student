"""Render the five Day 24 replay slides as a PDF from the local results."""

import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.figure import Figure
from matplotlib.font_manager import FontProperties
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parents[1] / "ket-qua"
INK = "#112842"
MUTED = "#45617c"
BLUE = "#15599e"
TEAL = "#087d73"
RULE = "#d9e4f0"
BG = "#f5f8fc"
AMBER = "#8d4c11"


def load_json(name):
    return json.loads((OUT / name).read_text(encoding="utf-8"))


def load_csv(name):
    with (OUT / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write(ax, x, y, value, size=18, color=INK, bold=False, align="left"):
    font = FontProperties(family="DejaVu Sans", weight="bold" if bold else "normal")
    ax.text(x, y, value, color=color, fontsize=size, fontproperties=font, ha=align, va="center")


def panel(ax, x, y, w, h, fill="white", border=RULE):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.008,rounding_size=0.015",
                                facecolor=fill, edgecolor=border, linewidth=0.9))


def slide(number, section, title, subtitle, sources):
    fig = Figure(figsize=(13.33, 7.5), facecolor=BG)
    ax = fig.add_axes((0, 0, 1, 1), xlim=(0, 1), ylim=(0, 1), frameon=False)
    ax.set_axis_off()
    write(ax, 0.065, 0.94, f"DAY 24  /  {section.upper()}", 12, BLUE, True)
    write(ax, 0.065, 0.85, title, 32, INK, True)
    write(ax, 0.065, 0.775, subtitle, 14, MUTED)
    ax.plot([0.065, 0.935], [0.108, 0.108], color=RULE)
    write(ax, 0.065, 0.066, f"999DoaHong   ·   MÔ PHỎNG LIDAR   ·   {sources}", 10, MUTED)
    write(ax, 0.935, 0.066, f"{number:02} / 05", 11, BLUE, True, "right")
    return fig, ax


def table(ax, columns, data, start=0.666, row_height=0.075, size=14, x=0.07, width=0.86):
    height = (len(data) + 1) * row_height
    panel(ax, x, start - height, width, height)
    for n, row in enumerate([tuple(label for label, _ in columns), *data]):
        y = start - (n + 0.5) * row_height
        if n:
            ax.plot([x + 0.012, x + width - 0.012],
                    [start - n * row_height] * 2, color=RULE, linewidth=0.7)
        for value, (_, pos) in zip(row, columns):
            write(ax, x + width * pos, y, str(value), size, BLUE if n == 0 else INK,
                  n == 0 or pos == columns[0][1])


def stat(ax, x, value, label):
    panel(ax, x, 0.51, 0.263, 0.155)
    write(ax, x + 0.02, 0.607, str(value), 29, BLUE, True)
    write(ax, x + 0.02, 0.55, label, 13, MUTED)


def pct(n, d):
    return f"{100 * n / d:.2f}%".replace(".", ",") if d else "—"


def main():
    summary = load_json("replay_summary.json")
    parts = summary["parts"]
    r1 = load_csv("schedule.csv")
    r2 = load_csv("schedule_r2.csv")
    evals = [load_json(f"script_eval_r{n}.json") for n in (1, 2)]
    sample = load_csv("qc5.csv")
    scan = load_csv("qc5-frames.csv")
    n_scanned = sum(row["trang_thai"] == "quet_lidar" for row in scan)
    findings = sum(row["trang_thai"] == "cho_phan_xu" for row in scan)
    severe_omissions = [row for row in scan if row["trang_thai"] == "xac_minh"
                        and row["ma_loi"] == "E5" and row["muc"] == "nang"]
    decision = "Rework" if severe_omissions else "Hold"
    total = sum(part["boxes"] for part in parts.values())
    scope = sum(part["scope"] for part in parts.values())
    l1 = parts["L1"]
    cost = 0.3 * l1["deleted"] + 0.5 * l1["edited"] + l1["added"]
    saving = 100 * (1 - cost / l1["boxes"])
    fmt_cost = str(round(cost, 1)).replace(".", ",")
    fmt_saving = str(round(saving, 1)).replace(".", ",")

    with PdfPages(OUT / "present.pdf", metadata={"Title": "Day 24 · 999DoaHong · Mô phỏng LiDAR",
                                               "Subject": f"Báo cáo mô phỏng và quyết định QC5 {decision}"}) as pdf:
        fig, ax = slide(1, "Gói frame", "Từ pre-label đến lô 24 frame",
                        "Seed 24 chọn bốn đoạn, mỗi đoạn gồm sáu frame liên tiếp.",
                        "session.md · replay_summary.json")
        stat(ax, 0.07, n_scanned, "frame trong 4 phần việc")
        stat(ax, 0.37, total, "hộp trong bộ K2 vòng 2")
        stat(ax, 0.67, scope, "hộp có tâm trong 50 m")
        table(ax, [("Ví dụ L1", .03), ("Giữ", .34), ("Sửa", .48), ("Xóa", .62), ("Thêm", .76)],
              [("r0 → v1", l1["kept"], l1["edited"], l1["deleted"], l1["added"])],
              start=.433, row_height=.074)
        write(ax, .075, .202, f"Chi phí L1  {fmt_cost} / {l1['boxes']} đơn vị   ·   Tiết kiệm {fmt_saving}%",
              17, TEAL, True)
        pdf.savefig(fig)

        fig, ax = slide(2, "Dây chuyền", "Hai lượt kiểm, đổi vai ở vòng 2",
                        "Bốn tác giả giữ nguyên phần việc và frame. Hai người kiểm đổi chỗ.",
                        "schedule.csv · schedule_r2.csv")
        for x, label in ((.075, "T  ·  Tác giả"), (.39, "K1  ·  Kiểm đầu"), (.705, "K2  ·  Kiểm lại")):
            panel(ax, x, .584, .22, .098)
            write(ax, x + .11, .631, label, 15, BLUE, True, "center")
        for x in (.34, .655):
            write(ax, x, .631, "→", 26, TEAL, True, "center")
        table(ax, [("Phần", .03), ("T", .23), ("K1 / K2 vòng 1", .41), ("K1 / K2 vòng 2", .70)],
              [(first["lat"], first["T"], f'{first["K1"]} / {first["K2"]}',
                f'{second["K1"]} / {second["K2"]}') for first, second in zip(r1, r2)],
              start=.509, row_height=.060)
        write(ax, .075, .157, "20 snapshot được dựng lại từ 4 bản T và dữ liệu LiDAR.", 14, MUTED)
        pdf.savefig(fig)

        fig, ax = slide(3, "Cải thiện", "Lệch đáy giảm từ 5/90 xuống 2/90",
                        "Hai vòng dùng cùng tập hộp có nền đo được và cùng ngưỡng E2 là 0,30 m.",
                        "member_report_v0.md · member_report_v1.md")
        table(ax, [("Phần", .035), ("Hộp đo được", .26), ("E2 sau K2 vòng 1", .50),
                   ("E2 sau K2 vòng 2", .755)],
              [(part, row["measured"], row["r1_e2"], row["r2_e2"]) for part, row in parts.items()],
              start=.68, row_height=.075)
        panel(ax, .07, .177, .86, .07, "#e6f4f0", "#d0ebe4")
        write(ax, .095, .212, "L3  ·  Căn đáy 5 hộp qua hai vòng. Sau K2 vòng 2 còn 1/26 ca.", 15, TEAL, True)
        pdf.savefig(fig)

        fig, ax = slide(4, "Script", "R_DAY có ca khớp audit",
                        "Sáu luật chạy trên tám snapshot T/K1 mỗi vòng.",
                        "script_eval_r1.json · script_eval_r2.json")
        metrics = []
        for n, e in enumerate(evals, 1):
            hit, audit, flags = e["khop"], e["audit_so_duoc"], e["co"]
            metrics.append((f"Vòng {n}", f"{hit}/{audit}", pct(hit, audit), f"{hit}/{flags}  ·  {pct(hit, flags)}"))
        table(ax, [("Đầu vào", .03), ("Khớp / audit", .24), ("Recall", .47), ("Precision tối thiểu", .66)],
              metrics, start=.68, row_height=.085)
        panel(ax, .07, .205, .86, .143)
        write(ax, .095, .302, "Ví dụ bỏ sót  ·  L3 s01f47 #248", 17, BLUE, True)
        write(ax, .095, .253, "Đáy lệch −0,350 m theo 63 ô nền cục bộ. R_DAY không gắn cờ.", 14, MUTED)
        pdf.savefig(fig)

        fig, ax = slide(5, "Nghiệm thu", f"{decision} · QC5 trên bộ K2 mô phỏng",
                        "Mẫu 60 hộp, chia 15 mỗi phần việc và dùng seed 24.",
                        "decision.md · qc5.csv · qc5-frames.csv · gold_report.md")
        stat(ax, .07, len(sample), "hộp chờ xác nhận")
        stat(ax, .37, n_scanned, "frame sàng lọc bằng LiDAR")
        stat(ax, .67, findings, "ứng viên E5 chờ phân xử")
        panel(ax, .07, .207, .86, .229, "#fdf4e7", "#efdcc1")
        if severe_omissions:
            cases = "  ·  ".join(f"{row['frame']} ({row['dist_m'].replace('.', ',')} m)" for row in severe_omissions)
            write(ax, .095, .373, f"{len(severe_omissions)} ca E5 nặng xác minh bằng camera và LiDAR.", 18, AMBER, True)
            write(ax, .095, .315, cases, 14, INK)
        else:
            write(ax, .095, .373, "Còn ca chờ phân xử bằng camera và LiDAR.", 18, AMBER, True)
        write(ax, .095, .263, "533 cặp đối chiếu với bản tác giả. F1 Gold chờ Coach.", 14, INK)
        pdf.savefig(fig)


if __name__ == "__main__":
    main()
