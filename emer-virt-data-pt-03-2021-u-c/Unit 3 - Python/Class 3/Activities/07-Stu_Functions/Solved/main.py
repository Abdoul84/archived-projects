# Write a function that returns the arithmetic average for a list of numbers
def average(numbers):
    length = len(numbers)
    total = 0.0
    for number in numbers:
        total += number
    avg = total/length
    return avg



# Test your function with the following:
    
average([1,5,9])
print(average([1, 5, 9]))
# print(average(range(11)))




def average2(num1,num2):

    avg = (num1+num2)/2
    return avg


test1 = int(input("Give number 1"))
x = average2(test1,7)