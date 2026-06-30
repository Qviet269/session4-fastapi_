"""
Khi gọi GET /products/1, vì sao API trả về 404 Not Found?
API trả về lỗi 404 vì FastAPI đang tìm kiếm một endpoint có đường dẫn chính xác là /products/product_id (một chuỗi tĩnh). 
Nó không nhận diện 1 là một tham số, dẫn đến việc không tìm thấy đường dẫn khớp với /products/1.

Dòng code nào đang khai báo sai Path Parameter?
Dòng: @app.get("/products/product_id")

Vì sao /products/product_id không phải là Path Parameter?
Theo cú pháp của FastAPI, Path Parameter phải được bọc trong dấu ngoặc nhọn {}. 
Việc thiếu dấu ngoặc nhọn khiến khung làm việc (framework) xử lý product_id như một chuỗi văn bản thông thường thay vì một biến động.

Endpoint đúng cần sửa thành gì?
Cần sửa thành: @app.get("/products/{product_id}")"""

from fastapi import FastAPI, status
app = FastAPI(docs_url="/", title="Manager student", description=" sinh viên")
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]
@app.get("/products/{product_id}", tags=["Student"])
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return {
                "status": 200,
                "message": "Lấy thành công",
                "Data": product
            }

    return {
        "message": "Không tìm thấy sản phẩm"
    }