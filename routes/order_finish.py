from camlib import response, STATUS_CONTINUE, STATUS_OK
from models import Orders, db
from werkzeug import exceptions


@response()
def notice_order_finish(request):
    status = STATUS_OK

    order_id = request.form.get("orderID")
    # Ensure the order exists.
    retrieved_order = Orders.query.filter_by(order_id=order_id).first()
    if not retrieved_order:
        return exceptions.Forbidden()

    if not retrieved_order.is_completed:
        # This skips the "Order Complete" screen even when an order was never placed
        status = STATUS_CONTINUE

    return {
        "statusCode": status,
        "errorItems": [0],
        "available": 0,
        "fixOrderText": "Your order has been finalized!",
        "messageBoardText": "Congratulations! Your order has been dispatched via email. "
        "Please allow up to 10 minutes for delivery.",
    }
