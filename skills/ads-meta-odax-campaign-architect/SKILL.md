---
name: ads-meta-odax-campaign-architect
description: >-
  Kích hoạt khi: Doanh nghiệp khởi chạy chiến dịch quảng cáo Meta Ads mới trên Business Manager hoặc tái cấu trúc tài khoản bị phân mảnh ngân sách. Hướng dẫn thiết kế và triển khai cấu trúc chiến dịch Meta Ads chuẩn ODAX v24.0 (Sales, Leads, Engagement, Traffic), phân bổ ngân sách ABO/CBO hợp lý để thoát giai đoạn máy học nhanh và tối ưu CPA/ROAS. Đầu ra: Sơ đồ cấu trúc chiến dịch Meta Ads ODAX v24.0 (Campaign - Ad Set - Ad) kèm bảng phân bổ ngân sách ABO/CBO.
---

# Thiết lập cấu trúc Meta Ads ODAX v24.0 (ABO và CBO)

> **Nhóm chuyên môn:** Quảng cáo Trả phí Đa kênh (Paid Ads & Growth) | **Repository:** `vbc-official/ads-meta-odax-campaign-architect`

## 1. Khi nào kích hoạt
- Doanh nghiệp khởi chạy chiến dịch quảng cáo Meta Ads mới trên Business Manager hoặc tái cấu trúc tài khoản bị phân mảnh ngân sách.
- Media Buyer cần lựa chọn đúng mục tiêu ODAX (Sales, Leads, Engagement) và quyết định dùng ABO (test) hay CBO (scale).
- Tài khoản quảng cáo bị kẹt trạng thái Learning Limited do chia nhỏ quá nhiều nhóm quảng cáo (Ad Set) khiến không đủ 50 chuyển đổi/tuần.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Meta Marketing API v24.0 & Hệ thống mục tiêu hợp nhất ODAX (Outcome-Driven Ad Experiences: Awareness, Traffic, Engagement, Leads, App Promotion, Sales).
- Nguyên tắc Learning Phase của Meta: mỗi Ad Set cần tối thiểu 50 sự kiện tối ưu hóa trong 7 ngày để ổn định phân phối.
- Chính sách quảng cáo Meta Advertising Standards và quy định về nội dung, tài khoản doanh nghiệp xác minh BM.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Mục tiêu kinh doanh & Funnel** | Bán hàng trực tiếp trên Web/Shop, thu Lead điền form, hay chốt đơn qua tin nhắn Messenger. |
| **Ngân sách ngày & Giá trị AOV/CPA mục tiêu** | Tổng ngân sách dự kiến mỗi ngày (VND), giá trị đơn hàng trung bình (AOV) và CPA/ROAS hòa vốn. |
| **Tài sản quảng cáo & Pixel/CAPI** | ID Pixel/Dataset, sự kiện chuyển đổi chính (Purchase, Lead, CompleteRegistration) và số lượng creative sẵn có. |
| **Dữ liệu lịch sử tài khoản** | Lượng chuyển đổi trung bình 7 ngày gần nhất, tệp đối tượng Broad/Lookalike/Custom Audience hiện có. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Chọn đúng mục tiêu ODAX và sự kiện tối ưu hóa
  - Ánh xạ mục tiêu kinh doanh sang 1 trong 6 mục tiêu ODAX v24.0 (ưu tiên Sales cho Web Purchase/Catalog hoặc Leads cho Instant Form/Messenger Lead).
  - Chọn Performance Goal chuẩn: Maximize number of conversions hoặc Maximize value of conversions (Value Optimization) khi đã đủ dữ liệu doanh thu.

### Bước 2: Quyết định kiến trúc ngân sách ABO hay CBO (Advantage+ Campaign Budget)
  - Dùng ABO (Ad Set Budget Optimization) ở giai đoạn Testing để ép ngân sách đều cho từng nhóm Creative/Audience mới mà không bị thuật toán dồn hết vào nhóm cũ.
  - Chuyển sang CBO (hoặc Advantage+ Shopping Campaign - ASC) ở giai đoạn Scaling để thuật toán tự phân bổ tiền vào nhóm có CPA thấp nhất.

### Bước 3: Gộp cấu trúc Ad Set chống phân mảnh và thoát Learning Phase
  - Giới hạn số Ad Set trên mỗi chiến dịch (3-5 Ad Set cho ABO test; 2-3 Ad Set Broad/Stacked cho CBO scale) để đảm bảo mỗi Ad Set đạt >= 50 conversion/tuần.
  - Thiết lập Broad Targeting (chỉ giới hạn Độ tuổi, Giới tính, Vị trí địa lý thực sự cần thiết) và bật Advantage+ Placements để giảm CPM.

### Bước 4: Cấu trúc Ad Creative đa định dạng và quy tắc đặt tên chuẩn
  - Đặt 3-5 biến thể quảng cáo (Video dọc 9:16, Ảnh vuông 1:1, Carousel) trong mỗi Ad Set để hệ thống tự xoay vòng theo ngữ cảnh hiển thị.
  - Áp dụng quy ước đặt tên chuẩn (Naming Convention): [Ngay]_[MucTieu]_[ABO/CBO]_[Tep]_[MaCreative] phục vụ đối soát UTM và báo cáo tự động.

### Bước 5: Thiết lập quy tắc kiểm soát ngân sách và lịch theo dõi 72 giờ
  - Cài đặt Automated Rules: cảnh báo hoặc tạm dừng Ad Set nếu chi tiêu vượt 1.5x-2x CPA mục tiêu mà chưa có chuyển đổi.
  - Không chỉnh sửa Ad Set đang Learning trong 72 giờ đầu; khi tăng ngân sách CBO chỉ tăng 15%-20% mỗi 48 giờ để tránh reset máy học.

## 5. Công thức & Quy tắc kiểm soát
- Ngân sách ngày tối thiểu cho 1 Ad Set = (50 * CPA mục tiêu) / 7 (đảm bảo đủ 50 sự kiện/tuần để thoát Learning Phase).
- Quy tắc nhân bản/tăng ngân sách an toàn: tăng tối đa +20% ngân sách mỗi 48-72 giờ đối với chiến dịch CBO đang ổn định.
- Tỷ lệ phân bổ ngân sách chuẩn: 70% Always-On Scaling (CBO/ASC) - 20% Creative & Audience Testing (ABO) - 10% Retargeting.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Chia nhỏ ngân sách vào 10-15 Ad Set trùng lặp đối tượng (Audience Overlap > 30%), tự đấu thầu làm tăng CPM.
- [!] Tắt/bật hoặc sửa targeting liên tục trong 48 giờ đầu khiến chiến dịch mãi kẹt ở Learning Limited.
- [!] Chạy mục tiêu Traffic (Link Clicks) hoặc Engagement để mong có đơn hàng trên Website thay vì tối ưu thẳng Purchase/Lead.

### Checklist đầu ra bắt buộc
- [ ] Sơ đồ cấu trúc chiến dịch Meta Ads ODAX v24.0 (Campaign - Ad Set - Ad) kèm bảng phân bổ ngân sách ABO/CBO.
- [ ] Bảng tính ngân sách tối thiểu thoát Learning Phase theo CPA mục tiêu của từng dòng sản phẩm.
- [ ] Bộ quy tắc đặt tên (Naming Convention) và Automated Rules bảo vệ ngân sách.
- [ ] Checklist kiểm tra trước khi Publish (Pixel/CAPI, Attribution Window 7-day click 1-day view, UTM).
