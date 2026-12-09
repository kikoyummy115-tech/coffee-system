import time
import unittest
from flask import Flask
from app.models import Order
import uuid
from datetime import datetime
from sqlalchemy.exc import IntegrityError
from extensions import db

class TestOrderModel(unittest.TestCase):

    def setUp(self):
        """Set up a temporary, isolated in-memory database for each test."""
        self.app = Flask(__name__)
        self.app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        self.app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
        db.init_app(self.app)

        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()

    def tearDown(self):
        """Clean up the database after each test."""
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_create_order_defaults(self):
        """Test creating an order and verifying default values."""
        order = Order(item="Mechanical Keyboard", price=129.99)
        db.session.add(order)
        db.session.commit()

        saved_order = db.session.get(Order, order.id)

        self.assertIsNotNone(saved_order)
        # Verify UUID format
        self.assertIsInstance(uuid.UUID(saved_order.id), uuid.UUID)
        self.assertEqual(saved_order.item, "Mechanical Keyboard")
        self.assertEqual(saved_order.price, 129.99)
        self.assertFalse(saved_order.pay)  # Default should be False
        self.assertIsInstance(saved_order.created_at, datetime)
        self.assertIsInstance(saved_order.updated_at, datetime)

    def test_missing_required_fields(self):
        """Test that omitting non-nullable fields raises an IntegrityError."""
        # Missing 'price'
        order_no_price = Order(item="Wireless Mouse")
        db.session.add(order_no_price)
        with self.assertRaises(IntegrityError):
            db.session.commit()
        db.session.rollback()

        # Missing 'item'
        order_no_item = Order(price=49.99)
        db.session.add(order_no_item)
        with self.assertRaises(IntegrityError):
            db.session.commit()
        db.session.rollback()

    def test_update_order_updates_timestamp(self):
        """Test that modifying a record triggers updated_at."""
        order = Order(item="USB-C Cable", price=15.00)
        db.session.add(order)
        db.session.commit()

        initial_created_at = order.created_at
        initial_updated_at = order.updated_at

        # Pause briefly so the new timestamp is measurably later
        time.sleep(0.01)

        order.pay = True
        db.session.commit()

        self.assertTrue(order.pay)
        self.assertEqual(order.created_at, initial_created_at)
        self.assertGreater(order.updated_at, initial_updated_at)


if __name__ == "__main__":
    unittest.main()