import random
computer_number=random.randint(1,100)         #Pick a random number between 1 and 100   
chance=3
score=0

while chance>0:                                #Acts like lifelines in the game
    try:
        user_guess=int(input("Make a guess:")) #Taking user input 
    except ValueError:
        print("Enter numbers only")
        continue
    
    #Accept only positive number
    if user_guess>0:
        difference=abs(computer_number-user_guess)
    else:
        print("Please enter positive number")
        continue
    chance-=1
    
    
    #condition checking
    if difference == 0:
        score+=7
        print("Guessed correctly..!")
        break
    elif difference <= 10:
        score+=3
        print("Very close")
    elif difference <= 20:
        score+=2
        print("Close")
    elif difference <= 40:
        score+=1
        print("A little far")
    else:
        print("Far away")
        
    print(f"Chances left: {chance}")

#Win declaration
if(score>6):
    print("\nGreat job !You win")
else:
    print("\nYou lost !better luck next time")
    
#Final score
print("Your score:",score,"\n")