def apply_payments(dues, payments):
    seen = set()
    paid = {}       # invoice -> total of "ok" payments
    result = []
    for payment in payments:
        ref = payment["ref"].replace(" ", "").casefold()
        invoice = payment["invoice"]
        amount = payment["amount"]
        if ref in seen:
            status = "duplicate"
        elif invoice not in dues:
            status = "no_invoice"
        elif dues[invoice] - paid.get(invoice, 0) <= 0:
            status = "already_paid"
        elif amount > dues[invoice] - paid.get(invoice, 0):
            status = "overpaid"
        else:
            status = "ok"
            paid[invoice] = paid.get(invoice, 0) + amount
        seen.add(ref)
        result.append(status)
    return result