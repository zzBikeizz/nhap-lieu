# Ứng dụng Nhập liệu với Streamlit

Ứng dụng web đơn giản để nhập liệu và lưu trữ vào file Excel.

## Tính năng

- ✍️ Form nhập liệu với nhiều trường thông tin
- 💾 Tự động lưu dữ liệu vào file Excel
- 📊 Xem dữ liệu đã nhập
- 🔍 Tìm kiếm và lọc dữ liệu
- 📈 Thống kê cơ bản
- 📥 Tải xuống file Excel

## Cài đặt

1. Cài đặt các thư viện cần thiết:
```bash
pip install -r requirements.txt
```

## Chạy ứng dụng

```bash
streamlit run app.py
```

Ứng dụng sẽ mở tự động trong trình duyệt tại địa chỉ `http://localhost:8501`

## Sử dụng

1. Điền thông tin vào form nhập liệu
2. Nhấn nút "Lưu dữ liệu"
3. Dữ liệu sẽ được lưu vào file `du_lieu.xlsx`
4. Xem dữ liệu đã nhập ở phần bên dưới
5. Sử dụng thanh tìm kiếm để lọc dữ liệu

## Lưu ý

- File Excel sẽ được tạo tự động khi bạn nhập dữ liệu đầu tiên
- Dữ liệu mới sẽ được thêm vào cuối file Excel
- Trường "Tên" là bắt buộc

