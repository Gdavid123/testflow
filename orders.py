def cancel(order, refunds):
    if order["status"] in ("paid", "cancelled"):
        refunds.append(order["amount"])
        order["status"] = "cancelled"
