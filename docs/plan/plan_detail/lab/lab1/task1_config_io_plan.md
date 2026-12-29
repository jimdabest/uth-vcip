# PLAN DETAIL — LAB 1 / TASK 1: CONFIG & IMAGE I/O UTILITIES

## Document Control

| Field | Value |
|---|---|
| **Document** | `task1_config_io_plan.md` |
| **Track** | `src/lab/lab_1/` |
| **GitHub Issue** | `#1` |
| **Branch** | `feat/lab1-config-io` |
| **Status** | Implemented & Verified |
| **Created** | 2026-12-27T00:15:00+07:00 |

---

## 1. Mục tiêu
Triển khai phần nền tảng cho Lab 1 (Mục 1 & 2 trong Slide Chương 1):
1. Kiểm tra cài đặt thư viện `cv2` (OpenCV) và `PIL` (Pillow).
2. Tách cấu hình đường dẫn và hằng số mặc định vào `config/`.
3. Xây dựng module đọc, hiển thị và lưu ảnh sang nhiều định dạng khác nhau (`.png`, `.jpg`, `.jpeg`, `.bmp`, `.webp`), bảo vệ dữ liệu gốc trong `.data/lab/lab1/` bất biến.

## 2. Phạm vi file

| File | Vai trò |
|---|---|
| `src/lab/lab_1/config/paths.py` | Định nghĩa `REPO_ROOT`, `LAB1_ROOT`, `RAW_DATA_DIR`, `OUTPUT_DIR`, `DEFAULT_SAMPLE_IMAGE`, `ensure_output_dir()`. |
| `src/lab/lab_1/config/settings.py` | Định nghĩa `SUPPORTED_FORMATS`, `SUPPORTED_BACKENDS`, `DEFAULT_OUTPUT_FORMAT`, `DEFAULT_WINDOW_TITLE`, `DEFAULT_COLOR_ORDER`. |
| `src/lab/lab_1/src/io_utils.py` | Cài đặt `check_env()`, `load_image()`, `show_image()`, `save_image()`. |
| `src/lab/lab_1/config/__tests__/test_config.py` | Unit test kiểm tra cấu trúc đường dẫn, tạo thư mục output và hằng số cấu hình. |
| `src/lab/lab_1/src/__tests__/test_io.py` | Unit test kiểm tra đọc/lưu ảnh OpenCV & Pillow, xử lý lỗi và mock hiển thị. |

## 3. Thiết kế API & Ràng buộc
- `check_env() -> dict[str, str]`: Trả về phiên bản `opencv` và `pillow`.
- `load_image(path, backend="opencv", as_rgb=True)`: Kiểm tra tồn tại file (`FileNotFoundError`), giải mã ảnh (`ValueError` nếu hỏng), hỗ trợ OpenCV và Pillow.
- `show_image(img, title=DEFAULT_WINDOW_TITLE, wait_ms=0, is_rgb=True)`: Hỗ trợ `np.ndarray` và `PIL.Image.Image`.
- `save_image(img, out_path, img_format=None, backend="opencv", is_rgb=True)`: Kiểm tra định dạng hợp lệ (`SUPPORTED_FORMATS`) và từ chối ghi vào `RAW_DATA_DIR` (`PermissionError`).

## 4. Tiêu chí nghiệm thu
- Chạy `.\.venv\Scripts\python.exe -m pytest -v src/lab/lab_1/config/__tests__ src/lab/lab_1/src/__tests__/test_io.py` đạt 100% PASS.
- Không thay đổi hoặc ghi đè dữ liệu trong `.data/lab/lab1/`.
