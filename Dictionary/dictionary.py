# 1.

# student = {'name': "Het", 'age': 19 }
# print(student)


# 2.


# person = {'name': 'Ravi', 'city': 'Pune'}
# print(person['city'])


# 3.

# things ={'item': 'pen', 'price': 10}
# things.update({'price':15})
# print(things)



# 4.

# dict = {'name': 'Mina'}
# dict.update({'course': 'python'})
# print(dict)




# 5.


# color = {'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
# color.pop('green')
# print(color)



# 6.


# sub = {'Math': 90, 'Science': 85, 'English': 88}
# for key, value in sub.items():
#     print(key, value)


# 7.

# dic = {'name': 'Arun', 'age': 20}
# key = 'city'
# print(dic.get(key, 'Unknown'))



# 8.

# items = {'book': 120, 'pen': 15, 'bag': 500}
# print(sum(items.values()))




# 9.

# dic = {'a': 1, 'b': 2}
# dic2 = {'b': 5, 'c': 3}

# print(dic|dic2)




# 10.


# words = ["apple", "pear", "apple", "mango", "pear", "apple"]

# counts = {}
# for word in words:
#     counts[word] = counts.get(word, 0) + 1

# print(counts)




# 11.


# marks = {'Asha': 82, 'Ravi': 95, 'Mina': 88}

# student = max(marks, key=marks.get)
# print(student, marks[student])



# 12.


# marks = {
#     'Asha': {'Math': 90, 'Science': 85},
#     'Ravi': {'Math': 78, 'Science': 92}
# }

# student = 'Ravi'
# subject = 'Science'

# print(marks[student][subject])




# 13.

# dict1 = {'Asha': 101, 'Ravi': 102, 'Mina': 103}
# rev_dict = {}
# for i in dict1:
#     rev_dict[dict1[i]] = i
# print(rev_dict)




# 14.

# dict1 = {'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
# minimum_price = 45
# for key in dict1:
#     if dict1[key] >= minimum_price:
#         print(key)




# 15.

# dict = {}
# dict1 = {'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
# for key in dict1:
#     for name in dict1[key]:
#         if name not in dict:
#             dict[name]=[]
#         dict[name].append(key)

# for key, value in sorted(dict.items()):
#     print(f"{key}:{",".join(value)}")
        
