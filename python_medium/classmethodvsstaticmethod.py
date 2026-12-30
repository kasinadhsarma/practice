class User:
	def __init__(self,name):
		self.name = name
	@classmethod
	def from_email(cls,email):
		return cls(email.split('@')[0])

print(User.from_email('kasi@x.com').name)
