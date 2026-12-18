#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="126"
SKILL_SLUG="ads-meta-odax-campaign-architect"
REPO_URL="https://github.com/vbc-official/ads-meta-odax-campaign-architect.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Mục tiêu kinh doanh & Funnel" "Bán hàng trực tiếp trên Web/Shop, thu Lead điền form, hay chốt đơn qua tin nhắn Messenger."
  printf '  - %s: %s\n' "Ngân sách ngày & Giá trị AOV/CPA mục tiêu" "Tổng ngân sách dự kiến mỗi ngày (VND), giá trị đơn hàng trung bình (AOV) và CPA/ROAS hòa vốn."
  printf '  - %s: %s\n' "Tài sản quảng cáo & Pixel/CAPI" "ID Pixel/Dataset, sự kiện chuyển đổi chính (Purchase, Lead, CompleteRegistration) và số lượng creative sẵn có."
  printf '  - %s: %s\n' "Dữ liệu lịch sử tài khoản" "Lượng chuyển đổi trung bình 7 ngày gần nhất, tệp đối tượng Broad/Lookalike/Custom Audience hiện có."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Sơ đồ cấu trúc chiến dịch Meta Ads ODAX v24.0 (Campaign - Ad Set - Ad) kèm bảng phân bổ ngân sách ABO/CBO."
  printf '%s\n' "2. [ ] Bảng tính ngân sách tối thiểu thoát Learning Phase theo CPA mục tiêu của từng dòng sản phẩm."
  printf '%s\n' "3. [ ] Bộ quy tắc đặt tên (Naming Convention) và Automated Rules bảo vệ ngân sách."
  printf '%s\n' "4. [ ] Checklist kiểm tra trước khi Publish (Pixel/CAPI, Attribution Window 7-day click 1-day view, UTM)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
