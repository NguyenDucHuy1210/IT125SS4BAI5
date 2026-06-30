from fastapi import FastAPI, HTTPException, status

app = FastAPI(title="Quản lý ngừng kinh doanh sản phẩm")

# Dữ liệu ban đầu theo đúng yêu cầu đề bài
products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "is_active": True},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "is_active": True},
    {"id": 3, "code": "SP003", "name": "Monitor", "price": 2500000, "is_active": False}
]

@app.delete("/products/{product_id}", status_code=status.HTTP_200_OK)
def deactivate_product(product_id: int):
    # Tìm sản phẩm trong danh sách
    target_product = None
    for product in products:
        if product["id"] == product_id:
            target_product = product
            break
            
    # Trường hợp 2: product_id không tồn tại
    if target_product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Product not found"
        )
        
    # Trường hợp 3: Sản phẩm đã inactive từ trước
    if not target_product["is_active"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Product already inactive"
        )
        
    # Trường hợp 1: Sản phẩm tồn tại và đang active -> Chuyển thành False
    target_product["is_active"] = False
    
    return {
        "message": "Ngừng kinh doanh sản phẩm thành công",
        "product": target_product
    }