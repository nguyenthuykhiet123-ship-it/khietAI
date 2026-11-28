# KHIET AI — Basic

Trợ lý học tập cá nhân viết bằng Python. Hỗ trợ Ollama chạy cục bộ hoặc OpenAI API.

## Yêu cầu
- Python 3.10–3.12 (khuyến nghị Python 3.11).
- Ollama cài trên máy nếu chọn chế độ cục bộ; hoặc API key nếu chọn API.

## Cài đặt trên Windows
```powershell
py -3.11 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Chạy với Ollama
Cài Ollama từ https://ollama.com, sau đó:
```powershell
ollama pull llama3.2
ollama serve
```
Mở terminal khác trong thư mục dự án:
```powershell
streamlit run app.py
```
Trong thanh bên chọn **Ollama (cục bộ)**.

## Chạy với API
Sao chép `.env.example` thành `.env`, điền `OPENAI_API_KEY`, rồi chạy:
```powershell
streamlit run app.py
```
Chọn **API (đám mây)** trong thanh bên. Không commit hoặc chia sẻ file `.env`.

## Nạp kiến thức
Tải PDF, DOCX hoặc TXT ở thanh bên rồi nhấn **Nạp tài liệu**. Văn bản được chia đoạn và lưu trong ChromaDB. Lịch sử trò chuyện lưu bằng SQLite.

## Quyền riêng tư
- Tài liệu, vector database và lịch sử chat lưu trong thư mục `data/` trên máy chạy ứng dụng; Git bỏ qua các dữ liệu này.
- Khi dùng API, câu hỏi và các đoạn tài liệu được truy xuất sẽ được gửi đến nhà cung cấp API.
- Khi dùng Ollama, việc tạo câu trả lời chạy trên máy của bạn. Model embedding đa ngôn ngữ sẽ được tải ở lần chạy đầu.
- Không đưa mật khẩu, khóa API hoặc thông tin nhạy cảm vào kho kiến thức.

## Giới hạn bản Basic
KHIET AI sử dụng RAG: tìm kiếm thông tin trong tài liệu đã nạp, không tự huấn luyện lại trọng số mô hình. Bản Basic chưa có đăng nhập nhiều người dùng, đồng bộ đa thiết bị hoặc giao diện quản lý/xóa từng tài liệu.
