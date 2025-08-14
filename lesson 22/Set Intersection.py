setx = {"green", "red", "blue", "yellow", "purple"}
sety = {"red", "indigo", "orange", "brown", "green"}

print("original set are:")
print(setx)
print(sety)

print("intersection of two sets:-")
setz = setx.intersection(sety)
print(setz)

set1 = setx.union(sety)
print(set1)

set2 = setx.difference(sety)
print(set2)