
def findUnion(a, b):
    i = j = 0
    n, m = len(a), len(b)
    c = []

    def add_unique(val):
        if not c or c[-1] != val:
            c.append(val)

    while i < n and j < m:
        if a[i] == b[j]:
            add_unique(a[i])
            i += 1
            j += 1
        elif a[i] < b[j]:
            add_unique(a[i])
            i += 1
        else:
            add_unique(b[j])
            j += 1

    while i < n:
        add_unique(a[i])
        i += 1

    while j < m:
        add_unique(b[j])
        j += 1
    return c

a = [1, 2, 3, 4, 5]
b = [1, 2, 3, 6, 7]
print(findUnion(a,b))
