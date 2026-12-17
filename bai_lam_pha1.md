# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Nguyễn Minh Trung
- **Lớp:** HCM_KS25_CNTT5
- **Link repository:** https://github.com/IT-301AK25-DSA/HCM-K25-CNTT5_CTDL-GT_H01.git
- **Hệ điều hành (Windows/macOS):** window-11
- **Phiên bản Python (gõ `python --version`):** Python 3.15.2

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_khach_tiem | O(n) | Bởi vì phải duyệt hết một danh sách mã lịch tiêm thì mới xác định được người cần tìm hay không có trong danh sách |
| loc_trung | O(n) | Bởi vì việc lọc trùng trong trường hợp xấu nhất là trùng mã đầu mã cuối nên phải duyệt đến cuối |
| goi_het | O(n^2) | Bởi vì việc gọi hết là gọi hết danh sách đến khi rỗng trong khi đó tiếp tục pop n - 1 phần tử nên độ phức tạp gần như 2 vòng lặp lồng nhau vì thế là O(n^2) |

## 4.2. Hàng khách tiêm chờ tiêm

> Chấm trực tiếp trên file vaxpoint/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [ ] enqueue
- [ ] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [ ] size

## 4.3. Lịch tiêm có nút Hoàn tác

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [ ] huy_tiem
- [ ] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [ ] hoan_tac đẩy thao tác vào _lam_lai
- [ ] lam_lai
- [ ] dat_tiem, huy_tiem xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file vaxpoint/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
(Ghi mã đã thử vào đây – xoá dòng này)

```

### b) Tên lỗi Python báo

```text
(Dán dòng lỗi cuối cùng vào đây – xoá dòng này)

```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)
