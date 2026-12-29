class mynumbers:
	def __init__(self,limit):
		self.limit = limit
		self.number = 1
	def __iter__(self):
		return self
	def __next__(self):
		if self.number <= self.limit:
			value = self.number
			self.number  += 1
			return value
		else:
			raise StopIteration
nums = mynumbers(5)
for n in nums:
	print(n)
