A = input().strip()
count = 0
for i in range(len(A) - 2):  # loop till len-2 to check 3-letter substrings
    if A[i:i+3] == "bob":
        count += 1
print(count)
