print('='*100)
print('O P E R A D O R E S'.center(100))
print('='*100)
print(f'Soma 3+3: {3+3}')
print(f'Subtração 10-3: {10-3}')
print(f'Multiplicação 3x3: {3*3}')
print(f'Divisão 8/3: {8/3:.4f}')
print(f'Divisão Inteira 10 por 3: {10//3:.2f}')
print(f'Resto divisão 10 por 3: {10 % 3:.2f}')
print(f'Potência 10 a 2: {10 ** 2}')

nome: str = 'Leo'
altura: float = 1.8
peso:int = 85
imc:float = peso/(altura**2)

print(f'{nome} tem IMC: {imc:.4f}')