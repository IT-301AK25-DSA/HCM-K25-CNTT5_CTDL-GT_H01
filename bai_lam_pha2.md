# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Nguyễn Minh Trung
- **Lớp:** HCM_KS25_CNTT5
- **Link repository:** https://github.com/IT-301AK25-DSA/HCM-K25-CNTT5_CTDL-GT_H01.git
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Gemini, Chatgpt
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**
https://share.gemini.google/t2S2Y3OZQNqy
https://chatgpt.com/share/6b2350fc-1d88-83ec-8c32-1041cbcfc8a4

## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file vaxpoint/hang_doi.py (phương thức roi_hang).

- [ ] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file vaxpoint/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
PS D:\PTIT\E-Learning\IT301AK25\Hackathon\starter-kit\starter-kit\vaxpoint> python -m pytest -q test_roi_hang.py
..                                                                                                                                      [100%]
2 passed in 0.01s
PS D:\PTIT\E-Learning\IT301AK25\Hackathon\starter-kit\starter-kit\vaxpoint> 

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
PS D:\PTIT\E-Learning\IT301AK25\Hackathon\starter-kit\starter-kit\vaxpoint> python .\kiem_chung.py              
TH1. Hàng rỗng, gọi roi_hang("VX-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có VX-111, khách tiêm đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng VX-111, VX-222, VX-333; khách tiêm cuối rời hàng, sau đó thêm VX-444
   roi_hang trả True; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm VX-444: to_list() = ['VX-111', 'VX-222', 'VX-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng VX-111, VX-222; gọi roi_hang("VX-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False
PS D:\PTIT\E-Learning\IT301AK25\Hackathon\starter-kit\starter-kit\vaxpoint>

```

### a) Kiểm chứng và phân tích

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | Không có |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng | Đúng | Không có |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới | Đúng | Không có |
| TH4. Mã tiêm chủng không có trong hàng | Đúng | Không có |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Có thể phải duyệt toàn bộ hàng để tìm node có giá trị cần xóa hoặc xác định giá trị không tồn tại. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần cập nhật một số liên kết và các con trỏ head, tail nếu cần. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, độ phức tạp của cả roi_hang vẫn là O(n) vì bước tìm node theo value vẫn cần duyệt danh sách. Danh sách liên kết đôi chỉ giúp thao tác gỡ node thuận tiện hơn khi đã xác định được node cần xóa, nhưng không làm giảm độ phức tạp của bước tìm kiếm.