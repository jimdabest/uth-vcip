# Lab 1 — Thao tác cơ bản với ảnh số (Image I/O, Color Spaces, Geometry & Drawing)

Tài liệu mô tả mục tiêu, cấu trúc module, hướng dẫn sử dụng notebook/pipeline và kết quả kiểm thử tự động của **Lab 1** (`src/lab/lab_1/`).

---

## 1. Mục tiêu Lab 1

Lab 1 xây dựng nền tảng xử lý ảnh số với **OpenCV** (`cv2`) và **Pillow** (`PIL`) theo kiến trúc module tự chứa:

1. **Kiểm tra môi trường & Đọc/Hiển thị/Lưu ảnh (`io_utils`):** Kiểm tra phiên bản thư viện, đọc/hiển thị ảnh và xuất ảnh ra nhiều định dạng (`.png`, `.jpg`, `.jpeg`, `.bmp`, `.webp`), đồng thời bảo vệ thư mục dữ liệu gốc `.data/lab/lab1/` bất biến (chỉ đọc).
2. **Chuyển đổi không gian màu (`color_space`):** Chuyển đổi ảnh màu RGB/BGR sang **Grayscale**, **HSV** và **CIELAB** mà không làm biến đổi mảng đầu vào.
3. **Biến đổi hình học cơ bản (`geometry`):** Cắt vùng quan tâm (**Crop ROI**) và thay đổi kích thước ảnh (**Resize** theo tỷ lệ hoặc theo kích thước cố định) kèm kiểm tra biên chặt chẽ.
4. **Vẽ hình cơ bản & Văn bản (`drawing`):** Vẽ đường thẳng, hình chữ nhật, hình tròn, chèn chuỗi văn bản và tổng hợp bản vẽ minh họa lên bản sao của ảnh.

---

## 2. Cấu trúc thư mục & Module

```text
src/lab/lab_1/
├── README.md                          # Tài liệu hướng dẫn Lab 1
├── __init__.py
├── config/                            # Tầng cấu hình đường dẫn & hằng số
│   ├── __init__.py
│   ├── paths.py                       # REPO_ROOT, LAB1_ROOT, RAW_DATA_DIR, OUTPUT_DIR, ensure_output_dir()
│   ├── settings.py                    # SUPPORTED_FORMATS, SUPPORTED_BACKENDS, DEFAULT_COLOR_ORDER
│   └── __tests__/
│       └── test_config.py             # Unit test cấu hình
├── src/                               # Tầng xử lý chính của Lab 1
│   ├── __init__.py
│   ├── io_utils.py                    # check_env(), load_image(), show_image(), save_image()
│   ├── color_space.py                 # to_grayscale(), to_hsv(), to_lab(), convert_all_spaces()
│   ├── geometry.py                    # crop_region(), resize_by_scale(), resize_fixed()
│   ├── drawing.py                     # draw_line(), draw_circle(), draw_rectangle(), draw_text(), draw_demo_canvas()
│   └── __tests__/
│       ├── test_io.py                 # Unit test đọc/hiển thị/lưu ảnh
│       ├── test_color_space.py        # Unit test chuyển đổi không gian màu
│       ├── test_geometry.py           # Unit test crop & resize
│       └── test_drawing.py            # Unit test vẽ hình & văn bản
├── notebook/                          # Notebook phân tích & trực quan hóa (không chứa logic lõi)
│   └── __tests__/
├── output/                            # Thư mục lưu kết quả ảnh sinh ra (ngoài dữ liệu gốc)
└── __tests__/
    └── test_lab1_flow.py              # Integration test toàn bộ luồng end-to-end của Lab 1
```

### Tóm tắt API chính

| Module | Hàm chính | Chức năng |
|---|---|---|
| `config.paths` | `ensure_output_dir()` | Đảm bảo thư mục `output/` tồn tại; định nghĩa `RAW_DATA_DIR` (`.data/lab/lab1`) và `OUTPUT_DIR`. |
| `config.settings` | Hằng số cấu hình | Định dạng hỗ trợ (`.png`, `.jpg`, `.jpeg`, `.bmp`, `.webp`) và backend (`opencv`, `pillow`). |
| `src.io_utils` | `check_env()`, `load_image()`, `show_image()`, `save_image()` | Kiểm tra phiên bản `opencv`/`pillow`, đọc ảnh (mặc định trả về `RGB`), hiển thị và lưu ảnh an toàn. |
| `src.color_space` | `to_grayscale()`, `to_hsv()`, `to_lab()`, `convert_all_spaces()` | Chuyển đổi ảnh màu `uint8` `(H, W, 3)` sang Grayscale `(H, W)`, HSV `(H, W, 3)` và CIELAB `(H, W, 3)`. |
| `src.geometry` | `crop_region()`, `resize_by_scale()`, `resize_fixed()` | Cắt vùng ảnh theo `(x, y, w, h)`, co giãn theo hệ số tỷ lệ hoặc kích thước `(width, height)` cố định. |
| `src.drawing` | `draw_line()`, `draw_rectangle()`, `draw_circle()`, `draw_text()`, `draw_demo_canvas()` | Vẽ các hình học cơ bản và chèn chữ lên bản sao (`copy`) của ảnh. |

