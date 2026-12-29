def check_refunds(orders,refunds):
	seen = set()
	done = {}
	out = []
	
	for r in refunds:
		rid = r["refund_id"]
		order = r["order"]
		amt = r["amount"]
		if rid in seen:
			s = "duplicate"
		elif order not in orders:
			s = "no_order"
		elif done.get(order, 0) + amt > orders[order]:
			s = "exceeds"
		else:
			s = "ok"
			done[order] = done.get(order,0) + amt
		seen.add(rid)
		out.append(s)
	return out
