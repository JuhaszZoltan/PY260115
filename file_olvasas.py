file = open(file='diakok.txt', mode='r', encoding='UTF-8')

ffdb:int = 0
ssz:int = 0
for sor in file:
  darabok:list[str] = sor.strip().split(' ')
  if darabok[-1] == 'fiú': ffdb += 1
  ssz += 1

print(f'fiúk aránya: {ffdb / ssz * 100}%')
print(f'lányok aránya: {100 - (ffdb / ssz * 100)}%')