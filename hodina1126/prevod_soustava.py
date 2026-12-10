def cifra_na_znak(hodnota):
    if hodnota >= 0 and hodnota <= 9:
        return str(hodnota)
    elif hodnota == 10:
        return "A"
    elif hodnota == 11:
        return "B"
    elif hodnota == 12:
        return "C"
    elif hodnota == 13:
        return "D"
    elif hodnota == 14:
        return "E"
    elif hodnota == 15:
        return "F"
    else:
        return ""


def preved_soustavu(cislo, zaklad):
    # kontrola datových typů a platných vstupů
    if type(cislo) is not int or type(zaklad) is not int:
        return None
    if cislo < 0:
        return None
    if zaklad != 2 and zaklad != 8 and zaklad != 16:
        return None

    # Speciální případ pro nulu
    if cislo == 0:
        return "0"

    vysledek = ""
    aktualni_cislo = cislo

    while aktualni_cislo > 0:
        zbytek = aktualni_cislo % zaklad
        znak = cifra_na_znak(zbytek)
        vysledek = znak + vysledek
        aktualni_cislo = aktualni_cislo // zaklad

    return vysledek


# převodní tabulka pro čísla 0 až 16
od_cisla = 0
do_cisla = 16

print("DEC\t|\tBIN\t|\tOCT\t|\tHEX")
print("-----------------------------------------------------------")

i = od_cisla
while i <= do_cisla:
    dec_text = str(i)
    bin_text = preved_soustavu(i, 2)
    oct_text = preved_soustavu(i, 8)
    hex_text = preved_soustavu(i, 16)

    print(dec_text + "\t|\t" + bin_text + "\t|\t" + oct_text + "\t|\t" + hex_text)
    i = i + 1

# kontrola chybových stavů
print("Test neplatného čísla:", preved_soustavu(-3, 2))
print("Test neplatného základu:", preved_soustavu(10, 5))
