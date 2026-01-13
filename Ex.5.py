def dual_pivot_partition(key, a):
    if len(a) < 2:
        return 0, len(a)-1   

    pivot1, pivot2 = a[0], a[-1]
    
    if key(pivot1) > key(pivot2):
        a[0], a[-1] = a[-1], a[0]
        pivot1, pivot2 = pivot2, pivot1

    i = 1
    lt = 1 
    gt = len(a) - 2  

    while i <= gt:
        if key(a[i]) < key(pivot1):
            a[i], a[lt] = a[lt], a[i]
            lt += 1
            i += 1
        elif key(a[i]) > key(pivot2):
            a[i], a[gt] = a[gt], a[i]
            gt -= 1
        else:
            i += 1

    a[0], a[lt-1] = a[lt-1], a[0]
    a[-1], a[gt+1] = a[gt+1], a[-1]

    return lt-1, gt+1
