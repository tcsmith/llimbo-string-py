""" string utility functions """

def itoa(val: int) -> str:
    """ the classic itoa from C/C++. 
        implemented here as an exercise because natch it can be done via f"{val}"
    """
    base = 10

    sign_str = ""
    if val < 0:
        sign_str = "-"
        val = -val

    digits = []

    quot = int(val / base)
    rem = val % base
    digits.append(rem)
    while quot > 0:
        rem = quot % base
        quot = int(quot / base)
        digits.append(rem)

    digits.reverse()
    str_rep = "".join([str(d) for d in digits])

    return f"{sign_str}{str_rep}"
