import random
print("-"*150)
text="Welcome to the Rock Paper Scissor! ✊✌️🖐️"
print(text.center(150))
print("-"*150)
name=input("Enter your name: ")
cs=0
us=0
while True:
    
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")
    print("4. Exit")
    choice = input("Enter your choice: (1,2,3,4) ")

    if choice == '4':
        print("Thanks for playing.")
        break
    if choice not in ["1",'2','3']:
        print("Enter a valid choice. (1,2,3,4) ")
        continue
    u=['Rock','Paper','Scissors']
    s=random.choice(u)
    if (choice == "1" and s == "Rock") or (choice == '2' and s == "Paper") or (choice == "3" and s == "Scissors"):
        print("Tie")
    elif choice == "1" and s == "Paper":
        print("You lost")
        cs+=1
    elif choice == '2' and s== "Scissors":
        print("You lost")
        cs+=1
    elif choice == '3' and s== "Rock":
        print("You lost")
        cs+=1

    else:
        print("You won")
        us+=1

print("Your Score: ",us)
print("Computer Score: ",cs)