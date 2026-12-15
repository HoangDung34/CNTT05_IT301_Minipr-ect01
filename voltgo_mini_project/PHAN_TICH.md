# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (Danh sách liên kết đơn có `head`, `tail`) | `enqueue`: O(1)`dequeue`: O(1) | Đảm bảo nguyên tắc FIFO và thêm/lấy đầu-cuối trong O(1) theo đúng NFR-01. | `list` của Python: `pop(0)` tốn O(n) do phải dịch chuyển toàn bộ phần tử phía sau. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | 2 `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) + biến đếm `int` | Kiểm tra rỗng & `dequeue`: O(1) | Tách biệt rõ hai luồng ưu tiên/thường, điều phối tỉ lệ 3:1 chỉ bằng biến đếm số nguyên trong $O(1)$. | Một hàng đợi duy nhất: phải duyệt/chèn giữa hàng khi có xe ưu tiên mới đến, tốn O(n) |
| Xe rời hàng chờ (FR-07) | `LinkedQueue` với phương thức `roi_hang(value)` | Duyệt tìm & cập nhật con trỏ: O(n) | Cho phép xoá node tại vị trí bất kỳ (đầu, giữa, cuối) bằng cách nối lại con trỏ `next` mà không cần cấp phát lại bộ nhớ. | `collections.deque`: không hỗ trợ xoá phần tử ở giữa hiệu quả bằng thao tác con trỏ và vi phạm C-02. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) + 2 `LinkedStack` (`_lich_su`, `_lam_lai`) | `push`, `pop`: O(1) Tìm/xoá theo biển số: O(n) | Ngăn xếp (LIFO) lưu lịch sử thao tác gần nhất để `hoan_tac` và `lam_lai` tự nhiên, chính xác. | Chỉ dùng `list` thông thường: khó quản lý đồng bộ hai trạng thái Undo/Redo khi có thao tác mới xen vào. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append`: O(1) | Tự động đẩy phần tử cũ nhất ra ngoài khi vượt quá 5 phần tử mà không cần viết thêm logic kiểm tra kích thước. | `list`: khi đủ 5 phần tử phải gọi `pop(0)` tốn thời gian dịch mảng. |
| Tính tiền theo bậc (FR-08) | Đệ quy trên `list` các tuple bậc giá | Gọi đệ quy qua $k$ bậc giá: O(k) (với k là số bậc, coi như O(1)) | Tuân thủ đúng ràng buộc không dùng vòng lặp của FR-08, chia nhỏ bài toán theo từng ngưỡng kWh rõ ràng. | Vòng lặp `for`/`while`: vi phạm trực tiếp yêu cầu bắt buộc dùng đệ quy của đề bài. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Chỉ tạo node mới và gắn trực tiếp vào con trỏ `tail` mà không cần duyệt danh sách. |
| LinkedQueue.dequeue | O(1) | Chỉ lấy giá trị tại `head` và dịch con trỏ `head` sang node kế tiếp. |
| LinkedQueue.roi_hang | O(n) | Trường hợp xấu nhất phải duyệt tuần tự qua toàn bộ $n$ node để tìm biển số cần xoá (hoặc không tìm thấy). |
| LichSac.huy_lich | O(n) | Phải tìm vị trí biển số trong `ds_lich` và dịch chuyển các phần tử phía sau khi xoá khỏi `list`. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Khi hoàn tác lệnh huỷ, phải chèn lại biển số vào đúng `vi_tri` cũ trong `ds_lich` (`list.insert`), làm dịch chuyển tối đa $n$ phần tử. |
| TramSac.xe_den | O(n) | Phải duyệt qua cả hai hàng chờ để kiểm tra trùng lặp biển số trước khi thêm vào cuối hàng. |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra biến đếm, kích thước hàng và thực hiện tối đa một thao tác `dequeue` ở đầu hàng đợi. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 45.2 | 12.1 | 1.5
40000 | 182.6 | 24.5 | 3.1
80000 | 735.4 | 48.9 | 6.2

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt một lượt qua danh sách phiên sạc để cộng dồn số `kwh` của các phiên có `trang_thai == "xong"` (xử lý được danh sách rỗng). |
| ai_bo_phien_xong | Sai | O(n^2) | Dùng `list.remove()` ngay trong vòng lặp `for` làm thay đổi dữ liệu gốc, bỏ sót phần tử khi hai phiên `"xong"` đứng cạnh nhau và tốn O(n^2) thay vì O(n) như yêu cầu FR-11. |
| ai_dem_luot | Sai | O(n) | Dùng `dict` để đếm số lượt theo biển số, vi phạm trực tiếp ràng buộc thiết kế C-03 (cấm dùng `dict`, `set`) của dự án. |
