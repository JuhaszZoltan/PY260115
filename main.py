from module import Diak

diakok:list[Diak] = []
file = open("diakok.txt", 'r', encoding='UTF-8')
for sor in file: diakok.append(Diak(sor))

print(f'diakok szama a listaban: {len(diakok)} fo')

print(f'elso diak neve: {diakok[0].vezeteknev} {diakok[0].keresztnev}')

ffsz:int=0
for d in diakok:
  if d.nem: ffsz += 1
print(f'fiuk aranya: {ffsz / len(diakok) * 100}%')

lanyok:list[Diak] = []
for d in diakok:
  if not d.nem: lanyok.append(d)

for l in lanyok: print(l.keresztnev)

ossz_suly:float = 0
for l in lanyok: ossz_suly += l.suly
print(f'lanyok atlagos testsulya: {ossz_suly / len(lanyok):.2f} kg')

for d in diakok:
  if d.keresztnev[0] == d.vezeteknev[0]:
    print(f'{d.vezeteknev} {d.keresztnev}')

maxi:int = 0
for i in range(1, len(diakok)):
  if diakok[i].suly > diakok[maxi].suly:
    maxi = i

print(f'legnagyobb testtomegu diak: {diakok[maxi].vezeteknev} {diakok[maxi].keresztnev} ({diakok[maxi].suly} kg)')