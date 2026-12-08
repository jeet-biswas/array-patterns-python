def longest_palindromic_subsequence_length(values: list[int]) -> int:
    """Length of the longest palindromic subsequence; empty zero, input unchanged."""
    n = len(values)
    dp = [0]*n
    for left in range(n-1, -1, -1):
        diagonal = 0
        dp[left] = 1
        for right in range(left+1, n):
            old = dp[right]
            dp[right] = diagonal+2 if values[left] == values[right] else max(dp[right], dp[right-1])
            diagonal = old
    return dp[-1] if dp else 0
