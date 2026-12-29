# PLAN DETAIL — LAB 2 / TASK 1: CONFIG & POINT OPERATIONS

## Document Control

| Field | Value |
|---|---|
| **Document** | `task1_point_ops_plan.md` |
| **Track** | `src/lab/lab_2/` |
| **GitHub Issue** | `#7` |
| **Branch** | `feat/lab2-point-ops` |
| **Status** | Implemented & Verified |
| **Created** | 2026-12-29T18:23:00+07:00 |

---

## 1. Mục tiêu
Thiết lập cấu hình cho Lab 2 và triển khai nhóm **I> Toán Tử Điểm Ảnh** trong Slide Chương 2:
1. Thay đổi độ sáng (cộng/trừ giá trị cố định, clip về `[0, 255]`).
2. Thay đổi độ tương phản (nhân hằng số `alpha >= 0`, clip về `[0, 255]`).
3. Biến đổi âm bản (`255 - pixel`).
4. Cắt ngưỡng tạo ảnh nhị phân (`{0, 255}`).

## 2. Phạm vi file

| File | Vai trò |
|---|---|
| `src/lab/lab_2/__init__.py` | Khai báo package Lab 2. |
| `src/lab/lab_2/config/paths.py` | Định nghĩa `REPO_ROOT`, `LAB2_ROOT`, `RAW_DATA_DIR`, `OUTPUT_DIR`, `DEFAULT_SAMPLE_IMAGE`, `ensure_output_dir()`. |
| `src/lab/lab_2/config/settings.py` | Khai báo `PIXEL_MIN`, `PIXEL_MAX`, `DEFAULT_BRIGHTNESS_DELTA`, `DEFAULT_CONTRAST_ALPHA`, `DEFAULT_THRESHOLD`, `DEFAULT_KERNEL_SIZE`. |
| `src/lab/lab_2/src/point_ops.py` | Cài đặt `adjust_brightness()`, `adjust_contrast()`, `negative_image()`, `threshold_binary()`. |
| `src/lab/lab_2/config/__tests__/test_config.py` | Unit test kiểm tra cấu hình đường dẫn và hằng số mặc định. |
| `src/lab/lab_2/src/__tests__/test_point_ops.py` | Unit test kiểm tra giá trị pixel, chống tràn số, bất biến ảnh gốc và trường hợp lỗi. |

## 3. Ràng buộc kỹ thuật
- Không sửa trực tiếp mảng ảnh đầu vào (luôn trả về mảng mới `uint8`).
- Không hardcode hằng số nghiệp vụ trong `point_ops.py`; đọc mặc định từ `config/settings.py`.
- Xử lý rõ các biên: `delta` làm tràn `< 0` hoặc `> 255`, `alpha < 0`, `thresh` ngoài `[0, 255]`, ảnh `None` hoặc rỗng.

## 4. Tiêu chí nghiệm thu
- Chạy `.\.venv\Scripts\python.exe -m pytest -v src/lab/lab_2/config/__tests__ src/lab/lab_2/src/__tests__/test_point_ops.py` đạt 100% PASS.
- Ghi đầy đủ nhật ký thực thi tại `docs/save_log_agents/lab/lab2/01_task1_point_ops_log.md` và commit kèm `Companion-Doc:` trailer.
