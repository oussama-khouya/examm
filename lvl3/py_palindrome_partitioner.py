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

#cuts[start] + 1 number of cuts needs for the start prefix we chose as palindrome
#for end in range(1, len(s) + 1): Because we want to solve prefixes one by one:
#- First "a". end = 1 
#- Then "aa". end = 2 
#- Then "aab".
#- Then "aabc".

#best = end - 1  we cal alwyad so end if end is the len - 1 end -1 
