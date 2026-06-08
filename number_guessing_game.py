import random

number_to_guess = random.randint(1,100)
while True:
  

   try:
      guess = int(input('guess the number between 1 and 100: '))
      if guess < number_to_guess:
          print('Too low!')
      elif guess > number_to_guess:
          print('Too high!')  
      else:
          print('Congratulations! you guess the number')  
          break

            
   except ValueError:    
       print('please enter the valid number')

    



# generate random number
# ask the user guess
# if not valid number
# print an error
# if number < guess
# prnit  too low
# if number > guess
# print too high
# else 
# print well done
