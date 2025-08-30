number = int(input("Enter your Number:"))

digits = len(str(number))

ResultNumber= 0

temp = number

while temp > 0:
     digit = temp % 10
     ResultNumber += digit ** digits
     temp //= 10

if number == ResultNumber:
     print(number,"is an armstrong number")

else:
      print(number, "is not an armstrong number")
     