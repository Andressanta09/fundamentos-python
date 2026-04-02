grade1, grade2, grade3 = input("please enter the first, second and third grades: ").split(',')
g1, g2, g3 = float(grade1), float(grade2), float(grade3)
avg = (g1 + g2 + g3)/3 # concatenates grade1 and grade2
print ("the avg is ", round (avg,2))#rounding the value of avg to 2 digits after decimal