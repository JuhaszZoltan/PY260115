forras = open('jozsef_attila_vegul.txt', 'r', encoding='UTF-8')
kimenet = open('nagybetus_vegul.txt', 'w', encoding='UTF-8')

for fsor in forras:
  kimenet.write(fsor.upper())

print('kész!')