import math


while True :
    print ("Enter a number : ")
    try:
        number = float (input())
        numberInt = int (number)
        try :
            reciprocal = float (1/numberInt)
            print (f"The reciprocal is:  {reciprocal} ")
        except ZeroDivisionError :
            print ("0 does not have reciprocal")
        break
    except ValueError:
        print("Wrong input! Please enter a valid integer.")

