import copy
a = [[1]]
b = copy.copy(a)
c = copy.deepcopy(a)

a[0].append(2)
print(b,c)
