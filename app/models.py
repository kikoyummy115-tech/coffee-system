import uuid
from extensions import db
from datetime import datetime, timezone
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


    def to_dict(self):
        return {
            "id": self.id,
            "item": self.item,
            "price": self.price,
            "pay": self.pay
        }        

    def paid(self):
        return self.pay == True

    def change_price(self, new_price):
        return self.price == new_price