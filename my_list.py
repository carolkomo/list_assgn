# my_list
my_list = []
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

my_list.insert(1, 15)
Another_list = [50, 60, 70]
my_list.extend(Another_list)
del my_list[-1]

my_list.sort() # ascending order
index_of_30 = my_list.index(30)
print(index_of_30)
print(my_list)





