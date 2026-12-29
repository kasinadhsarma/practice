def check_invoices(pos, invoices):
    """Check vendor invoices against their purchase orders.

    Args:
        pos: dict mapping PO number to PO value in paise.
        invoices: list of dicts with keys "vendor", "no", "po" and
            "amount" (paise), in the order they arrived.

    Returns:
        List of statuses in the same order as invoices:
        "duplicate", "no_po", "over" or "ok".
    """
    seen = set()    # (vendor, cleaned invoice number) already received
    billed = {}     # PO number -> total of "ok" invoices
    result = []

    for inv in invoices:
        number = inv["no"].replace(" ", "").casefold()
        key = (inv["vendor"], number)
        po, amount = inv["po"], inv["amount"]

        if key in seen:
            status = "duplicate"
        elif po not in pos:
            status = "no_po"
        elif billed.get(po, 0) + amount > pos[po]:
            status = "over"
        else:
            status = "ok"
            billed[po] = billed.get(po, 0) + amount

        seen.add(key)
        result.append(status)

    return result