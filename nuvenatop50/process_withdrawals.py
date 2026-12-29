def process_withdrawals(balances,requests):
	seen = set()
	left = dict(balances)
	result = []
	for request in requests:
		txn_id = request["txn_id"]
		account = request ["account"]
		amount = request["amount"]
		if txn_id in seen:
			status = "duplicate"
		elif account in left:
			status = "no_account"
		elif amount <= 0:
			status = "invalid"
		elif amount > left[account]:
			status = "insufficient"
		else:
			status = "ok"
			left[account] -= amount
		seen.add(txn_id)
		result.append(status)
	return result
