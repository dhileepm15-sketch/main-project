a= int(input())
if a >1:
	for i in range(2, int(a**0.5) +1):
		if a % i == 0:
			print("no") 
			break
	else:
		print("yes")
else:
	print("no")
