# return uncommon elements of the list. order of elements does not matter
a = [1, 1, 2]
b = [2, 3, 4]
uncommon = list(set(a).symmetric_difference(set(b)))
print(uncommon)

list1 = [1, 2, 3]
list2 = [4, 5, 6]
uncommon = list(set(list1).symmetric_difference(set(list2)))
print(uncommon)

list1 = [1, 1, 2, 3, 4, 2]
list2 = [1, 3, 4, 5]
uncommon = list(set(list1).symmetric_difference(set(list2)))
print(uncommon)

#2. Print the square of each number which is less than n on a separate line.
n=int(input())
count=0
while count<n:
    print('output:', count*count)
    count += 1

# txt nomli string saqlovchi o'zgaruvchi berilgan. txtdagi har uchinchi belgidan keyin pastgi chiziqcha (underscore) qo'yilsin. Agar belgi unli harf yoki orqasidan ostki chiziqcha qo'yilgan harf bo'lsa, ostki chiziqcha keyingi harfdan keyin qo'yilsin. Agar belgi satrdagi oxirgi belgi bo'lsa chiziqcha qo'yilmasin.
a = input()
vowels = set('aeiouAEIOU')
count = 0
result=''
delay=False
i=0
while i< len(a):
    ch=a[i]
    result += ch
    count += 1
    is_last =(i==len(a)-1)
    if not is_last:
        if delay:
            result += '_'
            count = 0
            delay=False
        elif count == 3:
            if ch in vowels:
                delay=True
            else:
                result +='_'
                count=0
i+=1
print (result)

# 4. Number guessing game
import random
replay={'Y','y', 'Yes','yes','ok'}
while True:
    a=random.randint(1, 100)
    attempts=10
    won=False
    for attemt in range(1, attempts+1):
        guess=int(input(f'Attempts{attemt}/{attempts}-Enter your guess (1-100): '))
        if guess>a:
            print('Too high!')
        elif guess<a:
            print('Too low!')
        else:
            print('You won')
            won=True
            break
    if not won:
        choice=input('you lost, do you want to play again?').strip()
        if choice in replay:
            continue
        break
    else:
        break


# 5. Password checker
up_letter=('QWERTYUIOPASDFGHJKLZXCVBNM')
password=input('Enter your password pleaseeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee: ')
has_common_letter=False
if len(password)<8:
    print('Bro whatcha doing. it is too short. write again you a**hole: ', password)
for ch in password:
    if ch in up_letter:
        has_common_letter=True
        print('Finallllllly. i am free. what took you soo long?')
        break
    else:
        print('are you soo dumb? do you understand the fact that there should be at leeeaaast 1 Upper letter. You must be real dumb one. Now try again: ',  password)

# 6. Prime numbers
a=range(2, 101)
is_prime=True
for divisor in range(2, a):
    if a% divisor==0:
        is_prime=False
        break
if is_prime:
    print(a)


#7. i am ready for challange!!!
import random
items=['rock', 'paper', 'scissors']
computer=0
player=0
winner=5
beats={
    'rock': 'scissors',
    'paper': 'rock',
    'scissors': 'paper',
}
a=input('Enter your choice. but it is limited ^_^: rock, paper, scissors')
if a not in items:
    print('pick again you idiot. you have only 3 options:', a)
else:
    comp_choice = random.choice(items)
    print(f'Computer chose: {comp_choice}')
    if a == comp_choice:
        print('ok it is a tie. let\'s play again!')
    elif beats[a] == comp_choice:
        print('i just felt heartful for you ok. it was intented!')
        player += 1
    else:
        print('I knew this coming. you suck in this game. dont take it personal though')
        computer += 1
    print(f'Score - Player: {player}, Computer: {computer}')
    
