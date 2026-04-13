secret_word: str = 'perfume'
display_word:list = ['?'] * len(secret_word)
tries: int = 0
input_letter: str = str(input('Digite uma letra: '))


while len(input_letter) > 1:
   input_letter: str = str(input('Digite apenas uma letra: '))

for i, letter in enumerate(secret_word):
   if input_letter == letter:
      display_word[i] = letter
   else:
      display_word[i] = '?'

print(''.join(display_word))


while secret_word != (''.join(display_word)):
   input_letter: str = str(input('Digite uma letra: '))
   for i, letter in enumerate(secret_word):
      if input_letter == letter:
         display_word[i] = input_letter
         
   print(''.join(display_word))
