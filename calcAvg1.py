# this program calcualtes the averge of 3 scores and checks the value of avg.
# indent. is a technique used to structure the python program, its required.
'''I create 3 variables and
assign values of strings, floats and integers
then I calc. the average of the three numbers and print.'''

lastName = "Karim"  # string
classCose = 'aml1214'  # string
score1 = 45.5  # float
score2 = 30.75  # float
score3 = 45  # integer
avg = (score1 + score2 + score3) / 3
print(lastName)
print("the average is: ", avg)
if (avg >= 50):
    newAvg = avg + (avg * 0.10)
    print("the new ang is ", newAvg,lastName)
    print('its passing.')
    print("you can proceed to the advanced course")
else:
    print("its failing.")
    print("you may repeat the course")
print()
print("thanks!")


