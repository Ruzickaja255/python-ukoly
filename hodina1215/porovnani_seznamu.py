def porovnej_seznamy(s1,s2):
        i=0
        pocets1 = 0
        while i < len(s1):
            if s1[i] < 0:
                pocets1 += 1
            i += 1
        i=0
        pocets2=0
        while i < len(s2):
            if s2[i] < 0:
                pocets2 += 1
            i += 1
        if pocets1==pocets2:
            return "Stejný"
        elif pocets1>pocets2:
            return "První"
        else:
            return "Druhý"
        
seznam1 = [1,-5,3,-7,-9,2]
seznam2 = [-5,2,-7]
print(f"vysledek porovnání seznamů (počet záporných hodnot): {porovnej_seznamy(seznam1,seznam2)}")