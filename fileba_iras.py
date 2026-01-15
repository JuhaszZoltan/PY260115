
# mode nevű paraméter lehetséges értékei: w, a, r (meg még sok minden)

# w (write) -> ha nem létezik a file, akkor létrehozza
# w (write)-> ha létezik a file, akkor a TELJES TARTALMÁT TÖRLI

# a (append) -> ha nem létezik, akkor létrehozza, ugyan úgy, mint a 'w'
# a (append) -> ha létezik, a file VÉGÉRE fűzi hozzá az új információt

file = open('masik.txt', 'a', encoding='UTF-8')

file.write('ez egy új sor\n')

file.write('ez meg egy másik sor!\n')

file.close()