my_list = []
for i in range(5):
    my_list.append(int(input("Enter a number: ")))

def changeMe(lst):
    lst[4] = 87

changeMe(my_list)
print(my_list)