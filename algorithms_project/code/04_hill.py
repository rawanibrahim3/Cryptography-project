"""Hill cipher — multiplies groups of letters by a key matrix, mod 26."""

def mod(a, m=26):
    return ((a % m) + m) % m

def gcd(a, b):
    return gcd(b, a % b) if b else abs(a)

def det(M):
    if len(M) == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))

def _adj(M):
    if len(M) == 2:
        return [[M[1][1], -M[0][1]], [-M[1][0], M[0][0]]]
    A = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    for i in range(3):
        for j in range(3):
            r = [x for x in range(3) if x != i]
            c = [x for x in range(3) if x != j]
            minor = M[r[0]][c[0]] * M[r[1]][c[1]] - M[r[0]][c[1]] * M[r[1]][c[0]]
            A[j][i] = (-1 if (i + j) % 2 else 1) * minor
    return A

def inverse(M):
    d = mod(det(M))
    for di in range(1, 26):
        if (d * di) % 26 == 1:
            adj = _adj(M)
            return {"di": di, "inv": [[mod(v * di) for v in row] for row in adj]}
    return None

def mul_vec(M, v):
    return [sum(m * v[j] for j, m in enumerate(row)) for row in M]

def hill(nums, M):
    out = []
    n = len(M)
    for i in range(0, len(nums), n):
        out.extend(mod(x) for x in mul_vec(M, nums[i:i + n]))
    return out
