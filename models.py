from datetime import datetime

from cam import db


class Orders(db.Model):
    order_id = db.Column(db.String(14), primary_key=True, unique=True)
    date_created = db.Column(db.DateTime, default=datetime.now(), nullable=False)
    is_business_card = db.Column(db.Boolean, default=False, nullable=False)
    email = db.Column(db.String(127))
    order_schema = db.Column(db.UnicodeText())
    is_completed = db.Column(db.Boolean, default=False, nullable=False)


class Images(db.Model):
    image_id = db.Column(db.String(7), nullable=False, primary_key=True)
    order_id = db.Column(
        db.String(14), db.ForeignKey("orders.order_id"), nullable=False
    )
    filename = db.Column(db.String, nullable=False)
