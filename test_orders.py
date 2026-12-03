import unittest
from orders import cancel


class CancellationTests(unittest.TestCase):
    def test_paid_order_is_refunded_once(self):
        order = {"status": "paid", "amount": 125}
        refunds = []
        cancel(order, refunds)
        self.assertEqual(order["status"], "cancelled")
        self.assertEqual(refunds, [125])
        cancel(order, refunds)
        self.assertEqual(refunds, [125])

    def test_unpaid_order_has_no_refund(self):
        refunds = []
        cancel({"status": "unpaid", "amount": 125}, refunds)
        self.assertEqual(refunds, [])

    def test_two_paid_orders_refund_their_own_amounts(self):
        refunds = []
        for amount in (30, 75):
            cancel({"status": "paid", "amount": amount}, refunds)
        self.assertEqual(refunds, [30, 75])
