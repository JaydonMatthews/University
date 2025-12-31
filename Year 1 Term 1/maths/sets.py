U = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
A = {1, 2, 3, 4, 5,}
B = {1, 3, 5, 7, 9}
C = {3, 4, 8, 9}
D = {2, 4, 6, 8}
E = {3, 5}

def intersection():

    print('A ∩ B =', A.intersection(B))

    print('B ∩ C =', B.intersection(C))

    print('B ∩ D =', B.intersection(D))

    print('U ∩ C =', U.intersection(C))

def union():

    print('A U B =', A.union(B))

    print('A U C =', A.union(C))

    print('B U C =', B.union(C))

    print('U U A =', U.union(A))


print('D\A =', D.difference(A))

print('C\B =', C.difference(B))

print('A\C =', A.difference(C))

print('U\B =', U.difference(B))