# příklad na seznam - týdenní teploty

def max(seznam):
    maximum = seznam[0]
    i = 1
    while i < len(seznam):
        if seznam[i] > maximum:
            maximum = seznam[i]
        i += 1
    return maximum

def min(seznam):
    minimum = seznam[0]
    i = 1
    while i < len(seznam):
        if seznam[i] < minimum:
            minimum = seznam[i]
        i += 1
    return minimum

teploty = [2, 5.3, 7.5, 10.2, 10.2, 8.21, -5.3]     # seznam týdenních teplot
print(f"Nejvyšší teplota: {max(teploty)}")          # pro výpis nejvyšší teploty použijeme vlastní funkci max
print(f"Nejnižší teplota: {min(teploty)}")          # pro výpis nejnižší teploty použijeme vlastní funkci min