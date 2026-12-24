# pypurs: raw
from functools import cmp_to_key


def rangeImpl(start, end):
    if start <= end:
        return list(range(start, end + 1))
    return list(range(start, end - 1, -1))


def replicateImpl(count, value):
    if count < 1:
        return []
    return [value] * count


def fromFoldableImpl(foldr, xs):
    items = []

    def cons(head):
        def _g(tail):
            return (head, tail)

        return _g

    cur = foldr(cons)(None)(xs)
    while cur is not None:
        items.append(cur[0])
        cur = cur[1]
    return items


def length(xs):
    return len(xs)


def unconsImpl(empty, next_fn, xs):
    if not xs:
        return empty(None)
    return next_fn(xs[0])(xs[1:])


def indexImpl(just, nothing, xs, i):
    if i < 0 or i >= len(xs):
        return nothing
    return just(xs[i])


def findMapImpl(nothing, isJust, f, xs):
    for x in xs:
        res = f(x)
        if isJust(res):
            return res
    return nothing


def findIndexImpl(just, nothing, f, xs):
    for i, x in enumerate(xs):
        if f(x):
            return just(i)
    return nothing


def findLastIndexImpl(just, nothing, f, xs):
    for i in range(len(xs) - 1, -1, -1):
        if f(xs[i]):
            return just(i)
    return nothing


def _insertAt(just, nothing, i, a, arr):
    if i < 0 or i > len(arr):
        return nothing
    out = arr.copy()
    out.insert(i, a)
    return just(out)


def _deleteAt(just, nothing, i, arr):
    if i < 0 or i >= len(arr):
        return nothing
    out = arr.copy()
    del out[i]
    return just(out)


def _updateAt(just, nothing, i, a, arr):
    if i < 0 or i >= len(arr):
        return nothing
    out = arr.copy()
    out[i] = a
    return just(out)


def reverse(arr):
    return arr[::-1]


def concat(xss):
    out = []
    for xs in xss:
        out.extend(xs)
    return out


def filterImpl(f, xs):
    return [x for x in xs if f(x)]


def partitionImpl(f, xs):
    yes = []
    no = []
    for x in xs:
        if f(x):
            yes.append(x)
        else:
            no.append(x)
    return {"yes": yes, "no": no}


def scanlImpl(f, b, xs):
    acc = b
    out = []
    for x in xs:
        acc = f(acc)(x)
        out.append(acc)
    return out


def scanrImpl(f, b, xs):
    n = len(xs)
    acc = b
    out = [None] * n
    for i in range(n - 1, -1, -1):
        acc = f(xs[i])(acc)
        out[i] = acc
    return out


def sortByImpl(compare, fromOrdering, xs):
    if len(xs) < 2:
        return xs
    return sorted(xs, key=cmp_to_key(lambda a, b: fromOrdering(compare(a)(b))))


def sliceImpl(s, e, arr):
    return arr[s:e]


def zipWithImpl(f, xs, ys):
    return [f(x)(y) for x, y in zip(xs, ys, strict=False)]


def anyImpl(p, xs):
    for x in xs:
        if p(x):
            return True
    return False


def allImpl(p, xs):
    for x in xs:
        if not p(x):
            return False
    return True


def unsafeIndexImpl(xs, n):
    return xs[n]
