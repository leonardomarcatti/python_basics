import sys

name:str = input('Digite seu nome: ')
age = input('Digite sua idade: ')

if not age.isnumeric():
   print('Desculpe, o campo idade só aceita números')
   sys.exit(0)

if name == '' or age == '':
   print('Desculpe, você deixou campos vazios')
   sys.exit(0)

age = int(age)

print(f'Seu nome é: {name} ')
print(f'Sua idade é: {age} ')
print(f'Seu nome invertido é {name[::-1]}')
print(f'Seu nome contém espaços em branco? {' ' in name}')
new_name:str = name.replace(' ', '') 
print(f'Seu nome tem {len(new_name)} letras')
print(f'A primeira letra de seu nome é: {name[0]}')
print(f'A última letra de seu nome é {name[len(name) - 1]}')
