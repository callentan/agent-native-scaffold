"""Native tests for SR-001. Run them with the registered test command."""

import unittest

from lending.quota import LoanRejected, request_loan


class QuotaTests(unittest.TestCase):
    # verifies: library/CTX-001/SR-001#sr-001-ac-01 testId=test_request_below_quota_adds_one_record
    def test_request_below_quota_adds_one_record(self):
        before = [("m1", "i1")]
        after = request_loan(before, "m1", "i2")
        self.assertEqual([("m1", "i1"), ("m1", "i2")], after)

    # verifies: library/CTX-001/SR-001#sr-001-ac-02 testId=test_request_at_quota_is_rejected_without_side_effects
    def test_request_at_quota_is_rejected_without_side_effects(self):
        before = [("m1", "i1"), ("m1", "i2"), ("m2", "i3")]
        snapshot = list(before)
        with self.assertRaises(LoanRejected):
            request_loan(before, "m1", "i4")
        self.assertEqual(snapshot, before)


if __name__ == "__main__":
    unittest.main()
