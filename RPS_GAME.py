import random

choice_list = ("rock", "paper", "scissor")

print("Rock Paper Scissor")

uc = input("Enter your choice: ").lower()
cc = random.choice(choice_list)

print("Computer choice:", cc)

if uc == cc:
    print("Tie match")

elif uc == "rock":
    if cc == "paper":
        print("Computer wins")
    else:
        print("Rock smashes scissor")

elif uc == "paper":
    if cc == "scissor":
        print("Computer wins")
    else:
        print("Paper covers rock")

elif uc == "scissor":
    if cc == "rock":
        print("Computer wins")
    else:
        print("Scissor cuts paper")

else:
    print("Invalid choice")