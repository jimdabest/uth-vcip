# Computer Vision - Labs (1-5) & Coursework

Repository thực hành và đồ án môn **Xử lý ảnh & Thị giác máy tính (Computer Vision)**, tổ chức theo kiến trúc multi-track (`src/lab/lab_1`..`lab_5`, `src/coursework`, `src/presentation`, `libs/shared`).

## Cấu trúc thư mục

```text
ComputerVision/
├── .agents/
│   ├── rules/                  # Bộ quy chuẩn kỹ thuật cho AI agent
│   └── templates/              # Mẫu tài liệu chuẩn
├── docs/
│   ├── rule_for_human&AI/      # Quy tắc kiến trúc, viết code, viết test, quy trình làm việc
│   ├── plan/                   # Kế hoạch theo từng lab và coursework
│   ├── description/            # ADR và tài liệu audit kiến trúc/code
│   ├── bugs/                   # Theo dõi lỗi phát sinh
│   ├── report_html/            # Báo cáo kết quả
│   ├── save_log_agents/        # Nhật ký thực thi của agent
│   └── agent-signatures/       # Chữ ký xác nhận rule của nhóm
├── libs/
│   └── shared/                 # Thư viện dùng chung độc lập nghiệp vụ
├── src/
│   ├── lab/
│   │   ├── commons/            # Tiện ích dùng chung giữa các bài lab
│   │   ├── lab_1/              # Lab 1: Đọc/hiển thị, không gian màu, crop/resize, vẽ hình
│   │   ├── lab_2/              # Lab 2 (chờ triển khai)
│   │   ├── lab_3/              # Lab 3 (chờ triển khai)
│   │   ├── lab_4/              # Lab 4 (chờ triển khai)
│   │   └── lab_5/              # Lab 5 (chờ triển khai)
│   ├── coursework/             # Đồ án môn học (ví dụ: Segmentation + Depth Estimation)
│   ├── presentation/           # Tài liệu và code minh họa trình bày
│   └── tests/                  # Test dùng chung cấp src
├── tests/                      # Integration & smoke test toàn repo
├── .data/                      # Dữ liệu gốc (chỉ đọc, không commit)
├── .env.example                # Mẫu biến môi trường
├── .gitignore                  # Quy tắc loại trừ file khỏi Git
└── requirements.txt            # Danh sách thư viện Python cần thiết
```

## Quy ước kiến trúc chính

Tham khảo chi tiết tại `docs/rule_for_human&AI/architecture_rule/architecture_rule.md`:

1. **Tự chứa theo từng track:** Mỗi `lab_1`..`lab_5` và `coursework` có `config/`, `src/`, `notebook/`, `__tests__/`. Không import chéo giữa các lab; phần dùng chung đưa vào `src/lab/commons/` hoặc `libs/shared/`.
2. **Cấu hình tách biệt:** Thông số đường dẫn, ngưỡng, siêu tham số đặt trong `config/`, không hardcode trong `src/`.
3. **Dữ liệu gốc bất biến:** Không ghi đè dữ liệu trong `.data/` hay `data/raw/`. Kết quả sinh ra lưu vào `output/` hoặc `data/processed/`.
4. **Notebook chỉ để phân tích/trực quan hóa:** Logic chính và vòng lặp huấn luyện đặt trong `src/`.

## Cài đặt môi trường (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Hướng dẫn làm việc nhóm (Git, Branch, PR & Board)

Xem hướng dẫn chi tiết từng bước (pull code, tạo nhánh, cài thư viện, chạy `pytest`, tạo PR chuẩn và cập nhật trạng thái Board) tại: [docs/WORKFLOW_GUIDE.md](docs/WORKFLOW_GUIDE.md).

## Thành viên nhóm

1. Phạm Nguyễn
2. Lê Trần Đăng Khôi
3. Nguyễn Quốc Thiện
4. Nguyễn Thái Khang
5. Hoàng Văn Thuận
6. Trần Phong Duy
