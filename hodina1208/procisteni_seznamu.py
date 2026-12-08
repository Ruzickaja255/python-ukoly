def filtr_primy_pristup(seznam):
    i = 0
    nove_s = []
    while i < len(seznam):
        vybrany_prvek = seznam[i]
        if vybrany_prvek >= 0:
            nove_s.append(vybrany_prvek)
        i += 1
    return nove_s

s=[3,-1,2,9,-3,-5,4,0]
print(s)


pocitadlo = 0
while pocitadlo < len(s):
    prvek = s.pop(0)
    if prvek >= 0:
        s.append(prvek)
    pocitadlo += 1

print(s)