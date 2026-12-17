"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    queue = LinkedQueue()
    queue.enqueue("VX-305")
    queue.enqueue("VX-306")
    queue.enqueue("VX-307")

    ket_qua = queue.roi_hang("VX-307")
    queue.enqueue("VX-308")

    assert ket_qua is True
    assert queue.to_list() == ["VX-305", "VX-306", "VX-308"]


def test_roi_khach_tiem_dau_hang():
    queue = LinkedQueue()
    queue.enqueue("VX-305")
    queue.enqueue("VX-306")

    ket_qua = queue.roi_hang("VX-305")
    khach_duoc_phuc_vu = queue.dequeue()

    assert ket_qua is True
    assert khach_duoc_phuc_vu == "VX-306"
    assert queue.to_list() == []
