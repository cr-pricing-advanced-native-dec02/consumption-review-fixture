def remaining_credits(funded, consumed):
    """Report the remaining funded balance for a usage summary."""
    if funded < 0 or consumed < 0:
        raise ValueError("credit amounts must be nonnegative")
    return funded - consumed


def usage_summary(funded, consumed):
    balance = remaining_credits(funded, consumed)
    return {
        "funded": funded,
        "consumed": consumed,
        "available": max(0, balance),
        "overdraft": max(0, -balance),
    }
