import math
'''a = int (input ('Please enter the first number: '))
b = int (input ('Please enter the second number: '))
a , b = input ('Please enter two numbers: ').split()
a , b = (int(a), int(b))'''

# entering multiple inputs in one statement
a , b, c = input ('Please enter three numbers: ').split()
# converting (casting) strings into numbers
a , b, c = (float(a), float(b),float(c))
sum = a + b +c
print ('The value entered for a =', a)
print ('The value entered for b =', b)
print ('The value entered for b =', c)
print (sum)
#print ('The sum of a and b is: ', round (sum,2), sep='|',end='***')
#print()
#print ('The power of a and b is: ', round (pow (a,b),2), sep='|',end='***')
#print()
#print ('The sqrt of a and b is: ', math.sqrt (a), sep='|',end='***')
print ('testing modf: ',math.modf(a))
print ('the largest number is: ', max (2,5,-1,3))
print ('the smallest number is: ', min (2,5,-1,3))

theModf = math.modf(a)
print (theModf)
print ("the whole part is: ",theModf[1])
print ("the fraction part is: ",theModf[0])