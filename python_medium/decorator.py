from functools import wraps

def log(fn):
	@wraps(fn)
	def inner(*args):
		print('calling', fn.__name__)
		return fn(*args)
	return inner

@log
def double(n):
	return n*2

print(double(4))
