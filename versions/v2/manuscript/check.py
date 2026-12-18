from collections import Counter


def remainder(value, modulus):
    while value and value.bit_length() >= modulus.bit_length():
        value ^= modulus << (value.bit_length() - modulus.bit_length())
    return value


def multiply(left, right, modulus):
    result = 0
    while right:
        if right & 1:
            result ^= left
        left = remainder(left << 1, modulus)
        right >>= 1
    return result


def gcd(left, right):
    while right:
        left, right = right, remainder(left, right)
    return left


def irreducible(degree):
    size = 1 << degree
    for candidate in range(size + 1, size * 2, 2):
        if all(remainder(candidate, divisor) for divisor in range(2, 1 << (degree // 2 + 1))):
            return candidate
    raise AssertionError("No irreducible polynomial found")


def check_small_fields():
    expected = {2: [2, 1, 0], 3: [6, 4, 2, 1, 0],
                7: [42, 36, 30, 25, 21, 17, 12, 7, 0]}
    for size in (2, 3, 7, 4):
        points = [(left, right) for left in range(size) for right in range(size)]
        counts = []
        for step in range(size * size + 1):
            counts.append(sum(right != 0 for left, right in points))
            if not counts[-1]:
                break
            if size == 4:
                points = [(left ^ right, multiply(left, right, 7)) for left, right in points]
            else:
                points = [((left + right) % size, (left * right) % size) for left, right in points]
        assert counts[-1] == 0
        if size in expected:
            assert counts == expected[size]
        print(f"F_{size}: counts outside loops {counts}")


def check_seed():
    modulus = 0b10011
    vertices = [(2, 12), (14, 11), (5, 8), (13, 14), (3, 10),
                (9, 13), (4, 15), (11, 9)]
    assert len(set(vertices)) == 8
    for (left, right), successor in zip(vertices, vertices[1:] + vertices[:1]):
        assert (left ^ right, multiply(left, right, modulus)) == successor
    print("F_16: eight distinct vertices and closing edge verified")


def check_binary(degree):
    size = 1 << degree
    modulus = irreducible(degree)
    successor = [value ^ multiply(value, value, modulus) for value in range(size)]
    for value in range(size):
        odd_vertex = (1 ^ value, value)
        assert (odd_vertex[0] ^ odd_vertex[1],
                multiply(*odd_vertex, modulus)) == (1, successor[value])
    visited = set()
    histogram = Counter()
    for start in range(size):
        orbit = []
        positions = {}
        value = start
        while value not in visited and value not in positions:
            positions[value] = len(orbit)
            orbit.append(value)
            value = successor[value]
        if value in positions and value != 0:
            period = len(orbit) - positions[value]
            histogram[period] += 1
        visited.update(orbit)

    power = degree & -degree
    periodic_modulus = sum(1 << index for index in range(0, degree, power))
    assert sum(period * count for period, count in histogram.items()) == (1 << (degree - power)) - 1
    predicted = [0] * size
    residue = remainder(1, periodic_modulus)
    for period in range(1, size):
        residue = multiply(residue, 3, periodic_modulus)
        fixed = (1 << (gcd(periodic_modulus, residue ^ 1).bit_length() - 1)) - 1
        exact = fixed - predicted[period]
        assert exact >= 0 and exact % period == 0
        assert exact // period == histogram[period]
        for multiple in range(period * 2, size, period):
            predicted[multiple] += exact
    longest = max(histogram, default=0)
    if degree != power:
        assert longest % degree == 0
        residue = 1
        for order in range(1, size):
            residue = multiply(residue, 3, periodic_modulus)
            if residue == 1:
                break
        assert order == longest
        odd = degree // power
        if (odd + 1) & odd == 0:
            assert longest == degree
    else:
        assert longest == 0
    cycle_counts = sorted((2 * period, count) for period, count in histogram.items())
    if degree == 17:
        assert cycle_counts == [(170, 3), (510, 256)]
    print(f"n={degree}, modulus={modulus:#x}, (length, cycle count)={cycle_counts}")


if __name__ == "__main__":
    check_small_fields()
    check_seed()
    for degree in range(2, 13):
        check_binary(degree)
    check_binary(17)
