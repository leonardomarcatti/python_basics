
def multiplyNumbers(*args):
   total: int = 1
   for number in args:
      total *= number

   return total

def evenOrOdd(number):
   if number%2 == 0:
      return 'Par'
   else:
      return 'Ímpar'


print(multiplyNumbers(1,2,3))

print(evenOrOdd(8))


