def d(P: str, T: str) -> int:
    i = len(P)
    j = len(T)
    #print(f"P: {P[:i]}, T: {T[:j]}, i: {i}, j: {j}")
    
    if i == 0:
        return j
    elif j == 0:
        return i

    match_or_sub = d(P[:i - 1], T[:j - 1]) if (P[i - 1] == T[j - 1]) else (d(P[:i - 1], T[:j - 1]) + 1)
    extra_in_text = d(P, T[:j - 1]) + 1
    extra_in_pattern = d(P[:i - 1], T) + 1
    
    result = min(match_or_sub, extra_in_text, extra_in_pattern)

    return result


def cost(P: str, T: str) -> int:
    P = " " + P
    T = " " + T
    table = [[None for _ in range(len(T))] for _ in range(len(P))]

    return D(table, P, T)

def D(table: list, P: str, T: str):
    i = len(P) - 1
    j = len(T) - 1

    if table[i][j] != None:
        return table[i][j]
    elif i == 0:
        table[i][j] = j
        return j
    elif j == 0:
        table[i][j] = i
        return i
    else:
        match_or_sub = D(table, P[:i], T[:j]) if (P[i] == T[j]) else (D(table, P[:i], T[:j]) + 1)
        extra_in_text = D(table, P, T[:j]) + 1
        extra_in_pattern = D(table, P[:i], T) + 1

        result = min(match_or_sub, extra_in_text, extra_in_pattern)
        table[i][j] = result
        return result        
