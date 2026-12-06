"""Loan requests against the active-loan quota (SR-001)."""

QUOTA = 2


class LoanRejected(Exception):
    """A loan request that cannot be accepted."""


def request_loan(loans, member_id, item_id):
    """Return the loan records after one request.

    ``loans`` is a list of ``(member_id, item_id)`` pairs, one per active loan.
    The caller passes only members whose membership is valid.
    """
    active = [loan for loan in loans if loan[0] == member_id]
    if len(active) >= QUOTA:
        raise LoanRejected(f"member {member_id} has reached the quota of {QUOTA} active loans")
    return [*loans, (member_id, item_id)]
