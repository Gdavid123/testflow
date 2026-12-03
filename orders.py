def cancel(order, refunds):
    if order["status"] != "paid":
        return
    refunds.append(order["amount"])
    order["status"] = "cancelled"
