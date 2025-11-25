import random
print("Welcome to 'whose wallet?'")
print("You will give me a list of names, and i will pick a person to pay")
names = input("if you're ready, enter the names seperated by comma: ").split(", ")

print(f"Please ask, '{random.choice(names)}' to take his wallet out. Dinner is on him")