'''
   Existem parãmetros nomeados e não nomeados.
   Os parâmetros não nomeados são chamados de posicionais
'''

def division(x,y):
   return x/y

#parâmetros posicionais
print(division(4,2))

#parâmetros nomeados
print(division(y=4, x=2))


#Número variável de argumentos

numbers = (1,2,3,4,5,6,7,8,9)

def mySum(*args):
   total = 0
   for number in args:
      total += number

   print(f'Total da soma: {total}')

# mySum(*numbers)

print(sum(numbers))

print(numbers)
print(*numbers)