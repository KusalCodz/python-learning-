import time 

t1 = time.time()

total = 0

for i in range(100000000):

    total += i

print("Total:", total)

t2 = time.time()
print("Time taken:", t2 - t1)

