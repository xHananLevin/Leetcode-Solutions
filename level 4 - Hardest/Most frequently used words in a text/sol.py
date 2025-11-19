def top_3_words(text):

    text = text.lower()

    cleaned_text = ""
    for ch in text:
        if ('a' <= ch <= 'z') or ch == "'":
            cleaned_text += ch
        else:
            cleaned_text += " "

    parts = cleaned_text.split()

    words = {}

    for w in parts:
        valid = False
        for c in w:
            if 'a' <= c <= 'z':
                valid = True
                break
        if valid:
            if w in words:
                words[w] += 1
            else:
                words[w] = 1

    if len(words) == 0:
        return []

    max1_word = None
    max1_count = -1

    max2_word = None
    max2_count = -1

    max3_word = None
    max3_count = -1

    for word, count in words.items():

        if count > max1_count:
            max3_word, max3_count = max2_word, max2_count
            max2_word, max2_count = max1_word, max1_count
            max1_word, max1_count = word, count

        elif count > max2_count:
            max3_word, max3_count = max2_word, max2_count
            max2_word, max2_count = word, count

        elif count > max3_count:
            max3_word, max3_count = word, count

    result = []

    if max1_word is not None:
        result.append(max1_word)
    if max2_word is not None:
        result.append(max2_word)
    if max3_word is not None:
        result.append(max3_word)

    return result
