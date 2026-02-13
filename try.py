number = input('Qual o quadrado de: ')

try:
   number = int(number)
   print(number ** 2 )
except:
   print('Por favor digite apenas números')
   
