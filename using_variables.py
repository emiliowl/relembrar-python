from main import number, name, people_names_list, numbers_dictionary
#here we will learn how to use variables in python

sum_of_two_numbers = number + 5
print(sum_of_two_numbers)

#concatenated_strings
greetings = "Hello, " + name
print(greetings) 

#playing with lists
print(people_names_list)

#acessing elements in a list
print(people_names_list[0])
print(people_names_list[3])

#slicing the list
print(people_names_list[1:3])
print(people_names_list[:3])

#iterate in a list
for the_name in people_names_list[2:]:
    print(the_name)

#iterate over a string
for letter in name:
    print(letter)

# create a list without list notation
numbers = list()

numbers.append(1)
numbers.append(2)
print(numbers)

new_names_list = list()
new_names_list.append("Marcelo")
new_names_list.append("Leonardo")
print(new_names_list)

i = 0
while i < len(new_names_list):
    print(new_names_list[i])
    i += 1

list_0_to_10 = list(range(0, 11))
for i in list_0_to_10:
    print("ola repetido ", str(i))

i = 10
while i > 0:
    print("ola repetido ", str(i))
    i -= 1

print(numbers_dictionary)
# reading dictionary meta and data
print(numbers_dictionary.keys())
print(numbers_dictionary.values())
numbers_dictionary["four"] = 4
new_dictionary = {
    "name": "Marcelo",
    "surname": "Resende",
    "class": "wizard",
    "hp": 100,
    "items": [{"name": "wand", "damage": 10}, {"name": "cloack", "defense": 5}],
}
print(new_dictionary)