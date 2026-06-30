from fastapi import FastAPI, status, HTTPException
# kiếm soát và sử lý dữ liệu đầu vào của người dùng
from pydantic import BaseModel , Field
from typing import Optional

app = FastAPI(docs_url="/", title= "Manager student", description="Đây là API quản lý sinh viên rikkei", version="1.0.1")

# định nghĩa dữ liệu
class StudentSchema(BaseModel):
    username: str = Field(..., min_length=2, max_length=20)
    password: str 
    age: int = Field(..., ge = 18, le = 100, description="Tuổi phải lớn 18 và bé hơn 100")
    status: bool = True

# tạo mock data (dữ liệu mẫu)
student_dtb = [
    {"id": 1, "username": "Quốc Việt", "password": "123", "age": 18},
    {"id": 2, "username": "Trần việt", "password": "456", "age": 19, "status": False}
]

# Tạo API để lấy danh sách sinh viên
# decorator
@app.get("/students", tags=["Students"])
def get_all_students():
    return {
        "status": 200,
        "message": "Lấy danh sách thành công",
        "data": student_dtb
    }


@app.post("/students", tags=["Students"])
def add_students(students: StudentSchema):
    student_id  = len(student_dtb) + 1
    new_student = {
        "id": student_id,
        "username": students.username,
        "password": students.password,
        "age": students.age
    }

    student_dtb.append(new_student)
    return {
        "status": 201,
        "message": "Thêm sinh viên thành công",
        "data": new_student
    }

# tạo API để lấy sinh viên
@app.get("/students/{students_id}", tags=["Students"])
def get_student(student_id: int):
    for s in student_dtb:
        if student_id == s.get("id"):
            return {
            "status": 200,
            "message": "Thêm sinh viên thành công",
            "data": s
        }
    return{
        "message": "Không tìm thấy"
    }

#Lấy danh sách sinh viên nhưng lọc ra điều kiện
# cú pháp query parameter
@app.get("/students", tags=["Students"], summary="Lấy danh sách sinh viên theo điều kiện")
def get_students(
    keyword: str,
    limit: int,
    # status:bool
):
    list_student = []
    for student in student_dtb:
        if keyword.lower() in student.get("username"):
            list_student.append(student)

    if not list_student:
        return{
            "message": "Không tìm thấy"
        }
    result = list_student[:limit]

    return {
        "status_code": 200,
        "message": "Lấy danh sách thành công",
        "data": result
    }

# Tạo API để xóa 1 sinh viên theo ID
# @app.delete("/students/{student_id}", tags=["Students"], summary="Xóa 1 sinh viên theo id")
# def del_student_id(student_id: int):
#     # for i, v in enumerate(student_dtb):
#     #     if v["id"] == student_id:
#     #         student_dtb.pop(i)
#     student_find = next((std for std in student_dtb if std.get("id") == student_id), None)
#     if student_find is None: 
#         raise HTTPException(
#             status_code= 404,
#             detail="Không tìm thấy"
#         )
# # Tạo API để cập nhật 1 sinh viên theo ID    
# @app.patch ("/students/{student_id}", tags=["Students"], summary="Cập nhật 1 sinh viên theo id", status_code= status.HTTP_404_NOT_FOUND)
# def update_student(student_id: int, payload: StudentSchema):
#     student_find = next((std for std in student_dtb if std.get("id") == student_id), None)
#     if student_find is None: 
#         raise HTTPException(
#             status_code= 404,
#             detail="Không tìm thấy"
#         )

#     student_find["username"] = payload.username
#     student_find["password"] = payload.password
#     student_find["age"] = payload.age
#     student_find["status"] = payload.status

#     return {
#         "status_code": 202,
#         "message": "Cập nhật thành công",
#         "data": student_find
#     }



# # Định nghĩa dữ liệu đầu vào bàng cách kế thừa BaseModel
# class StudentCreate(BaseModel):
#     name: str
#     age: int
#     score: float
#     email: Optional[str] = None # trường tùy chọn

# @app.post("/students")
# def create_student(student: StudentCreate):
#     return {"status": "success", "message": "Tạo sinh viên thành công", 'data': student}



# @app.get("/")
# def read_root():
#     return {"message": "Chào mừng đến với fastAPI"}

# # Lấy danh sách sinh viên kèm theo thìm kiếm phân trang
# @app.get("/students")
# def get_student(
#     course: str = None,
#     limit: int = 10,
#     skip: int = 0
# ):
#     return{
#         "course": course,
#         "limit": limit,
#         "skip": skip
#     }


# # Định nghĩa tài nguyên cho API lấy thông tin chi tiết sinh viên theo id
# @app.get("/students/{id}")
# def get_students (id: int):
#     return f"ID của sinh viên cần lấy ID: {id}"


