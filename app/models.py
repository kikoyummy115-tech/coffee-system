import uuid
from extensions import db
from datetime import datetime, timezone


order_categories = db.Table(
    "order_categories",
    db.Column(
        "order_id", 
        db.String(36), 
        db.ForeignKey("orders.id"), 
        primary_key=True
    ),
    db.Column(
        "category_id",
        db.String(36),
        db.ForeignKey("categories.id"),
        primary_key=True,
    ),
)


class Order(db.Model):
    __tablename__ = "orders"
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    item = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    pay = db.Column(db.Boolean, default=False)
    
    created_at = db.Column(
        db.DateTime, 
        default=lambda: datetime.now(timezone.utc), 
        nullable=False
    )
    updated_at = db.Column(
        db.DateTime, 
        default=lambda: datetime.now(timezone.utc), 
        onupdate=lambda: datetime.now(timezone.utc), 
        nullable=False
    )
    
    categories = db.relationship(
        "Category",
        secondary=order_categories,
        back_populates="orders",
        lazy="subquery",  # Loads categories efficiently when querying orders
    )


    def to_dict(self):
        return {
            "id": self.id,
            "item": self.item,
            "price": self.price,
            "pay": self.pay,
            "categories": [category.name for category in self.categories],
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }        

    def change_price(self, new_price):
        self.price = new_price
        
class Category(db.Model):
    __tablename__ = "categories"
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = db.Column(db.String(50), unique=True, nullable=False)

    orders = db.relationship(
        "Order",
        secondary=order_categories,
        back_populates="categories"
    )
    
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name
        }