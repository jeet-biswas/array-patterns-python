def count_palindromic_subarrays(values: list[int]) -> int:
    """Count nonempty contiguous palindromes including repeated occurrences; no mutation."""
    n = len(values)
    odd, even = [0]*n, [0]*n
    left, right = 0, -1
    for i in range(n):
        radius = 1 if i > right else min(odd[left+right-i], right-i+1)
        while i-radius >= 0 and i+radius < n and values[i-radius] == values[i+radius]: radius += 1
        odd[i] = radius
        if i+radius-1 > right: left, right = i-radius+1, i+radius-1
    left, right = 0, -1
    for i in range(n):
        radius = 0 if i > right else min(even[left+right-i+1], right-i+1)
        while i-radius-1 >= 0 and i+radius < n and values[i-radius-1] == values[i+radius]: radius += 1
        even[i] = radius
        if i+radius-1 > right: left, right = i-radius, i+radius-1
    return sum(odd)+sum(even)
