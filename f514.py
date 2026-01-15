forras = open('szavak.txt', 'r', encoding='UTF-8')
kimenet = open('forditott_szavak.txt', 'w', encoding='UTF-8')

for sor in forras:
  kimenet.write(f'{sor.strip()[-1::-1]}\n')

forras.close()
kimenet.close()