from sqlalchemy.orm import Session
from . import models, schemas


# ✅ CREATE
def create_item(db: Session, item: schemas.ItemCreate):
    db_item = models.Items(**item.model_dump())   # use .dict() if using Pydantic v1
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


# ✅ READ ALL
def get_items(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Items).offset(skip).limit(limit).all()


# ✅ READ ONE
def get_item(db: Session, item_id: int):
    return db.query(models.Items).filter(models.Items.id == item_id).first()


# ✅ UPDATE
def update_item(db: Session, item_id: int, item: schemas.ItemUpdate):
    db_item = db.query(models.Items).filter(models.Items.id == item_id).first()

    if not db_item:
        return None

    # only update fields that were sent in request
    update_data = item.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_item, key, value)

    db.commit()
    db.refresh(db_item)
    return db_item


# ✅ DELETE
def delete_item(db: Session, item_id: int):
    db_item = db.query(models.Items).filter(models.Items.id == item_id).first()

    if not db_item:
        return None

    db.delete(db_item)
    db.commit()
    return db_item