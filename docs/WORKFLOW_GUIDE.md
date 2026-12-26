# Hướng dẫn quy trình làm việc nhóm (Git, Environment, PR & Board)

Tài liệu này hướng dẫn từng bước cho các thành viên nhóm từ lúc nhận task trên GitHub đến khi hoàn thành Pull Request (PR) và cập nhật trạng thái trên Board.

---

## Bảng phân công nhanh Lab 1

| Task | Issue | Nhánh Git | File phụ trách chính (`src/lab/lab_1/`) |
|---|---|---|---|
| **Task 1** | `#1` | `feat/lab1-config-io` | `config/paths.py`, `config/settings.py`, `src/io_utils.py`, `__tests__` |
| **Task 2** | `#2` | `feat/lab1-colorspace` | `src/color_space.py`, `src/__tests__/test_color_space.py` |
| **Task 3** | `#3` | `feat/lab1-geometry` | `src/geometry.py`, `src/__tests__/test_geometry.py` |
| **Task 4** | `#4` | `feat/lab1-drawing` | `src/drawing.py`, `src/__tests__/test_drawing.py` |
| **Task 5** | `#5` | `feat/lab1-notebook-docs` | `notebook/lab1_demo.ipynb`, `notebook/__tests__/`, `__tests__/test_lab1_flow.py`, `README.md` |

---

## Bước 1: Clone repo và cài đặt môi trường (làm 1 lần đầu)

1. Mở email hoặc vào https://github.com/jimdabest/uth-vcip để **Accept** lời mời cộng tác.
2. Clone repo về máy:

```powershell
git clone https://github.com/jimdabest/uth-vcip.git
cd uth-vcip
```

3. Tạo và kích hoạt môi trường ảo Python (`.venv`), sau đó cài thư viện:

```powershell
# Windows PowerShell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

*(Nếu dùng macOS/Linux: `python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`)*

4. Tạo file `.env` từ file mẫu (nếu cần):

```powershell
Copy-Item .env.example .env
```

5. Kiểm tra nhanh thư viện đã cài thành công:

```powershell
python -c "import cv2, PIL, pytest; print('OpenCV:', cv2.__version__, '| Pillow:', PIL.__version__)"
```

---

## Bước 2: Nhận Task & Cập nhật trạng thái trên Board

1. Mở **GitHub Project Board** của repo (`Projects`).
2. Tìm Issue được giao cho bạn (ví dụ `#2`).
3. Kiểm tra mục **Assignees** đã có tên bạn chưa (nếu chưa thì tự assign tên mình).
4. Kéo thẻ từ cột **`Todo`** sang cột **`In Progress`** để cả nhóm biết bạn đang bắt đầu làm.

---

## Bước 3: Đồng bộ `main` và tạo nhánh riêng

**Luôn luôn** cập nhật `main` mới nhất trước khi tạo nhánh mới để tránh xung đột code:

```powershell
git checkout main
git pull origin main
git checkout -b <ten-nhanh-cua-ban>
```

Ví dụ cho Task 2:

```powershell
git checkout -b feat/lab1-colorspace
```

Kiểm tra đang đứng đúng nhánh:

```powershell
git branch
```

---

## Bước 4: Code và chạy kiểm thử (`pytest`)

1. Chỉ chỉnh sửa hoặc tạo mới **đúng các file trong phạm vi task của bạn** (không sửa file của task khác).
2. Không ghi đè dữ liệu gốc trong `.data/lab/lab1/`; ảnh kết quả sinh ra lưu vào `src/lab/lab_1/output/`.
3. Viết unit test trong thư mục `__tests__/` tương ứng và chạy kiểm tra trước khi commit:

```powershell
# Ví dụ chạy test của Task 2
pytest -v src/lab/lab_1/src/__tests__/test_color_space.py

# Hoặc chạy toàn bộ test của Lab 1
pytest -v src/lab/lab_1/
```

Đảm bảo **tất cả test đều `PASSED`** trước khi sang Bước 5.

---

## Bước 5: Commit theo chuẩn Conventional Commits

Kiểm tra các file đã thay đổi (chắc chắn không có `.env`, `.venv/`, hoặc file rác):

```powershell
git status
```

Add và commit với tiêu đề ngắn gọn (tối đa 72 ký tự), theo định dạng `<type>(<scope>): <nội dung>`:

```powershell
git add src/lab/lab_1/
git commit -m "feat(lab1): implement color space conversion (grayscale, hsv, lab)"
```

Một số ví dụ commit message chuẩn cho từng task:
- Task 1: `feat(lab1): add config and image io utilities`
- Task 2: `feat(lab1): add grayscale, hsv, and lab color space converters`
- Task 3: `feat(lab1): add crop and resize geometry utilities`
- Task 4: `feat(lab1): add basic shape drawing and text overlay`
- Task 5: `docs(lab1): add demo notebook, flow test, and lab1 readme`

---

## Bước 6: Push nhánh và tạo Pull Request (PR)

1. Đẩy nhánh của bạn lên GitHub:

```powershell
git push -u origin <ten-nhanh-cua-ban>
```

2. Vào https://github.com/jimdabest/uth-vcip, bấm nút **Compare & pull request** (hoặc vào tab **Pull requests** -> **New pull request**).
3. Chọn nhánh đích là **`main`** (`base: main` <- `compare: <ten-nhanh-cua-ban>`).
4. Điền tiêu đề PR giống commit chính (ví dụ: `feat(lab1): add grayscale, hsv, and lab color space converters`) và **dùng mẫu nội dung PR dưới đây**:

```markdown
## Mô tả thay đổi
- Triển khai các hàm chuyển đổi không gian màu: `to_grayscale`, `to_hsv`, `to_lab`, `convert_all_spaces`.
- Bổ sung unit test kiểm tra shape, dtype và xử lý input không hợp lệ.

## Liên kết Issue
Closes #2

## Danh sách file thay đổi
- `src/lab/lab_1/src/color_space.py`
- `src/lab/lab_1/src/__tests__/test_color_space.py`

## Kiểm thử (Verification)
- Lệnh đã chạy: `pytest -v src/lab/lab_1/src/__tests__/test_color_space.py`
- Kết quả: `<X> passed, 0 failed`
```

> **Mẹo quan trọng:** Dòng `Closes #<số_issue>` giúp GitHub **tự động đóng Issue** (và tự động chuyển thẻ sang cột `Done` trên Board) ngay khi PR được merge vào `main`.

5. Sau khi tạo PR xong, kéo thẻ trên Board từ **`In Progress`** sang cột **`In Review`**.

---

## Bước 7: Review, Merge và đồng bộ sau khi hoàn thành

1. Nhóm trưởng (hoặc 1 thành viên khác) kiểm tra code và kết quả test trong PR, sau đó bấm **Merge pull request** -> **Confirm merge** -> **Delete branch**.
2. Thẻ trên Board sẽ tự chuyển sang **`Done`** (nếu đã bật Workflow *Item closed*, hoặc kéo thủ công sang `Done`).
3. Các thành viên khác kéo code mới nhất về máy để làm tiếp:

```powershell
git checkout main
git pull origin main
```
