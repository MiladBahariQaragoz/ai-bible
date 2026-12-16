def f(xs):
    return [x for x in xs if x & (x - 1) == 0 and x != 0]


def g(s):
    import re
    return re.sub(r"(\d+)([a-z]+)", lambda m: m.group(2) * int(m.group(1)), s)
