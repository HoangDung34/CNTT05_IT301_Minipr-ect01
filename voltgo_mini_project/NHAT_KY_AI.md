# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Gemini / ChatGPT | `[Dán link chia sẻ cuộc trò chuyện của bạn]` | Hỗ trợ viết `tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py` và phản biện `ai_thong_ke.py` |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ (hoặc Sửa nếu code gốc thiếu lọc `trang_thai == "xong"` / nhập mảng rỗng) | `[{"kwh": 10, "trang_thai": "xong"}, {"kwh": 20, "trang_thai": "dang_sac"}]` | Tính đúng tổng kWh của các phiên đã hoàn thành trong O(n), xử lý tốt danh sách rỗng (trả về `0`). |
| ai_bo_phien_xong | Sửa (thay bằng hàm `bo_phien_xong`) | `ds = [{"id": 1, "trang_thai": "xong"}, {"id": 2, "trang_thai": "cho"}]` | Bản gốc AI thường dùng `list.remove()` trong vòng lặp `for` gây bỏ sót phần tử liền kề, làm biến đổi list đầu vào và chạy $O(n^2)$ thay vì $O(n)$. |
| ai_dem_luot | Loại bỏ (hoặc Sửa nếu vi phạm C-03) | `[{"bien_so": "51K-123.45"}, {"bien_so": "51K-123.45"}]` | Không nằm trong yêu cầu FR-11 hoặc vi phạm ràng buộc C-03 (dùng `dict`/`set` để đếm). |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- Đoạn mã AI gợi ý: Ở hàm `tien_sac(kwh, bang_gia)` (FR-08), AI ban đầu sử dụng vòng lặp `for` để duyệt qua các bậc giá thay vì đệ quy.
- Lỗi / Vi phạm: Vi phạm trực tiếp ràng buộc của FR-08 ("tính bằng đệ quy, không dùng vòng lặp, comprehension, sum, map, reduce"). Ngoài ra, ở hàm `TramSac.goi_xe()` (FR-06), AI quên reset biến đếm số xe ưu tiên liên tiếp về `0` sau khi gọi 1 xe thường.
- Dữ liệu thử làm lộ lỗi: Cho 5 xe ưu tiên (`U1`–`U5`) và 2 xe thường (`T1`, `T2`). Mã AI gọi ra `U1, U2, U3, T1` nhưng sau đó lại gọi tiếp `T2` thay vì quay lại `U4`.
- Cách sửa: Viết lại `tien_sac` bằng đệ quy cắt từng bậc `bac_hien_tai = min(kwh, han_muc)` và cộng dồn phần còn lại; đặt lại `self._dem_uu_tien = 0` ngay khi gọi một xe ở hàng thường trong `goi_xe()`.