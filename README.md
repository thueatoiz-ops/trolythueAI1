# 📊 Trợ Lý Thuế AI

Ứng dụng trợ lý thuế thông minh sử dụng Streamlit và ChatGPT API để tư vấn về thuế tại Việt Nam.

## ✨ Tính năng

- 🤖 Tư vấn về các loại thuế (VAT, thuế thu nhập cá nhân, thuế doanh nghiệp, v.v.)
- 📝 Hướng dẫn cách tính thuế
- ❓ Giải đáp thắc mắc về quy định thuế
- 📋 Hỗ trợ về thủ tục kê khai thuế
- 💬 Giao diện chat trực quan, dễ sử dụng
- ⚡ Phản hồi real-time với streaming response

## 🚀 Cài đặt

### 1. Clone hoặc tải project

```bash
cd trolythue
```

### 2. Tạo môi trường ảo (khuyến nghị)

```bash
python -m venv venv
```

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3. Cài đặt dependencies

```bash
pip install -r requirements.txt
```

### 4. Cấu hình API Key

Tạo file `.env` trong thư mục gốc và thêm API key của bạn:

```
OPENAI_API_KEY=your_openai_api_key_here
```

Hoặc bạn có thể nhập trực tiếp API key trong sidebar của ứng dụng khi chạy.

**Lấy API Key:**
1. Truy cập https://platform.openai.com/api-keys
2. Đăng nhập hoặc tạo tài khoản
3. Tạo API key mới
4. Copy và dán vào file `.env` hoặc nhập trực tiếp trong ứng dụng

## 📖 Sử dụng

### Chạy ứng dụng

```bash
streamlit run app.py
```

Ứng dụng sẽ mở tự động trong trình duyệt tại địa chỉ `http://localhost:8501`

### Cách sử dụng

1. Nhập OpenAI API Key trong sidebar (nếu chưa có trong file `.env`)
2. Bắt đầu chat bằng cách nhập câu hỏi về thuế vào ô input
3. AI sẽ trả lời các câu hỏi của bạn
4. Có thể xóa lịch sử chat bất cứ lúc nào

## 📁 Cấu trúc project

```
trolythue/
├── app.py              # File chính của ứng dụng Streamlit
├── requirements.txt    # Danh sách các thư viện cần thiết
├── .env               # File chứa API key (không commit lên git)
├── .gitignore         # File gitignore
└── README.md          # File hướng dẫn này
```

## ⚠️ Lưu ý quan trọng

- Tool này chỉ mang tính chất tham khảo và hỗ trợ
- Đối với các vấn đề thuế phức tạp, nên tham khảo ý kiến chuyên gia về thuế
- Thông tin có thể thay đổi theo quy định thuế mới
- Cần có tài khoản OpenAI và API key hợp lệ để sử dụng

## 🔧 Công nghệ sử dụng

- **Streamlit**: Framework để tạo giao diện web
- **OpenAI API**: API để tương tác với ChatGPT
- **Python**: Ngôn ngữ lập trình chính
- **python-dotenv**: Quản lý biến môi trường

## 📝 License

MIT License

## 🤝 Đóng góp

Mọi đóng góp đều được chào đón! Hãy tạo issue hoặc pull request.

