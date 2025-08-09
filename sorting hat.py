# This code is to check which house you fall under in Harry Potter

question1 = int(input("Q1)Do you like Dawn or Dusk?\n 1)Dawn\n 2)Dusk\n"))

gryffindor = 0
ravenclaw = 0
hufflepuff = 0
slytherin = 0

if question1 == 1:
  gryffindor += 1
  ravenclaw += 1
elif question1 == 2:
  hufflepuff += 1
  slytherin += 1
else:
  print("Wrong input\n")

question2 = int(input("Q2)When I am dead, I want people to remember me as:\n 1)The Good\n 2)The Great\n 3)The Wise\n 4)The Bold\n"))

if question2 == 1:
  hufflepuff += 2
elif question2 == 2:
  slytherin += 2
elif question2 == 3:
  ravenclaw += 2
elif question2 == 4:
  gryffindor += 2
else:
  print("Wrong input\n")

question3 = int(input("Which kind of instruments most pleases your ear?\n 1)The violin\n 2)The trumpet\n 3)The piano\n 4)The drum\n"))

if question3 == 1:
  slytherin += 4
elif question3 == 2:
  hufflepuff += 4
elif question3 == 3:
  ravenclaw += 4
elif question3 == 4:
  gryffindor += 4
else:
  print("Wrong input\n")

print(f"Slytherin has {slytherin} points")
print(f"Hufflepuff has {hufflepuff} points")
print(f"Ravenclaw has {ravenclaw} points")
print(f"Gryffindor has {gryffindor} points")

if slytherin > hufflepuff and slytherin > ravenclaw and slytherin > gryffindor:
  print("\nSlytherin has the most points")
elif hufflepuff > slytherin and hufflepuff > ravenclaw and hufflepuff > gryffindor:
  print("\nHufflepuff has the most points")
elif ravenclaw > slytherin and ravenclaw > hufflepuff and ravenclaw > gryffindor:
  print("\nRavenclaw has the most points")
else:
  print("\nGryffindor has the most points")