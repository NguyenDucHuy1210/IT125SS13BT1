from fastapi import FastAPI, status, HTTPException, Depends, Request
from sqlalchemy import text
from sqlalchemy.orm import Session
from .database import get_db, engine, Base
from typing import Any
from pydantic  import BaseModel
from datetime import datetime
from .services import create_item
from .services import (
    create_item,
    get_all_items,
    get_item_by_id,
    update_item,
    delete_item
)
Base.metadata.create_all(bind=engine)
app = FastAPI()

class inforitem(BaseModel):
    dish_code: str
    dish_name: str
    calorie_count: int
    price: float
    status: str

def ReponseAPI( 
        statusCode:int,
        message:str,
        data:Any,
        error:None,
        path:str = ""):
    return {
        "statusCode":statusCode,
        "message":message,
        "data":data,
        "error":error,
        "path":path,
        "timestamp": datetime.now().isoformat()
    }


@app.get("/database",tags=["Database"],status_code=status.HTTP_200_OK)
def get_database(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {
        "message":"Đã kết nối thành công!"
    }

@app.post("/MenuItem",tags=["MenuItem"], status_code=status.HTTP_201_CREATED)
def add_item(request: Request, item: inforitem, db: Session = Depends(get_db)):
    new_item = create_item(item.model_dump() , db)
    if new_item is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Request không hợp lệ"
        )
    return ReponseAPI(
        statusCode= status.HTTP_201_CREATED, 
        message= " Đã tạo thành công",
        data= {
            "id": new_item.id,
            "dish_code": new_item.dish_code,
            "dish_name": new_item.dish_name,
            "calorie_count": new_item.calorie_count,
            "price": new_item.price,
            "status": new_item.status
        },
        error = None,
        path= request.url.path
    )
@app.get("/menu-items", tags=["MenuItem"], status_code=status.HTTP_200_OK)
def get_items(request: Request, db: Session = Depends(get_db)):
    items = get_all_items(db)

    return ReponseAPI(
        statusCode=status.HTTP_200_OK,
        message="Lấy danh sách thành công",
        data=items,
        error=None,
        path=request.url.path
    )

@app.get("/menu-items/{item_id}", tags=["MenuItem"], status_code=status.HTTP_200_OK)
def get_item(item_id: int, request: Request, db: Session = Depends(get_db)):
    item = get_item_by_id(item_id, db)

    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy món ăn"
        )

    return ReponseAPI(
        statusCode=status.HTTP_200_OK,
        message="Lấy thông tin thành công",
        data=item,
        error=None,
        path=request.url.path
    )

@app.put("/menu-items/{item_id}", tags=["MenuItem"], status_code=status.HTTP_200_OK)
def edit_item(
    item_id: int,
    item: inforitem,
    request: Request,
    db: Session = Depends(get_db)
):
    updated_item = update_item(item_id, item.model_dump(), db)

    if updated_item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy món ăn"
        )

    return ReponseAPI(
        statusCode=status.HTTP_200_OK,
        message="Cập nhật thành công",
        data=updated_item,
        error=None,
        path=request.url.path
    )

@app.delete("/menu-items/{item_id}", tags=["MenuItem"], status_code=status.HTTP_200_OK)
def remove_item(
    item_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    deleted_item = delete_item(item_id, db)

    if deleted_item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy món ăn"
        )

    return ReponseAPI(
        statusCode=status.HTTP_200_OK,
        message="Xóa thành công",
        data=None,
        error=None,
        path=request.url.path
    )