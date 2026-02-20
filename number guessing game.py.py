import random
num_to_guess = random.randint(1,100)
while True:
 try:
     guess=int(input("guess a num b/w 1 to 100:  "))
     
     if(guess < num_to_guess):
        print("too low")
     elif(guess > num_to_guess):
        print("too high")
     else:
        print("congrats! u guessed it right")
        break
 except ValueError:
     print("enter valid number")
 
