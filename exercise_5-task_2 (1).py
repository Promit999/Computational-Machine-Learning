def add(a, b):
    """ returns the sum of a and b. """
    return a + b

def testError():
    try:
        if add(2, 3) == 5:
            print("True")

        if add(2.5, 3.4) == 5.9:
            print("True")

        if add(0, 3) == 3:
            print("True")

        if add(2, -3) == -1:
            print("True")

        if add(-2, 3) == 1:
            print("True")

    
        add("2", 3)
        print("Final True")   

    except TypeError:
        print("caught error")

testError()


"""
def test_two_positive_numbers(add):
        add.assertEqual(add(2, 3), 5)

def test_positive_and_negative(add):
        add.assertEqual(add(5, -2), 3)

def test_adding_zeros(add):
        add.assertEqual(add(0, 0), 0)
        add.assertEqual(add(0, 5), 5)
        add.assertEqual(add(7, 0), 7)

def test_floats(add):
        add.assertAlmostEqual(add(2.5, 3.2), 5.7)

def testError(add):
        add.assertAlmostEqual(add("hnjna", 3.2), error)

"""