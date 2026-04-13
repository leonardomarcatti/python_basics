def criar_saudacao(saudacao):
   def saudar(nome):
      return f'{saudacao} {nome}!'
   return saudar


boa_noite = criar_saudacao('Boa noite')
boa_tarde = criar_saudacao('Boa tarde')

print(boa_noite('Zé'))
print(boa_tarde('maria'))