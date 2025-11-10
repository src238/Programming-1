# arg1 = tempurature to be converted, arg2 = if going to kelvin or converted from kelvin (default=True)
def kelvin(temp, to_kelvin=True):
    if to_kelvin:
        return int(temp+273.3)
    else:
        return int(temp-273.3)

