def hoare_partition(key, a):
    pivot = a[0]  
    i = 0
    j = len(a) - 1

    while True:
        while key(a[i]) < key(pivot):
            i += 1
        while key(a[j]) > key(pivot):
            j -= 1
        if i >= j:
            return i 
        a[i], a[j] = a[j], a[i]
        i += 1
        j -= 1

