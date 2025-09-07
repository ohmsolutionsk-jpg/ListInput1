x=[100,981,150,98.2,150,120,150]
y=['aman','shekhar']
x.sort()
print("The Sorted Elements are in the List x:",x)
print("The Index of value 98.2 is:",x.index(98.2))
print("The Count of 150 values are:",x.count(150))
x.extend(y)
print("The Extended Lists are:",x)
y.remove('aman')
print("The Removed items remaining items are:",y)
x.reverse()
print("The Reverse Items in x List are:",x)
