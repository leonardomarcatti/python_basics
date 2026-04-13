string: str = 'Leonardo'
myList: list = list('leo') # Trasnforma a string em um array/list

numbers:list = [10,20,30]
new_numbers:list = [40,50,60]

print(numbers)
#Métodos append, insert, delete, pop, clear, extend,...

numbers.append(40) # Adiciona ao final
print(numbers)

del numbers[-1]
print(numbers)

numbers.pop() # Remove do final
print(numbers)

numbers.extend(new_numbers) #adiciona elementos de um outra lista ao final da lista original
print(numbers)

numbers.remove(50) #remove um ítem específico
print(numbers)

numbers.insert(2, 'added') #adiciona a um índex específico
print(numbers)

numbers.clear()
print(numbers)

names:list = ['João', 'Maria', 'Eduardo', 'Mauro', 'Lucas', 'Fernanda']

name1, name2, name3, name4, name5, name6 = names #desempacotamento
print(name4) 

name7, *rest = names # *rest empacota o resto das variáveis

print(name7, rest)