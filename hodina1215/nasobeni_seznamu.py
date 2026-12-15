def nasobeni_seznamu(seznam):
    i=0
    while i < len (seznam):
        seznam[i] *= 2
        i += 1
    return seznam

seznam = [1,2,3,4,5]
print(f"zdvojnásobený seznam: {nasobeni_seznamu(seznam)}")