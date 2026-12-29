class product:
	def __init__(self, price, name, instock):
		self.price = price
		self.name = name
		self.instock = instock
item = product(100, "Apple",True)

print(item.price)
print(type(item.price))
print(item.name)
print(type(item.name))
print(item.instock)
print(type(item.instock))
