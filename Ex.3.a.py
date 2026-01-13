def merge_sorted_lists(lists, key):
    if not lists:
        return []
    
    merged = lists[0]
    
    for lst in lists[1:]:
        merged = merge(key, lst, merged)
        if merged is None: 
            return None
    
    return merged
