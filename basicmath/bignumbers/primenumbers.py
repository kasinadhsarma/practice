def seive(n):
	# assume all the numbers are prime intially
	is_p = [True] *(n+1)
	
	# 0 and 1 are not prime numbers
	is_p[0] = is_p[1]  = False

	# checking divisiors only up to the square root of n
	for p in range(2,int(n ** 0.5) + 1):
		if is_p[p]:
			# the orginal logic was p*p , n+1, p
			# marking mutiples p is non prime
			# start from p*p becuase smaller multiples
			# have already been marked by previous prime
			for m in range(p *p,n+1, p):
				is_p[m] = False

	primes = []
	for i in range(len(is_p)):
		if is_p[i] == True:
			primes.append(i)
	return primes
print(seive(100))
