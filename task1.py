import math


def task1():
    x = int(input("Enter a number: "))
    y = int(input("Enter another number: "))
    result = (math.cos(x))**2 + (math.sin(y))**2
    print(result)

def task2():
    x = int(input("Enter a number: "))
    suma = 0
    for i in range(x+1):
            suma += i**2
    print(suma)

def task3():
    list1 = []
    size = int(input("Enter a size: "))
    for i in range(size):
        N = int(input("Enter a number: "))
        list1.append(N)
    list2 = []
    maxInList = 0
    dobutok = 1
    found = False
    for num in list1:
        if num > maxInList:
            maxInList = num
            found = True
        dobutok *= num
        if num >  0:
            list2.append(num)

    list2.reverse()
    if found:
        print(maxInList)
    else:
        print("No found")
    print(dobutok)
    print(list2)


# task1()
# task2()
task3()



