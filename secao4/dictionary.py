'''
   Dicionários são estruturas de dados do tipo chave valor.
   Cada chave pode ser considerada um índice.

'''

pessoa:dict = {
   'name' : 'Leonardo',
   'birth': 1978,
   'height': 180,
   'addresses': [
      {'street': 'Tal', 'number': 123 },
      {'street': 'Another', 'number': 321 },
   ],
   'school': 'UFMG',
   'city': 'Marechal',
   'age': 44
}

# Uma chave pode estar ausente em um dicionário. Esta chave pode estar presente no futuro e criamos um valor padrão para ela.
# Se a chave existir a função não faz nada 
pessoa.setdefault('age', 0)

print(pessoa['height'])
print(pessoa['age'])

print((pessoa.items()))
