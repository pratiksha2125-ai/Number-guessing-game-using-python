
import random

print("========NUMBER GUSSING GAME=======")

max_attempts=10
print("\n I have selected number between 1 to 100 ")
print(f" You have to guess a number in {max_attempts} atempts.")

while True:
    secret_number=random.randint(1,100)
    attempts=0
    max_attempts=10
    
    while attempts < max_attempts:
        try:
            guess=int(input("\nEnter your guess number: "))
            attempts+=1
            if guess == secret_number:
                print(f"\n 👌👌👍Congratulation ! Tou guess the number in {attempts} attempts")
                break
            elif guess < secret_number:
                print(" 📉📉 Too Low!")
            elif guess > secret_number:
                print("\n📈📈 Too High")

            print(f"Attempts left:{max_attempts-attempts}")
        except ValueError:
            print("Please enter valid number  ")
        if attempts == max_attempts:
          
            print(f"\n ❌❌ Game Over! The correct number was {secret_number}")
            choice=input("Do you want to play again ?(yes/no)").lower()
            if choice !="yes":
             print("\nThanks for Playing")
             break
            