def minimum_palindrome_partition_cuts(values: list[int]) -> int:
    """Minimum cuts into nonempty palindromic blocks; empty needs zero, no mutation."""
    n = len(values)
    if not n: return 0
    palindrome = [[False]*n for _ in range(n)]
    for left in range(n-1, -1, -1):
        for right in range(left, n):
            palindrome[left][right] = values[left] == values[right] and (right-left < 2 or palindrome[left+1][right-1])
    blocks = [0]+[n]*n
    for end in range(1, n+1):
        blocks[end] = min(blocks[start]+1 for start in range(end) if palindrome[start][end-1])
    return blocks[n]-1
