import math

base16letters = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C', 'D', 'E', 'F']

def rgb(r, g, b):

    if r > 255:
        r = 255
    if g > 255:
        g = 255
    if b > 255:
        b = 255

    if r < 0:
        r = 0
    if g < 0:
        g = 0
    if b < 0:
        b = 0

    counter_all = []

    ##r
    dozens_r = int(r / 16)
    oneness_r = r % 16
    ##g
    dozens_g = int(g / 16)
    oneness_g = g % 16
    ##b
    dozens_b = int(b / 16)
    oneness_b = b % 16


    counter_all.append(base16letters[dozens_r])
    counter_all.append(base16letters[oneness_r])

    counter_all.append(base16letters[dozens_g])
    counter_all.append(base16letters[oneness_g])

    counter_all.append(base16letters[dozens_b])
    counter_all.append(base16letters[oneness_b])

    result = "".join(counter_all)

    return result
