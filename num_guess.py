import random 

target = random.randint(1, 5)

while True:
    userChoice = input("Guess the target or Quit : ")
    if(userChoice == "Quit"):
        break
    
    userChoice = int(userChoice)
    if(userChoice == target):
        print("Success : Correct Guess!!")
        break
    elif(userChoice < target):
        print("your num was too small. Take a bigger guess...")
    else:
        print("your num was too big. Take a smaller guess...")



print("-------GAME OVER-------")
