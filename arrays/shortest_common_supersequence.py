def shortest_common_supersequence(first: list[int], second: list[int]) -> list[int]:
    """Shortest array containing both inputs as subsequences; ties favor first, no mutation."""
    n, m = len(first), len(second)
    dp = [[0]*(m+1) for _ in range(n+1)]
    for i in range(n, -1, -1):
        for j in range(m, -1, -1):
            if i == n: dp[i][j] = m-j
            elif j == m: dp[i][j] = n-i
            elif first[i] == second[j]: dp[i][j] = 1+dp[i+1][j+1]
            else: dp[i][j] = 1+min(dp[i+1][j], dp[i][j+1])
    result = []
    i = j = 0
    while i < n and j < m:
        if first[i] == second[j]:
            result.append(first[i])
            i, j = i+1, j+1
        elif dp[i+1][j] <= dp[i][j+1]:
            result.append(first[i])
            i += 1
        else:
            result.append(second[j])
            j += 1
    result.extend(first[i:])
    result.extend(second[j:])
    return result
