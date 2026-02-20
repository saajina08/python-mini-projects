import random
print("welcome ")
randompass="ghFDHXZJCK,k124576#@$%@#%hfgjsgdvbjhgf"
noofpass=int(input("ent ur no of pass need: "))
nooflength=int(input("ent ur no of pass length need: "))
print("here is ur pass")

for i in range( noofpass):
      passs = ""
      for j in range(nooflength):
          passs = passs+random.choice(randompass)
      print(passs)
