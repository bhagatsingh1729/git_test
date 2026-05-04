list = [1,2,3,4]
#new feature
def list_sum(list):
    sum = 0
    for i in list:
        sum += i
    return sum


print(f"The sum of the list is: {list_sum(list)}")

