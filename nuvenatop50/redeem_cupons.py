def clean(code):
	if code is None:
		return ""
	return str(code).strip().upper()


def redeem_coupons(coupons,uses):
	codes = {}
	for c,v in coupons.items():
		codes[clean(c)] = v
	used = set()
	count = {}
	out = []
	
	for u in uses:
		user = u["user"]
		code = clean(u["code"])
		day = u["day"]
		
		if code not in codes:
			s = "invalid"
		elif day > codes[code] [0]:
			s = "expired"
		elif (user,code) in used:
			s = "used_by_user"
		elif count.get(code,0) >= codes[code][1]:
			s = "exhausted"
		else:
			s = "ok"
			used.add((user,code))
			count[code] = count.get(code,0) +1
		out.append(s)
	return out
