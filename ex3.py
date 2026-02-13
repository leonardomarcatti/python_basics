phrase = 'O Python é uma linguagem de programação multiparadigma. Python foi criafo por Guido van Rossum.'

def countCharacters(element: str):
   myList: dict = {}
   index: int = 0
   element = element.lower()

   while index < len(element):
      current_character = element[index]

      if current_character != ' ':
         if current_character not in myList:
            myList[current_character] = 1
         else:
            myList[current_character] += 1

      index += 1

   sortedList: dict = dict(sorted(myList.items(), key=lambda x: x[1]))
   key = next(reversed(sortedList.keys()))
   value = next(reversed(sortedList.values()))

   return [key, value]


print(countCharacters(phrase))
 