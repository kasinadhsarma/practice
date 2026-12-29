def check_claim(policies, claims):
	seen = set()
	total = {}
	out = []
	for c in claims:
		cid = c["claim_id"]
		p = c["policy"]
		day = c["day"]
		amt = c["amount"]
		if cid in seen:
			s = "duplicate"
		elif p not in policies:
			s = "no_policy"
		elif not policies[p][0] <= day <=policies[p][1]:
			s = "outside_period"
		elif total.get(p,0)+amt > policies[p][2]:
			s = "over_cover"
		else:
			s = "ok"
			total[p] = total.get(p,0)+amt
		seen.add(cid)
		out.append({"claim_id": cid, "status": s})
	return out
