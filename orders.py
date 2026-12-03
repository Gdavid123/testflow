def cancel(order, refunds):
    if order["status"] == "paid":
        refunds.append(order["amount"])
        order["status"] = "cancelled"
