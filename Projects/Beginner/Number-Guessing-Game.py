import random 
score = 100
scret = random.randint(1, 100)
while score > 0 :
    guess = input("Enter your guess: ")

    if not guess.isdigit():
        print("enter a valid number!  Untitled1.ipynb:8 - Number-Guessing-Game.py:8")
        continue
    guess = int(guess)
    
    if guess == scret :
       print ("correct answer  Untitled1.ipynb:13 - Number-Guessing-Game.py:13")
       break
    
    elif guess > scret :
        print ("go lower!  Untitled1.ipynb:17 - Number-Guessing-Game.py:17")
    else :
        print ("go higher!  Untitled1.ipynb:19 - Number-Guessing-Game.py:19")
        
    score -= 10
    print ("your score :  Untitled1.ipynb:22 - Number-Guessing-Game.py:22",score)
if score == 0 :
    print("LOST : no more chance!  Untitled1.ipynb:24 - Number-Guessing-Game.py:24")
    print("the scret number :  Untitled1.ipynb:25 - Number-Guessing-Game.py:25",scret)

