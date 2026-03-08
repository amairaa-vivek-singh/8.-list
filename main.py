n=2
list_a = [5,"one" , n ,8.2 ]
print (type(list_a))
print (list_a)
shopping_list = [
    "Water",
    "water guns",
    "swimming suit",
    "Stanley",
    "sun glasses",
    "summer clothes",
    "sturbucks shake",
]
print(shopping_list)
print(shopping_list[0])
print(shopping_list[1])
print(shopping_list[3])
print(shopping_list[6])
#printing all the items from the list 
for item in  shopping_list:
    print(f"I want to buy {item}")

# List Methods
# .append() -> this method helps us to add new items in the end of the list
shopping_list.append("Bycicle")
shopping_list.append("cap or bob")
print(shopping_list)

# .pop() -> this method helps us to remove the last element from the list or the index mentioned
shopping_list.pop()
shopping_list.pop(6)
print(shopping_list)

# .insert() -> this method helps us insert an item at the specific index
shopping_list.insert(0, "Croks")
print(shopping_list)

# Homework: write 4 more list methods with examples

#.remove() → This method helps us remove a specific item from the list.
shopping_list.remove("chips")

#.clear() → This method helps us remove all items from the list.
shopping_list.clear()

#.index() → This method helps us find the index (position) of an item in the list.
shopping_list.index("bread")

#.count() → This method helps us count how many times an item appears in the list.
shopping_list.count("apple")
