n=int(input("Enter the number of digits you want to be printed: "))

digits=[] 
num=1

while len(digits)<n:
    num_str=str(num) #to split the digits of numbers w digits>=2
    for i in num_str:
        if len(digits)<n:
            digits.append(int(i))
        else:
            continue
    num+=1

print(digits)
print(digits[n-1])


