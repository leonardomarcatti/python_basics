from datetime import datetime

valor = input('Digite um número inteiro: ')

try:
   valor = int(valor)

   if valor % 2 == 0:
      print('Seu número é par!')
   else:
      print('Seu número é ímpar!')

except:
   print('Você não digitou um número inteiro')


hour = datetime.now().hour

if hour >=0 and hour < 12:
   print('Bom dia')
elif hour >=12 and hour < 18:
   print('Boa tarde')
else:
   print('Boa noite')
   