---

## 3. Hướng dẫn cài đặt, chạy Notebook & Pipeline

### 3.1. Kích hoạt môi trường (từ thư mục gốc repository)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3.2. Chạy Jupyter Notebook

Đứng tại thư mục gốc của repository để các câu lệnh `from src.lab.lab_1...` hoạt động đúng, sau đó khởi chạy JupyterLab:

```powershell
jupyter lab src/lab/lab_1/notebook/
```

Trong giao diện JupyterLab, mở notebook minh họa của Lab 1 (ví dụ `lab1_demo.ipynb`) và chọn **Run -> Run All Cells** để xem trực quan kết quả từng bước. Mọi ảnh xuất ra từ notebook được lưu vào `src/lab/lab_1/output/`, không ghi vào `.data/lab/lab1/`.

### 3.3. Ví dụ chạy nhanh luồng xử lý bằng Python

```python
from src.lab.lab_1.config import DEFAULT_SAMPLE_IMAGE, OUTPUT_DIR, ensure_output_dir
from src.lab.lab_1.src.color_space import convert_all_spaces
from src.lab.lab_1.src.drawing import draw_demo_canvas
from src.lab.lab_1.src.geometry import crop_region, resize_fixed
from src.lab.lab_1.src.io_utils import load_image, save_image

img = load_image(DEFAULT_SAMPLE_IMAGE, backend="opencv", as_rgb=True)
spaces = convert_all_spaces(img, is_rgb=True)

cropped = crop_region(img, x=10, y=10, w=200, h=150)
resized = resize_fixed(cropped, width=320, height=240)
annotated = draw_demo_canvas(resized)

out_dir = ensure_output_dir(OUTPUT_DIR)
save_image(annotated, out_dir / "lab1_result.png", backend="opencv", is_rgb=True)
save_image(spaces["grayscale"], out_dir / "lab1_gray.png", backend="opencv", is_rgb=False)
```

---

## 4. Kiểm thử & Kết quả Test

Chạy toàn bộ bộ kiểm thử (unit test + end-to-end integration test) của Lab 1 từ thư mục gốc repository:

```powershell
python -m pytest -v src/lab/lab_1/
```

*(Hoặc nếu gọi trực tiếp `pytest`: `$env:PYTHONPATH = "."; pytest -v src/lab/lab_1/` trên Windows PowerShell).*

### Bảng tổng hợp kết quả kiểm thử

| File kiểm thử | Phạm vi kiểm thử | Số lượng test | Trạng thái |
|---|---|---:|---|
| `config/__tests__/test_config.py` | Phân cấp đường dẫn, tạo `output/`, giá trị mặc định `settings` | 3 | `PASSED` |
| `src/__tests__/test_io.py` | `check_env`, đọc/lưu đa định dạng OpenCV & Pillow, bảo vệ `RAW_DATA_DIR`, mock `show_image` | 10 | `PASSED` |
| `src/__tests__/test_color_space.py` | Chuyển đổi Grayscale, HSV, CIELAB, đối xứng RGB/BGR, kiểm tra lỗi kiểu dữ liệu & bất biến mảng | 83 | `PASSED` |
| `src/__tests__/test_geometry.py` | `crop_region`, `resize_by_scale`, `resize_fixed` và bắt lỗi tọa độ/tỷ lệ vượt biên | 20 | `PASSED` |
| `src/__tests__/test_drawing.py` | `draw_line`, `draw_circle`, `draw_rectangle`, `draw_text`, `draw_demo_canvas` không mutate ảnh gốc | 5 | `PASSED` |
| `__tests__/test_lab1_flow.py` | Luồng tích hợp end-to-end (`load_image` -> `color_space` -> `geometry` -> `drawing` -> `save_image`) trên `tmp_path` | 3 | `PASSED` |
| **Tổng cộng** | **Toàn bộ `src/lab/lab_1/`** | **124** | **100% PASSED** |
