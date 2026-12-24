# pypurs: raw
def foldr1Impl(f, xs):
    acc = xs[-1]
    for i in range(len(xs) - 2, -1, -1):
        acc = f(xs[i])(acc)
    return acc


def foldl1Impl(f, xs):
    acc = xs[0]
    for i in range(1, len(xs)):
        acc = f(acc)(xs[i])
    return acc


def traverse1Impl(apply_fn, map_fn, f):
    def _cons(x):
        def _g(xs):
            return (x, xs)

        return _g

    def _final(x):
        return (x, None)

    def _to_list(cell):
        out = []
        while cell is not None:
            out.append(cell[0])
            cell = cell[1]
        return out

    def _go(array):
        acc = map_fn(_final)(f(array[-1]))
        for i in range(len(array) - 2, -1, -1):
            acc = apply_fn(map_fn(_cons)(f(array[i])))(acc)
        return map_fn(_to_list)(acc)

    return _go
