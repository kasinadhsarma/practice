def counter():
	total = 0
	def step():
		nonlocal total
		total += 1
		return total
	return step
c = counter()
print(c(),c())
