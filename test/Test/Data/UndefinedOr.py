# pypurs: raw
class _Undef:
    __slots__ = ()


undefined = _Undef()


def defined(x):
    return x


def eqUndefinedOrImpl(eq):
    def _g1(a):
        def _g2(b):
            if a is undefined and b is undefined:
                return True
            if a is undefined or b is undefined:
                return False
            return eq(a)(b)

        return _g2

    return _g1


def compareUndefinedOrImpl(lt):
    def _g1(eq):
        def _g2(gt):
            def _g3(compare):
                def _g4(a):
                    def _g5(b):
                        if a is undefined and b is undefined:
                            return eq
                        if a is undefined:
                            return lt
                        if b is undefined:
                            return gt
                        return compare(a)(b)

                    return _g5

                return _g4

            return _g3

        return _g2

    return _g1
