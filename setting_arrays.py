import array as arr
basket1 = {"Apple", "Banana", "Mango", "Apple", "Orange"}
basket2 = {"Mango", "Kiwi", "Banana", "Kiwi"}
basket1.add("Dragon's fruit")
# ruko ruko ruko ruko
print(basket1)
x = basket1.intersection(basket2)
print(x)
x = basket1.union(basket2)
print(x)
x = basket1.difference(basket2)
print(x)
x = basket1.symmetric_difference(basket2)
print(x)

array1 = arr.array('i', [3, 5, 2, 4, 4, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3,
                   3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3])
array1.insert(0, 972)
array1.append(345)
print(array1)
make_a_variable = array1.count(3)
print(make_a_variable)
array1.reverse()
print(array1)
