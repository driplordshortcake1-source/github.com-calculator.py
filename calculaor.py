num1 = int(input("enter first number  "))
op = input("enter the operator (+,-,/,*))
num2 = int(input("enter second number : "))

#MAIN OPERATION

if op == "+":
  result = num1 + num2

elif op == "-":
   result = num1 - num2

elif op == "/" and num2 = 0:
       print("CAN'T BE DIVISIBLE BY 0")

if op == "/" and num2 != 0:
      result = num1 // num2

elif op == "*":
   result =num1 * num2 

else:
  print("INVALID OPERATOR")
print("THANK U FOR USING ANONYMOUS CODES ")
print("_" * 30)