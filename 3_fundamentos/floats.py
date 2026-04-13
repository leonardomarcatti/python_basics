
#  A soma entre dois números flutuantes nem sempre é muito precisa

number1:float = 0.1
number2:float = 0.7
result:float = number1 + number2

print(f'Resultado da soma 0.1 + 0.7 = {result}')

# Formas de arredondar
print(f'Resultado da soma 0.1 + 0.7 = {result:.2f}')
print(f'Resultado da soma 0.1 + 0.7 = {round(result, 4)}')

# Outra forma de resolver problemas de casas decimais é utilizando o pacote Decimal
from decimal import Decimal

numberA = Decimal('0.1')
numberB = Decimal('0.7')
result2 = numberA + numberB

print(f'Resultado da soma 0.1 + 0.7 = {result2}')