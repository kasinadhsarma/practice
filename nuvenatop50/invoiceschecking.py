def check_invoices(pos,invoices):
	'''
	Here the code explanation given invoices against there purchase orders
	args:
		pos: dict mapping po number to po value in paise.
		invoices: list of dicts with keys "vendor", "no","po" and "amount" (paise), in order they arrived
	returns:
		list of status in the same order as invoices. each is the first that fits: "duplicate","no_po",
		"over" or "ok"
	Time complexity is o(n)
	space complexity is o(n)
	'''
	seen = set()
	billed = {}
	result = []

	for inv in invoices:
		'''
		variables
		pos:  po values (input)
		invoices:  invoice list(input)
		seen : vendor and number pairs recived
		billed :approved total per po
		result: status to return
		i: current position
		inv: current invoice
		number: cleaned invoice number
		key: vendor, number
		po : current pO Number
		amount: current amount
		status : current status

		constants
		0 starting total (and starting i)
		"  " space to find
		"" replacement for space
		"vendor" dictionary key
		"no" dictionary key
		"po" dictionary key
		"amount" dictionary key
		"duplicate" status
		"no_po" status
		"over" status
		"ok" status
		'''
		number = inv["no"].replace(" ", "").casefold()
		key = (inv["vendor"],number)
		po , amount  = inv["po"],inv["amount"]

		if key in seen :
			status = "duplicate"
		elif po not in pos:
			status = "no_po"
		elif billed.get(po,0) + amount > pos[po]:
			status = "over"
		else:
			status = "ok"
			billed[po] = billed.get(po,0) + amount
		seen.add(key)
		result.append(status)
	return result
