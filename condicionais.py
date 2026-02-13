
import sys

number1 = input('Digite um número: ')
number2 = input('Digite outro número: ')
total:float = 0

if not number1.isalpha() and not number2.isalpha():
   number1 = float(number1)
   number2 = float(number2)
   total = number2 + number1

else:
   print('Não é possível fazer a soma')
   sys.exit(0)

print(f'A soma dos números é {total}')