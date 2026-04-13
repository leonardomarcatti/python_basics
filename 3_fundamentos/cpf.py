insertedCPF:str = str(input('Digite seu CPF: '))

digit_1:int = 0
digit_2:int = 0

for i,digit in enumerate(insertedCPF):
   if i < 9:
      digit_1 += int(digit) * (10 - i)
   
digit_1 =  (digit_1 * 10) % 11

if digit_1 > 9:
   digit_1 = 0

print(digit_1)

for i,digit in enumerate(insertedCPF):
   if i < 9:
      digit_2 += int(digit) * (11 - i)

digit_2 += digit_1 * 2
   
digit_2 = (digit_2 * 10) % 11

if digit_2 > 9:
   digit_2 = 0

print(digit_2)