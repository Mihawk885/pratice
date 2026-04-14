while True:
    num1=int(input("Enter the 1st number: "))
    num2=int(input("Enter the 2nd numbr: "))

    if num1 > num2 :
        print("Ascending: ",num2,num1)
    elif num2>num1 :
        print("Assending: ",num1,num2)
    else:
        print("Both number are equal")
    choice= input("do you want to try again?(yes/no): ")
    if choice.lower() !="yes":
        print("Thanks for using")
        break


