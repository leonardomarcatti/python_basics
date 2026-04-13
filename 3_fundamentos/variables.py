from datetime import date


name = 'Leo'
age = 47
b = bool(1)
print(age, type(name), sep=' - ', end='\n')
print(b, type(b), sep=' - ', end='\n')

ano_atual:int = date.today().year

nome:str = 'Leonardo'
sobrenome:str = 'Marcatti da Silva'
idade:int = 47
nascimento:int = 1978
maior:bool = (ano_atual - nascimento) > 18 
altura:float = 1.8

print('Nome: ', nome)
print('Sobrenome: ', sobrenome)
print('Idade: ', idade)
print('Ano de nascimento: ', nascimento)
print('É maior de idade? ', maior)
print('Altura em metros', altura)

# Quando uma variável é escrita em caixa alta consideramos como sendo uma constante.

RADAR = 60
LOCAL = 100
RANGE = 1

car_speed = 61
car_place = 99

car_in_range:bool = car_place >= (LOCAL - RANGE) and car_place <= (LOCAL + RANGE)
car_over_speed:bool = car_speed > RADAR

car_ticketed: bool = car_in_range and car_over_speed

if car_ticketed:
   print('Carro multado!')
   