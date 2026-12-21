import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# Tiêu đề chính
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Dữ liệu 10 sinh viên
data = {
    "Họ tên": [
        "Nguyễn Văn An", "Trần Thị Bình", "Lê Minh Chi", "Phạm Quốc Dũng", "Hoàng Thu Hà",
        "Đỗ Mỹ Lan", "Vũ Nhật Minh", "Bùi Đức Nam", "Đặng Hồng Phúc", "Ngô Thùy Trang"
    ],
    "Chuyên cần": [8.5, 9.0, 7.5, 9.5, 8.0, 7.0, 9.0, 7.5, 8.0, 9.5],
    "Giữa kỳ":    [7.5, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 7.0, 7.5, 9.0],
    "Cuối kỳ":    [8.0, 8.5, 6.5, 9.5, 7.5, 5.5, 9.0, 7.0, 7.5, 9.5],
}

df = pd.DataFrame(data)
df["Tổng kết"] = (
    0.2 * df["Chuyên cần"]
    + 0.3 * df["Giữa kỳ"]
    + 0.5 * df["Cuối kỳ"]
).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# 1. Hiển thị bảng điểm đầy đủ
st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# 2. Thống kê tổng quan
st.subheader("Thống kê lớp học")
diem_tb = df["Tổng kết"].mean()
sv_max = df.loc[df["Tổng kết"].idxmax()]
sv_min = df.loc[df["Tổng kết"].idxmin()]
so_dat = int((df["Tổng kết"] >= 5.0).sum())

col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
col2.metric("Điểm cao nhất", f"{sv_max['Tổng kết']:.2f}", sv_max["Họ tên"])
col3.metric("Điểm thấp nhất", f"{sv_min['Tổng kết']:.2f}", sv_min["Họ tên"])
col4.metric("Số sinh viên đạt (≥ 5.0)", f"{so_dat} / {len(df)}")

# 3. Tra cứu chi tiết từng sinh viên bằng Selectbox
st.subheader("Tra cứu điểm chi tiết theo sinh viên")
ten_chon = st.selectbox("Chọn một sinh viên:", df["Họ tên"].tolist())
sv_chon = df[df["Họ tên"] == ten_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", f"{sv_chon['Chuyên cần']:.2f}")
c2.metric("Giữa kỳ", f"{sv_chon['Giữa kỳ']:.2f}")
c3.metric("Cuối kỳ", f"{sv_chon['Cuối kỳ']:.2f}")
c4.metric("Điểm tổng kết", f"{sv_chon['Tổng kết']:.2f}")
c5.metric("Xếp loại", sv_chon["Xếp loại"])

# 4. Biểu đồ cột điểm tổng kết
st.subheader("Biểu đồ cột điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 4.5))
bars = ax.bar(df["Họ tên"], df["Tổng kết"], color="#4A90E2", edgecolor="black", linewidth=0.6)
ax.set_title("Điểm tổng kết của 10 sinh viên", fontsize=13, fontweight="bold")
ax.set_xlabel("Họ và tên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10.5)
ax.tick_params(axis="x", rotation=25)
ax.grid(axis="y", linestyle="--", alpha=0.5)

for bar in bars:
    h = bar.get_height()
    ax.text(bar.get_x() + bar.get_width() / 2, h + 0.15, f"{h:.2f}", ha="center", va="bottom", fontsize=9)

st.pyplot(fig)

# 5. Thông tin người tạo ứng dụng ở cuối trang với chữ nhỏ
st.markdown("---")
st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center;'>Người thực hiện: [Điền Họ và tên của bạn] - MSSV: [Điền MSSV của bạn]</p>",
    unsafe_allow_html=True
)
