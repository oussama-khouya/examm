def palindrome_partitioner(s: str) -> int:
    if not s:
        return 0
    cuts = [-1]
    for end in range(1, len(s) + 1):
        best = end - 1
        for start in range(end):
            part = s[start:end]
            if part == part[::-1]:
                best = min(best, cuts[start] + 1)
        cuts.append(best)
    return cuts[-1]