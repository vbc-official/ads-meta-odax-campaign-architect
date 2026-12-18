#!/usr/bin/env python3
"""Python runner and input validator for ads-meta-odax-campaign-architect."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "126",
  "slug": "ads-meta-odax-campaign-architect",
  "title": "Thiết lập cấu trúc Meta Ads ODAX v24.0 (ABO và CBO)",
  "description": "Hướng dẫn thiết kế và triển khai cấu trúc chiến dịch Meta Ads chuẩn ODAX v24.0 (Sales, Leads, Engagement, Traffic), phân bổ ngân sách ABO/CBO hợp lý để thoát giai đoạn máy học nhanh và tối ưu CPA/ROAS.",
  "category": "Quảng cáo Trả phí Đa kênh (Paid Ads & Growth)",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Mục tiêu kinh doanh & Funnel",
      "detail": "Bán hàng trực tiếp trên Web/Shop, thu Lead điền form, hay chốt đơn qua tin nhắn Messenger."
    },
    {
      "field": "Ngân sách ngày & Giá trị AOV/CPA mục tiêu",
      "detail": "Tổng ngân sách dự kiến mỗi ngày (VND), giá trị đơn hàng trung bình (AOV) và CPA/ROAS hòa vốn."
    },
    {
      "field": "Tài sản quảng cáo & Pixel/CAPI",
      "detail": "ID Pixel/Dataset, sự kiện chuyển đổi chính (Purchase, Lead, CompleteRegistration) và số lượng creative sẵn có."
    },
    {
      "field": "Dữ liệu lịch sử tài khoản",
      "detail": "Lượng chuyển đổi trung bình 7 ngày gần nhất, tệp đối tượng Broad/Lookalike/Custom Audience hiện có."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chọn đúng mục tiêu ODAX và sự kiện tối ưu hóa",
      "actions": [
        "Ánh xạ mục tiêu kinh doanh sang 1 trong 6 mục tiêu ODAX v24.0 (ưu tiên Sales cho Web Purchase/Catalog hoặc Leads cho Instant Form/Messenger Lead).",
        "Chọn Performance Goal chuẩn: Maximize number of conversions hoặc Maximize value of conversions (Value Optimization) khi đã đủ dữ liệu doanh thu."
      ]
    },
    {
      "stepTitle": "Quyết định kiến trúc ngân sách ABO hay CBO (Advantage+ Campaign Budget)",
      "actions": [
        "Dùng ABO (Ad Set Budget Optimization) ở giai đoạn Testing để ép ngân sách đều cho từng nhóm Creative/Audience mới mà không bị thuật toán dồn hết vào nhóm cũ.",
        "Chuyển sang CBO (hoặc Advantage+ Shopping Campaign - ASC) ở giai đoạn Scaling để thuật toán tự phân bổ tiền vào nhóm có CPA thấp nhất."
      ]
    },
    {
      "stepTitle": "Gộp cấu trúc Ad Set chống phân mảnh và thoát Learning Phase",
      "actions": [
        "Giới hạn số Ad Set trên mỗi chiến dịch (3-5 Ad Set cho ABO test; 2-3 Ad Set Broad/Stacked cho CBO scale) để đảm bảo mỗi Ad Set đạt >= 50 conversion/tuần.",
        "Thiết lập Broad Targeting (chỉ giới hạn Độ tuổi, Giới tính, Vị trí địa lý thực sự cần thiết) và bật Advantage+ Placements để giảm CPM."
      ]
    },
    {
      "stepTitle": "Cấu trúc Ad Creative đa định dạng và quy tắc đặt tên chuẩn",
      "actions": [
        "Đặt 3-5 biến thể quảng cáo (Video dọc 9:16, Ảnh vuông 1:1, Carousel) trong mỗi Ad Set để hệ thống tự xoay vòng theo ngữ cảnh hiển thị.",
        "Áp dụng quy ước đặt tên chuẩn (Naming Convention): [Ngay]_[MucTieu]_[ABO/CBO]_[Tep]_[MaCreative] phục vụ đối soát UTM và báo cáo tự động."
      ]
    },
    {
      "stepTitle": "Thiết lập quy tắc kiểm soát ngân sách và lịch theo dõi 72 giờ",
      "actions": [
        "Cài đặt Automated Rules: cảnh báo hoặc tạm dừng Ad Set nếu chi tiêu vượt 1.5x-2x CPA mục tiêu mà chưa có chuyển đổi.",
        "Không chỉnh sửa Ad Set đang Learning trong 72 giờ đầu; khi tăng ngân sách CBO chỉ tăng 15%-20% mỗi 48 giờ để tránh reset máy học."
      ]
    }
  ],
  "rules": [
    "Ngân sách ngày tối thiểu cho 1 Ad Set = (50 * CPA mục tiêu) / 7 (đảm bảo đủ 50 sự kiện/tuần để thoát Learning Phase).",
    "Quy tắc nhân bản/tăng ngân sách an toàn: tăng tối đa +20% ngân sách mỗi 48-72 giờ đối với chiến dịch CBO đang ổn định.",
    "Tỷ lệ phân bổ ngân sách chuẩn: 70% Always-On Scaling (CBO/ASC) - 20% Creative & Audience Testing (ABO) - 10% Retargeting."
  ],
  "pitfalls": [
    "Chia nhỏ ngân sách vào 10-15 Ad Set trùng lặp đối tượng (Audience Overlap > 30%), tự đấu thầu làm tăng CPM.",
    "Tắt/bật hoặc sửa targeting liên tục trong 48 giờ đầu khiến chiến dịch mãi kẹt ở Learning Limited.",
    "Chạy mục tiêu Traffic (Link Clicks) hoặc Engagement để mong có đơn hàng trên Website thay vì tối ưu thẳng Purchase/Lead."
  ],
  "checklist": [
    "Sơ đồ cấu trúc chiến dịch Meta Ads ODAX v24.0 (Campaign - Ad Set - Ad) kèm bảng phân bổ ngân sách ABO/CBO.",
    "Bảng tính ngân sách tối thiểu thoát Learning Phase theo CPA mục tiêu của từng dòng sản phẩm.",
    "Bộ quy tắc đặt tên (Naming Convention) và Automated Rules bảo vệ ngân sách.",
    "Checklist kiểm tra trước khi Publish (Pixel/CAPI, Attribution Window 7-day click 1-day view, UTM)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
