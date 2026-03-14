num1=int(input("enter your first number :"))
num2=int(input("enter your second number :"))
print("1.addition")
print("2.subtraction")
print("3.multiplication")
print("4.division")
print("5.modulo")
choose=int(input("choose operation"))
if choose == 1 :
    print(num1 + num2)
elif choose == 2 :
    print(num1 - num2)
elif choose == 3 :
    print(num1 * num2)
elif choose == 4:
    print(num1 / num2)
elif choose == 5 : 
    print(num1 % num2)
else :
    print("invalid choice")