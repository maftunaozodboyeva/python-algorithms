n = input().strip()

odd_sum = 0
even_sum = 0

for i in range(len(n)):
    digit = int(n[i])
    
    if i % 2 == 0:
        odd_sum += digit
    else:
        even_sum += digit