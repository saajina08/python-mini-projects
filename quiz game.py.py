print("welcome to the quiz")

player=input(" do u want to play:  ")

if player .lower() != "yes" :
    quit("okay")
print(" okey let's play :) ")
          
score=0
question= input("what is the color of the sky= ")
if question == "blue":
    print("correct")
    score+=1
else:
    print("incorrect")

question= input("which planet is known a red planet= ")
if question == "mars":
    print("correct")
    score+=1
else:
    print("incorrect")


question= input("what is the chemical symbol for gold= ")
if question == "Au":
    print("correct")
    score+=1
else:
    print("incorrect")

print("ur score"+ str(score))




