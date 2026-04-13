#Interpolação de string com o caractere '%'

'''
   s - string
   d ou i - int
   f - float
   x ou X - Hexadecimal
'''

name:str = 'Leonardo'
price:float = 1243.45
string = '%s o valor do produto é R$%.2f' % (name, price)
print(string) 

# f-strings
variável:str = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
print(f'.{variável}')
print(f'.{variável: >100}.')
print(f'.{variável: <100}.')
print(f'.{variável: ^100}.')


print(f'{name} o valor do produto é R${price:.2f}')


# Fatiamento de strings
# string[inicio:fim:passo]

string: str = 'batata'
letter:dict = {}

for char in string:
   if letter.get(char):
      letter[char] += 1
   else :
      letter[char] = 1



print(string[::-1])
print(len(string))
newString = string[::-1]
print(newString)
print(string[0:len(string)-1:2])
print(letter)