def cancel(order, refunds):
    if order["status"] not in ("paid", "cancelled"):
        return
    refunds.append(order["amount"])
    order["status"] = "cancelled"
