num = int(input("ENTER A NUMBER :"))
n = len(str(num))
sum=0
for digit in str(num) :

     sum += int(digit) ** n
print("Original number:",num)
if num==sum:
    print(num,"is an armstrong number")
else:
    print(num,"is not an armstrong number")