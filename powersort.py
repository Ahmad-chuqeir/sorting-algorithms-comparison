def run_ende(a, start):
    """Find the end of a natural run; reverse strictly descending runs."""
    end = start + 1
    if end == len(a):
        return end
    if a[end] < a[start]:
        while end < len(a) and a[end] < a[end - 1]:
            end += 1
        a[start:end] = reversed(a[start:end])
    else:
        while end < len(a) and a[end] >= a[end - 1]:
            end += 1
    return end


def node_power(left, middle, right, n):
    """First differing binary digit of two normalized run midpoints."""
    x, y = left + middle, middle + right
    denominator = 2 * n
    power = 0
    while True:
        power += 1
        x *= 2
        y *= 2
        bx, x = divmod(x, denominator)
        by, y = divmod(y, denominator)
        if bx != by:
            return power


def merge(a, left, middle, right):
    first, second = a[left:middle], a[middle:right]
    i = j = 0
    k = left
    while i < len(first) and j < len(second):
        if first[i] <= second[j]:
            a[k] = first[i]
            i += 1
        else:
            a[k] = second[j]
            j += 1
        k += 1
    a[k:right] = first[i:] + second[j:]


def powersort(a):
    n = len(a)
    if n < 2:
        return a
    stack = []
    left, middle = 0, run_ende(a, 0)
    while middle < n:
        right = run_ende(a, middle)
        p = node_power(left, middle, right, n)
        while stack and stack[-1][2] >= p:
            start, end, _ = stack.pop()
            merge(a, start, end, middle)
            left = start
        stack.append((left, middle, p))
        left, middle = middle, right
    while stack:
        start, end, _ = stack.pop()
        merge(a, start, end, n)
    return a
