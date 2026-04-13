import os

mylist:list = []
loop = True

while loop:
   print('Selecione um opção')
   option = str(input('[I]nserir - [A]pagar - [L]istar - [S]air : ')).lower()

   if option == 'i':
      os.system('clear')
      value = str(input('Insira o ítem: '))
      mylist.append(value)

   if option == 'a':
      os.system('clear')
      value = str(input('Insira o ítem: '))

      try:
         mylist.remove(value)
         
      except ValueError:
         print('Exxe elemento não existe na lista. Tente novamente.')

   if option == 'l':
      os.system('clear')
      print(f'Sua lista: {mylist}\n\n')

   if option == 's':
      loop = False
      os.system('clear')

   if option not in ['i', 'a', 'l', 's']:
      os.system('clear')
      print('Use apenas uma das opões listadas')