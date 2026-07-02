from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Dữ liệu nội bộ trong bộ nhớ tạm - Chứa các trường nhạy cảm
orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "profit_margin": 0.25,      # Nhạy cảm - Cấm lộ!
        "supplier_id": "SUP_DELL_01" # Nhạy cảm - Cấm lộ!
    },
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "profit_margin": 0.30,       # Nhạy cảm - Cấm lộ!
        "supplier_id": "SUP_LOGI_02"  # Nhạy cảm - Cấm lộ!
    }
]

class OrderInternal(BaseModel):
    id: int
    customer_name: str
    total_amount: float
    profit_margin: float
    supplier_id: str

@app.get("/orders/{order_id}")
def get_order_detail(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return order 
    return {"message": "Order not found"}

# test case id= 999
# 127.0.0.1:63602 - "GET /orders/999 HTTP/1.1" 200 OK {"message":"Order not found"}
# kết quả mong muốn là HTTP 404 {"message":"Order not found"}
# Không trả mã lỗi HTTP phù hợp khi không tìm thấy dữ liệu

# test case id = 1 
# 127.0.0.1:58719 - "GET /orders/1 HTTP/1.1" 200 OK {"id":1,"customer_name":"Nguyen Van A","total_amount":1500000.0,"profit_margin":0.25,"supplier_id":"SUP_DELL_01"}
# kết quả mong muốn là HTTP 200 là:
#{"id":1,"customer_name":"Nguyen Van A","total_amount":1500000.0}
# Nhưng vẫn để lổ 2 trường profit_margin, supplier_id vốn là thông tin nhạy cảm không được để lộ