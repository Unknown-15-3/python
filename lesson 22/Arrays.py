import array as ar

arraynum = ar.array('i', [1,2,3,4,3,2,3,4,5,1,2,2,1,5,5,4])
print("the original array is:")
print(arraynum)

print("number of occurences of number 3, 2, and 4 are:")

print(arraynum.count(3))
print(arraynum.count(2))
print(arraynum.count(4))

arraynum.reverse()
print("the reversed array is:")
print(arraynum)