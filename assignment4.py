from collections import Counter
import random

# 1. return uncommon elements of the list. order of elements does not matter
def get_uncommon(list1, list2):
    # Preserves duplicate counts (multiset difference) instead of silently dropping extras
    c1, c2 = Counter(list1), Counter(list2)
    return list(((c1 - c2) + (c2 - c1)).elements())


a = [1, 1, 2]
b = [2, 3, 4]
print(get_uncommon(a, b))

list1 = [1, 2, 3]
list2 = [4, 5, 6]
print(get_uncommon(list1, list2))

list1 = [1, 1, 2, 3, 4, 2]
list2 = [1, 3, 4, 5]
print(get_uncommon(list1, list2))


# 2. Print the square of each number which is less than n on a separate line.
n = int(input())
for count in range(n):
    print('output:', count * count)


# 3. txt nomli string saqlovchi o'zgaruvchi berilgan. txtdagi har uchinchi belgidan keyin pastgi chiziqcha (underscore) qo'yilsin. Agar belgi unli harf yoki orqasidan ostki chiziqcha qo'yilgan harf bo'lsa, ostki chiziqcha keyingi harfdan keyin qo'yilsin. Agar belgi satrdagi oxirgi belgi bo'lsa chiziqcha qo'yilmasin.
a = input()
vowels = set('aeiouAEIOU')
used_indices = set()
count = 0
result = ''

for i, ch in enumerate(a):
    result += ch
    count += 1
    is_last = (i == len(a) - 1)
    # Place '_' once we've hit at least 3 chars since the last '_',
    # delaying until the first char that is neither a vowel nor already followed by '_'
    if not is_last and count >= 3 and ch not in vowels and i not in used_indices:
        result += '_'
        used_indices.add(i)
        count = 0

print(result)


# 4. Number guessing game
replay = {'y', 'yes'}
while True:
    a = random.randint(1, 100)
    attempts = 10
    attempt_num = 1
    while attempt_num <= attempts:
        try:
            guess = int(input(f'Attempts {attempt_num}/{attempts} - Enter your guess (1-100): '))
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue  # Typo doesn't burn an attempt anymore

        if guess > a:
            print('Too high!')
        elif guess < a:
            print('Too low!')
        else:
            print('You won')
            break
        attempt_num += 1
    else:
        print(f'You lost! The number was {a}.')

    choice = input('Do you want to play again? (y/yes): ').strip().lower()
    if choice not in replay:
        break


# 5. Password checker
up_letter = set('QWERTYUIOPASDFGHJKLZXCVBNM')
password = input('Enter your password pleaseeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee: ')

if len(password) < 8:
    print('Password is too short. Please enter a password with at least 8 characters:', password)
elif not any(ch in up_letter for ch in password):
    print('Please include at least one uppercase letter in your password. Try again:', password)
else:
    print('Finallllllly. i am free. what took you soo long?')


# 6. Prime numbers
for num in range(2, 101):
    is_prime = True
    for divisor in range(2, int(num ** 0.5) + 1):
        if num % divisor == 0:
            is_prime = False
            break
    if is_prime:
        print(num)


# 7. i am ready for challange!!!
items = ['rock', 'paper', 'scissors']
computer = 0
player = 0
winner = 5
beats = {
    'rock': 'scissors',
    'paper': 'rock',
    'scissors': 'paper'
}

while player < winner and computer < winner:
    a = input('Enter your choice. but it is limited ^_^: rock, paper, scissors: ').strip().lower()
    if a not in items:
        print('pick again you idiot. you have only 3 options:', a)
        continue

    comp_choice = random.choice(items)
    print(f'Computer chose: {comp_choice}')
    if a == comp_choice:
        print("ok it is a tie. let's play again!")
    elif beats[a] == comp_choice:
        print('i just felt heartful for you ok. it was intended!')
        player += 1
    else:
        print('I knew this coming. you suck in this game. dont take it personal though')
        computer += 1
    print(f'Score - Player: {player}, Computer: {computer}')

if player == winner:
    print('Fine, you reached 5 first. Beginner’s luck.')
else:
    print('5 wins for the machine. Bow down.')