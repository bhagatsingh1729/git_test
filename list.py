list = [1,2,3,4]

def list_sum(list):
    sum = 0
    for i in list:
        sum += i
    return sum
#using f string
print(f"The sum of the list is: {list_sum(list)}")