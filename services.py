from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from .modal import MenuItem

def create_item(item: dict, db: Session):
    new_item = MenuItem(
        dish_code=item["dish_code"],
        dish_name=item["dish_name"],
        calorie_count=item["calorie_count"],
        price=item["price"],
        status=item["status"]
    )
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item


def get_all_items(db: Session):
    return db.query(MenuItem).all()


def get_item_by_id(item_id: int, db: Session):
    return db.query(MenuItem).filter(MenuItem.id == item_id).first()


def update_item(item_id: int, item: dict, db: Session):
    menu_item = db.query(MenuItem).filter(MenuItem.id == item_id).first()

    if menu_item is None:
        return None

    menu_item.dish_code = item["dish_code"]
    menu_item.dish_name = item["dish_name"]
    menu_item.calorie_count = item["calorie_count"]
    menu_item.price = item["price"]
    menu_item.status = item["status"]

    db.commit()
    db.refresh(menu_item)

    return menu_item


def delete_item(item_id: int, db: Session):
    menu_item = db.query(MenuItem).filter(MenuItem.id == item_id).first()

    if menu_item is None:
        return None

    db.delete(menu_item)
    db.commit()

    return menu_item