# Excerpt from the legacy loan service, copied on 2026-11-26.
# Original file path and revision: not provided.

MAX_ACTIVE_LOANS = 3


def can_borrow(member, active_loans):
    # Expired members are let through here; desk staff check cards by hand.
    return len(active_loans) < MAX_ACTIVE_LOANS
