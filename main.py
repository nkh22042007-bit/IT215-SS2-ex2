# =====================================================================
# PHẦN 1: PHÂN TÍCH LỖI (ĐÁP ÁN CÂU HỎI)
# 1. Endpoint hiện tại trong source code: `/student` (số ít).
# 2. Gọi GET /students bị lỗi 404 Not Found vì trong code chỉ khai báo đường dẫn `/student`, hệ thống không tìm thấy route nào là `/students`.
# 3. Endpoint `/student` chưa phù hợp vì theo chuẩn RESTful, lấy một danh sách tập hợp tài nguyên phải dùng danh từ số nhiều (`/students`). Số ít thường dùng khi lấy 1 phần tử cụ thể kèm id (ví dụ: `/students/1`).
# 4. Dòng `return students[0]` sai nghiệp vụ vì chỉ trả về phần tử đầu tiên trong danh sách (sinh viên "An"), trong khi khách hàng yêu cầu trả về toàn bộ danh sách sinh viên.
# 5. Đường dẫn API đúng theo yêu cầu khách hàng: `GET /students`
# =====================================================================

from fastapi import FastAPI

app = FastAPI()

# Mảng dữ liệu danh sách sinh viên đầy đủ thông tin
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

# PHẦN 2: SỬA LỖI
# - Sửa endpoint thành dạng số nhiều '/students' đúng yêu cầu khách hàng và chuẩn RESTful.
# - Tên hàm đổi thành 'get_all_students' để rõ nghĩa, dễ hiểu.
@app.get("/students")
def get_all_students():
    # Trả về toàn bộ danh sách thay vì chỉ trả về students[0]
    return students