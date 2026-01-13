def create_random_tuples(n, k, types=None):
    import random
    import string

    if types is None:
        types = [int] * k

    if len(types) != k:
        raise ValueError("Length of types must be equal to k")

    def random_element(t):
        if t == int:
            return random.randint(0, 1000)
        elif t == float:
            return random.uniform(0.0, 1000.0)
        elif t == str:
            return ''.join(random.choices(string.ascii_letters + string.digits, k=5))
        else:
            raise ValueError(f"Unsupported type: {t}")

    return [tuple(random_element(t) for t in types) for _ in range(n)]

tuples_list = create_random_tuples(10, 3, [int, float, str])

sorted_by_first = sorted(tuples_list, key=lambda x: x[0])
sorted_by_second = sorted(tuples_list, key=lambda x: x[1])
sorted_by_third = sorted(tuples_list, key=lambda x: x[2])

print("Original:", tuples_list)
print("Sorted by first:", sorted_by_first)
print("Sorted by second:", sorted_by_second)
print("Sorted by third:", sorted_by_third)
