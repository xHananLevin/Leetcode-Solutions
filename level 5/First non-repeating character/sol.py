def first_non_repeating_letter(s):

    x = list(s)

    letters = {}

    for i in x:
        c = i.lower()
        if c in letters:
            letters[c] += 1
        else:
            letters[c] = 1

    for ch in s:
        if letters[ch.lower()] == 1:
            return ch

    return ""
