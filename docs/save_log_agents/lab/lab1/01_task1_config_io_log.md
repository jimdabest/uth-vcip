# EXECUTION LOG — LAB 1 / TASK 1: CONFIG & IMAGE I/O UTILITIES

## Document Control

| Field | Value |
|---|---|
| **Document** | `01_task1_config_io_log.md` |
| **Track** | `src/lab/lab_1/` |
| **GitHub Issue** | `#1` |
| **Branch** | `feat/lab1-config-io` |
| **Companion Plan** | `docs/plan/plan_detail/lab/lab1/task1_config_io_plan.md` |
| **Timestamp** | 2026-12-27T00:15:00+07:00 |

---

## 1. Tóm tắt thay đổi
- Tạo cấu hình `src/lab/lab_1/config/paths.py` và `src/lab/lab_1/config/settings.py`.
- Tạo module I/O `src/lab/lab_1/src/io_utils.py` (`check_env`, `load_image`, `show_image`, `save_image`).
- Tạo unit test `src/lab/lab_1/config/__tests__/test_config.py` (3 test) và `src/lab/lab_1/src/__tests__/test_io.py` (10 test).

## 2. Bằng chứng kiểm thử (5W1H)
- **What:** Kiểm thử cấu hình và I/O ảnh đa định dạng (OpenCV `5.1.0`, Pillow `13.0.0`).
- **Where:** `src/lab/lab_1/config/__tests__/` và `src/lab/lab_1/src/__tests__/test_io.py`.
- **When:** 2026-12-27T00:11+07:00.
- **Command:**
  ```powershell
  .\.venv\Scripts\python.exe -m pytest -v src/lab/lab_1/config/__tests__ src/lab/lab_1/src/__tests__/test_io.py
  ```
- **Result:** `13 passed in 0.58s` (0 failed, 0 skipped).
- **Notes / Limitations:** `show_image()` được kiểm thử bằng `monkeypatch` mock `cv2.imshow`, `cv2.waitKey`, `cv2.destroyAllWindows` và `Image.Image.show` để chạy tự động không chặn màn hình GUI.
