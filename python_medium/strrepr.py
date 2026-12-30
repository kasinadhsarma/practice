class Student:
	def __init__(self,name,age):
		self.name = name
		self.age= age
	def __str__(self):
		return f"student name: {self.name}"
	def __repr__(self):
		return f"student('{self.name}',{self.age})"
student = Student("kasi",24)

print(student)
print(str(student))
print(repr(student))
