# pypurs: raw
def peekImpl(i, xs):
    return xs[i]


def pokeImpl(i, a, xs):
    xs[i] = a
