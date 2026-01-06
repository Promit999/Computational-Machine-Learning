# super_confusing_code.py

def calcAvg(listOf_5_Numbers):
   """
    calculateS the average.

    Parameters
    ----------
    listOf_5_Numbers : List
        List of input numbers.

    Returns
    -------
    float
            the average of the numbers.
    """
   sum = 0
   for j in range(len(listOf_5_Numbers)):    
        sum = sum + listOf_5_Numbers[j]              
        return sum / len(listOf_5_Numbers)             


def NumberInput():
     """
    allow user to input numbers in list.

    Parameters
    ----------

    Returns
    -------
    list
            list of five input numbers.
    """
     listOf_5_Numbers = []                        
     for n in range(5):
        inputNumber = input("Give any number: ") 
        listOf_5_Numbers.append(float(inputNumber))        
     return listOf_5_Numbers


def startApp():
    """
    the point is to trigger the app and print the average
    Parameters
    ----------

    Returns
    -------
    list
           the list of five input numbers.
    """
    listOf_5_Numbers = NumberInput()                        
    avg = calcAvg(listOf_5_Numbers)                
    print("Here:", avg)


startApp()