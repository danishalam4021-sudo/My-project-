import random 

number = random.randint(1, 100)
solved=False

print("Guess the number")

while not solved:
    guess=int(input())
    
    if guess > number:
            print("your number was too small. take a bigger guess..")
            elif guess < number:
                 print("your number was too big. take a small guess")
                 else:
                    print("correct")
solved=True

                print("-----GAME OVER-----")