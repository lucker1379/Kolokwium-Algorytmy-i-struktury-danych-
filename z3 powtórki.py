def WskażPowtórki(liczby):
    
    #return (indeks1, indeks2)
    #w wypadku braku powtórki zwrócić (-1,-1)

    sums = {}

    for i in range(len(liczby) - 2):
        s = liczby[i] + liczby[i + 1] + liczby[i + 2]

        if s in sums:
            return (sums[s], i)

        sums[s] = i

    return (-1, -1)
