import random
print(random.random()) #returns 0 to 1 float
t1 = (10, 20, 30, 40, 50)# a tuple
l1 = [1, 2, 3, 4, 5]# a list
print()
print (random.choice(t1))#randomly selects one element from t1
print()
print (random.uniform(3, 8)) #randomly selects one float between 3 and 8
print()
print (random.randint(3, 8))#randomly selects one integer between 3 and 8
print()
random.shuffle(l1)
#l2 = l1
print(l1)

newL = list(t1)
random.shuffle(newL)
print (newL)
