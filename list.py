list = [1,2,3,4]

def list_sum(list):
    sum = 0
    for i in list:
        sum += i
    return sum

print(f"sum:{list_sum(list)}") 