"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)

    while True:
        chon = input("Chọn chức năng (0-10): ").strip()
        if chon == "0":
            print("Tạm biệt!")
            break
        elif chon == "1":
            try:
                bs = input("Biển số: ")
                pin = input("Phần trăm pin: ")
                loai, bs_chuan = tram.xe_den(bs, pin)
                if loai == "uu_tien":
                    print(f"Đã xếp {bs_chuan} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {bs_chuan} vào hàng thường.")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif chon == "2":
            bs = tram.goi_xe()
            if bs is None:
                print("Không có xe đang chờ.")
            else:
                print(f"Mời xe {bs} vào trụ sạc.")
        elif chon == "3":
            try:
                bs = input("Biển số: ")
                bs_chuan = chuan_hoa_bien_so(bs)
                if tram.roi_hang(bs_chuan):
                    print(f"Xe {bs_chuan} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif chon == "4":
            so_ut, so_th = tram.so_xe_cho()
            print(f"Ưu tiên ({so_ut}): {noi(tram.hang_uu_tien.to_list())}")
            print(f"Thường ({so_th}): {noi(tram.hang_thuong.to_list())}")
            print(f"Vừa gọi: {noi(list(tram.gan_day))}")
        elif chon == "5":
            try:
                bs = input("Biển số: ")
                bs_chuan = chuan_hoa_bien_so(bs)
                lich.dat_lich(bs_chuan)
                print(f"Đã đặt lịch cho {bs_chuan}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif chon == "6":
            try:
                bs = input("Biển số: ")
                bs_chuan = chuan_hoa_bien_so(bs)
                if lich.huy_lich(bs_chuan):
                    print(f"Đã huỷ lịch của {bs_chuan}.")
                else:
                    print("Lỗi: Không có lịch của xe này")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif chon == "7":
            bs = lich.hoan_tac()
            if bs is None:
                print("Không có thao tác để hoàn tác.")
            else:
                print(f"Đã hoàn tác thao tác của {bs}.")
            print(f"Lịch sạc: {noi(lich.ds_lich)}")
        elif chon == "8":
            bs = lich.lam_lai()
            if bs is None:
                print("Không có thao tác để làm lại.")
            else:
                print(f"Đã làm lại thao tác của {bs}.")
            print(f"Lịch sạc: {noi(lich.ds_lich)}")
        elif chon == "9":
            try:
                kwh_str = input("Số kWh: ").strip()
                kwh = int(kwh_str)
                if kwh < 1 or kwh > 200:
                    raise ValueError
                tong = tien_sac(kwh)
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tong)}")
            except ValueError:
                print("Lỗi: Số kWh phải là số nguyên từ 1 đến 200")
        elif chon == "10":
            ket_qua = do_goi_het([20000, 40000, 80000])
            print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
            for n, ms_l, ms_lq, ms_d in ket_qua:
                print(f"{n} | {ms_l} | {ms_lq} | {ms_d}")
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        print()


if __name__ == "__main__":
    main()