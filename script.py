import random
secret_number = random.randint(1,10)
if guess == secret_number:
  print("You got it! Nice job.")
else:
  print(f"Nope! The number was {secret_number}.")
  
