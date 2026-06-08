import random

while True:
 
    choice = input("roll the dice?  y/n: ").lower()
    if choice == 'y':
     
       dei1 = random.randint(1,6)
       dei2 = random.randint(1,6)

       print(f"{dei1},{dei2}")
    elif   choice == 'n':
      print("thank you for playing the game")
      break
    else:
      print('invalid choice')
  
  
    
  

# Loop
#  ask: roll the dice?
# if user enters y 
# generate two random numbers
# print them
# if user enters n print thank you message
# terminate
# else
# print invalid choice