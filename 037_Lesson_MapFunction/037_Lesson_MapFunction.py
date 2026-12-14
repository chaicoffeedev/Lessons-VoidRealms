#Map
#Looping without a loop
#Maps function calls to a collection of items
#map(func, iterables)

#Basic usage - Count len
people = ['Matt', 'Bryan', 'Tammy', 'Markus']

#Old Way
counts = []
for x in people:
  counts.append(len(x))
print(f'Old way: {counts}')

#Modern Way
print(f'Mapped: {list(map(len,people))}')