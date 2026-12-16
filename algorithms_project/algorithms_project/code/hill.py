"""Hill cipher: encrypts blocks of letters by multiplying them with a key matrix, mod 26."""


def mod(a, m=26):
    return ((a % m) + m) % m


def gcd(a, b):
    return gcd(b, a % b) if b else abs(a)


def det(M):
    """Determinant of a 2x2 or 3x3 matrix."""
    if len(M) == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def adj(M):
    """Adjugate matrix (transpose of the cofactors)."""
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
    """Inverse of M mod 26, or None when det(M) shares a factor with 26 (no inverse exists)."""
    d = mod(det(M))
    for di in range(1, 26):
        if (d * di) % 26 == 1:                      # di is the inverse of the determinant
            return {'di': di, 'inv': [[mod(v * di) for v in row] for row in adj(M)]}
    return None


def mul_vec(M, v):
    return [sum(m * v[j] for j, m in enumerate(row)) for row in M]


def hill(nums, M):
    """Encrypt a list of letter numbers (A=0 .. Z=25) block by block."""
    out = []
    n = len(M)
    for i in range(0, len(nums), n):
        out.extend(mod(x) for x in mul_vec(M, nums[i:i + n]))
    return out


if __name__ == '__main__':
    K = [[3, 3], [2, 5]]
    enc = hill([7, 8, 11, 11], K)           # "HILL"
    print(enc)                              # [19, 2, 14, 25]  (the encrypted numbers)
    print(hill(enc, inverse(K)['inv']))     # back to [7, 8, 11, 11]
