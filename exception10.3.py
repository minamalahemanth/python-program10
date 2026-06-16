try:
    num=int(input("enter a number:"))
    result=10/num
except ValueError:
    print("Error:Invalid input! please enter a valid number.")
except ZeroDivisionError:
    print("Error:Division by Zero!")
else:
    print("result:",result)
