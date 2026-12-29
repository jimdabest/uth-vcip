# EXECUTION LOG — LAB 2 / TASK 1: CONFIG & POINT OPERATIONS

## Document Control

| Field | Value |
|---|---|
| **Document** | `01_task1_point_ops_log.md` |
| **Track** | `src/lab/lab_2/` |
| **GitHub Issue** | `#7` |
| **Branch** | `feat/lab2-point-ops` |
| **Companion Plan** | `docs/plan/plan_detail/lab/lab2/task1_point_ops_plan.md` |
| **Timestamp** | 2026-12-29T18:24:00+07:00 |

---

## 1. Tóm tắt thay đổi
- Tạo nhánh `feat/lab2-point-ops` từ `main`.
- Tạo cấu hình Lab 2: `src/lab/lab_2/config/paths.py`, `src/lab/lab_2/config/settings.py`, `src/lab/lab_2/config/__init__.py`.
- Tạo module toán tử điểm ảnh: `src/lab/lab_2/src/point_ops.py` (`adjust_brightness`, `adjust_contrast`, `negative_image`, `threshold_binary`).
- Tạo unit test: `src/lab/lab_2/config/__tests__/test_config.py` (3 test) và `src/lab/lab_2/src/__tests__/test_point_ops.py` (10 test).

## 2. Bằng chứng kiểm thử (5W1H)
- **What:** Kiểm thử cấu hình Lab 2 và 4 toán tử điểm ảnh (độ sáng, độ tương phản, âm bản, cắt ngưỡng nhị phân) trên cả ảnh grayscale và RGB, kiểm tra chống tràn số `uint8`, bất biến ảnh gốc và đầu vào lỗi.
- **Where:** `src/lab/lab_2/config/__tests__/` và `src/lab/lab_2/src/__tests__/test_point_ops.py`.
- **When:** 2026-12-29T18:24+07:00.
- **Command:**
  ```powershell
  .\.venv\Scripts\python.exe -m pytest -v src/lab/lab_2/config/__tests__ src/lab/lab_2/src/__tests__/test_point_ops.py
  ```
- **Result:** `13 passed in 4.94s` (0 failed, 0 skipped).
