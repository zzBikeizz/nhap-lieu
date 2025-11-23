import streamlit as st
import pandas as pd
from datetime import datetime
import os
from io import BytesIO

# Cấu hình trang
st.set_page_config(
    page_title="Ứng dụng Nhập liệu",
    page_icon="📝",
    layout="wide"
)

# Tên file Excel
EXCEL_FILE = "du_lieu.xlsx"

# Hàm tải dữ liệu từ Excel
@st.cache_data
def load_data():
    if os.path.exists(EXCEL_FILE):
        try:
            df = pd.read_excel(EXCEL_FILE)
            return df
        except:
            return pd.DataFrame()
    return pd.DataFrame()

# Hàm lưu dữ liệu vào Excel
def save_data(df):
    df.to_excel(EXCEL_FILE, index=False, engine='openpyxl')
    st.cache_data.clear()

# Tiêu đề ứng dụng
st.title("📝 Ứng dụng Nhập liệu")
st.markdown("---")

# Tải dữ liệu hiện có
df = load_data()

# Sidebar để xem dữ liệu
with st.sidebar:
    st.header("📊 Dữ liệu hiện có")
    if not df.empty:
        st.write(f"Số lượng bản ghi: {len(df)}")
        st.dataframe(df, use_container_width=True)
    else:
        st.info("Chưa có dữ liệu")

# Form nhập liệu
st.header("✍️ Nhập thông tin mới")

with st.form("form_nhap_lieu", clear_on_submit=True):
    col1, col2 = st.columns(2)
    
    with col1:
        ten = st.text_input("Tên *", placeholder="Nhập tên")
        tuoi = st.number_input("Tuổi", min_value=0, max_value=150, value=0)
        email = st.text_input("Email", placeholder="example@email.com")
        so_dien_thoai = st.text_input("Số điện thoại", placeholder="0123456789")
    
    with col2:
        dia_chi = st.text_area("Địa chỉ", placeholder="Nhập địa chỉ")
        gioi_tinh = st.selectbox("Giới tính", ["Nam", "Nữ", "Khác"])
        ngay_sinh = st.date_input("Ngày sinh")
        luong = st.number_input("Lương (VND)", min_value=0, value=0, step=1000000)
    
    # Nút submit
    submitted = st.form_submit_button("💾 Lưu dữ liệu", use_container_width=True)
    
    if submitted:
        # Kiểm tra dữ liệu bắt buộc
        if not ten:
            st.error("⚠️ Vui lòng nhập tên!")
        else:
            # Tạo dictionary dữ liệu mới
            new_data = {
                "Tên": ten,
                "Tuổi": tuoi,
                "Email": email if email else "",
                "Số điện thoại": so_dien_thoai if so_dien_thoai else "",
                "Địa chỉ": dia_chi if dia_chi else "",
                "Giới tính": gioi_tinh,
                "Ngày sinh": ngay_sinh.strftime("%Y-%m-%d") if ngay_sinh else "",
                "Lương": luong,
                "Ngày nhập": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            # Thêm vào DataFrame
            if df.empty:
                # Nếu DataFrame rỗng, tạo mới với cột từ new_data
                df = pd.DataFrame([new_data])
            else:
                # Thêm dòng mới
                new_row = pd.DataFrame([new_data])
                df = pd.concat([df, new_row], ignore_index=True)
            
            # Lưu vào Excel
            save_data(df)
            st.success(f"✅ Đã lưu thông tin của {ten} thành công!")
            st.balloons()

# Hiển thị dữ liệu đã nhập
st.markdown("---")
st.header("📋 Dữ liệu đã nhập")

if not df.empty:
    # Tìm kiếm và lọc
    col1, col2 = st.columns([3, 1])
    with col1:
        search_term = st.text_input("🔍 Tìm kiếm", placeholder="Nhập từ khóa để tìm kiếm...")
    with col2:
        st.write("")  # Spacing
        if st.button("🔄 Làm mới dữ liệu"):
            st.cache_data.clear()
            st.rerun()
    
    # Lọc dữ liệu nếu có từ khóa tìm kiếm
    if search_term:
        mask = df.astype(str).apply(lambda x: x.str.contains(search_term, case=False, na=False)).any(axis=1)
        df_filtered = df[mask]
    else:
        df_filtered = df
    
    # Hiển thị bảng dữ liệu
    st.dataframe(df_filtered, use_container_width=True, hide_index=True)
    
    # Thống kê
    st.subheader("📈 Thống kê")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Tổng số bản ghi", len(df))
    with col2:
        if "Tuổi" in df.columns and df["Tuổi"].notna().any():
            st.metric("Tuổi trung bình", f"{df['Tuổi'].mean():.1f}")
    with col3:
        if "Lương" in df.columns and df["Lương"].notna().any():
            st.metric("Lương trung bình", f"{df['Lương'].mean():,.0f} VND")
    with col4:
        if "Giới tính" in df.columns:
            st.metric("Nam", len(df[df["Giới tính"] == "Nam"]))
    
    # Tải xuống file Excel
    st.markdown("---")
    # Tạo file Excel trong bộ nhớ
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Dữ liệu')
    excel_data = output.getvalue()
    
    st.download_button(
        label="📥 Tải xuống file Excel",
        data=excel_data,
        file_name=EXCEL_FILE,
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    
else:
    st.info("📭 Chưa có dữ liệu. Hãy nhập thông tin ở form phía trên!")

