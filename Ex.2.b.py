def sorted_is(key, a):
    for i in range(len(a) - 1):
        if key(a[i]) > key(a[i + 1]):
            return False
    return True

def merge(key, b, a):
    if not sorted_is(key, a) or not sorted_is(key, b):
        return None
    
    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if key(a[i]) <= key(b[j]):
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result
