import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
