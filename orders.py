def cancel(order, refunds):
    if order["status"] != "paid":
        return
    if order["amount"] < 0:
        raise ValueError("Refund amount must be non-negative")
    refunds.append(order["amount"])
    order["status"] = "cancelled"
