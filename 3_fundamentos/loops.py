# pyramid: list = [1,3,5,7,9,11]

# for i in pyramid[::-1]:
#    print(f' {('*'*i).center(pyramid[len(pyramid)-1])}')
   
# for i2 in pyramid:
#    if i2 == 1:
#       continue
#    print(f' {('*'*i2).center(pyramid[len(pyramid)-1])}')


# name:str = input('Digite seu nome e tecle enter. Se não digitar seu nome o programa explode. ')

# while name!= '':
#    print(f'Seu nome é: {name}')
#    name:str = input('Digite seu nome: ')

# count = 0

# while count <= 5:
#    count +=1
#    if count == 3:
#       continue

#    print(count)   
   

# name:str = 'Leonardo Marcatti da Silva'
# length = len(name) - 1
# newName:str = ''
# index = 0

# while index <= length:
#    if name[index] != '':
#       newName += (f'*{name[index]}')
      
#    index +=1
# print(newName)

# text: str = 'Python'
# index:int = 0


# for character in text:
#    print(character, index)
#    index +=1


numbers = range(0, 5, 1) # range(start, stop, step)

for number in numbers:
   if number == 3:
      continue;
   print(number)

names:list = ['João', 'Maria', 'Eduardo', 'Mauro', 'Lucas', 'Fernanda']

for index, name in enumerate(names): 
   print(index, name)