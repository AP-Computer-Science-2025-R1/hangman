import random

list = '''mamaguevo llegaron los gringos'''

words = list.split(' ')

word = random.choice(words)

print(word)

underscore = "_" * len(word)

print(underscore)

lives = 6
print("you have", lives, "lives left")

while True:
    charr = input("Enter your word choice:" )
    for char in word :
        if char == charr :
            print(char,end = '')
            else :
                print('_', end)




    
    