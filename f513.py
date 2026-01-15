forras = open('nevsor.txt', 'r', encoding='UTF-8')
kimenet = open('m.txt', 'w', encoding='UTF-8')

nevek:list[str] = []

for sor in forras:
  nevek.append(sor.strip())
  if nevek[-1].startswith('K'): print(nevek[-1])
  if nevek[-1].startswith('M'): kimenet.write(f'{nevek[-1]}\n')

kimenet.close()