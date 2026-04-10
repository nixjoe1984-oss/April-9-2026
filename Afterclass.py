num=int(input("Enter a whole number: "))
pow=int(input("Enter an exponent(also a whole number): "))
num2=num
if pow==1:
    print(num)
elif pow > 1:
    for i in range(1,pow):
        print(i)
        num2=num2*num
    print("The answer is: ",num2)
else:
    print("Invalid text")
