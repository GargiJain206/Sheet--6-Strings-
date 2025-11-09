A = input().strip()
B = int(input().strip())
char_to_find = chr(B)  
if char_to_find in A:
    print(A.index(char_to_find))  
else:
    print(-1)  
