def lomuto_partition(key, a):
    pivot = a[-1]  
    i = -1  
    for j in range(len(a) - 1):
        if key(a[j]) <= key(pivot):
            i += 1
            a[i], a[j] = a[j], a[i]  
    a[i + 1], a[-1] = a[-1], a[i + 1]
    return i + 1 
