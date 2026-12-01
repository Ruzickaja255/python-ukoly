# příklad na seznam - týdenní teploty

teploty = [2, 5.3, 7.5, 10.2, 10.2, 8.21, -5.3]
teploty.append(-10)        # přidá prvek na konec seznamu
print(teploty)
teploty.sort()        # seřadí seznam vzestupně
teploty.reverse()     # seřadí seznam sestupně
print(teploty[0])       # 0 je první index (vypíše první prvek seznamu)
print(teploty[3])

# algoritmus průměrné týdenní teploty
i = 0
soucet = 0
while i < len(teploty):
    soucet += teploty[i]
    i += 1        # proměnná, která řídí výběr prvku ze seznamu (obsahuje pořadové číslo prvku seznamu)
print (soucet / len(teploty))

print(f"Teplota poslední den: {teploty[len(teploty)-1]}")       # vypíše poslední prvek seznamu
print(f"Teplota poslední den: {teploty[-1]}")                   # vypíše poslední prvek seznamu

i = len(teploty)
while i > 0:
    i -= 1
    print(teploty[i])

i = -1
while i >= -len(teploty):
    print(teploty[i])
    i -= 1