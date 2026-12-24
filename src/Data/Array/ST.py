# pypurs: raw
from functools import cmp_to_key


def new():
    return []


def peekImpl(just, nothing, i, xs):
    if 0 <= i < len(xs):
        return just(xs[i])
    return nothing


def pokeImpl(i, a, xs):
    if 0 <= i < len(xs):
        xs[i] = a
        return True
    return False


def lengthImpl(xs):
    return len(xs)


def popImpl(just, nothing, xs):
    if xs:
        return just(xs.pop())
    return nothing


def pushImpl(a, xs):
    xs.append(a)
    return len(xs)


def pushAllImpl(items, xs):
    xs.extend(items)
    return len(xs)


def shiftImpl(just, nothing, xs):
    if xs:
        return just(xs.pop(0))
    return nothing


def unshiftAllImpl(items, xs):
    xs[0:0] = items
    return len(xs)


def spliceImpl(i, howMany, bs, xs):
    n = len(xs)
    start = max(n + i, 0) if i < 0 else min(i, n)
    count = max(howMany, 0)
    end = min(start + count, n)
    removed = xs[start:end]
    xs[start:end] = bs
    return removed


def unsafeFreezeImpl(xs):
    return xs


def unsafeThawImpl(xs):
    return xs


def freezeImpl(xs):
    return xs.copy()


def thawImpl(xs):
    return xs.copy()


def cloneImpl(xs):
    return xs.copy()


def sortByImpl(compare, fromOrdering, xs):
    if len(xs) < 2:
        return xs
    xs.sort(key=cmp_to_key(lambda a, b: fromOrdering(compare(a)(b))))
    return xs


def toAssocArrayImpl(xs):
    return [{"value": x, "index": i} for i, x in enumerate(xs)]
