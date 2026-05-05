# task 1-create a new list containing numbers that are even and greater than 10
numbers = [3,15,22,8,47,10,33,6,19,50]
new_numbers = [i for i in numbers if i % 2 ==0 and i > 10]
print (new_numbers)

# task 2-Start with an uppercase letter, AND Have a length greater than 4
words = ["Banana", "fig", "Apricot", "plum", "Grape", "kiwi", "Mango"]
new_words = [i.capitalize() for i in words if len (i)>4]
print(new_words)

words = ["Banana", "fig", "Apricot", "plum", "Grape", "kiwi", "Mango"]
new_words =[i for i in words if i[0].isupper() and len(i) > 4]
print(new_words)


# task 3-Using a list comprehension, create a new list containing the squares of all odd numbers.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
new_list = [num**2 for num in numbers if num % 2 == 1]
print(new_list)

# Task 4-Using a list comprehension, create a new list containing only the sentences that have more than 2 words.
sentences = ["hello world", "I love Python", "list comprehensions are fun", "hi", "keep learning"]
new_sentences = [x for x in sentences if len(x.split()) > 2]
print(new_sentences)