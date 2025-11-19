def pig_it(text):

    arr = text.split(" ")
    result_s = ""
    is_first_iteration = True
        
    for i in arr:
        l = list(i)
        new_arr = []

        if len(i) == 1 and not i.isalnum():
            s = i
        
        else:
            for n in range(1, len(l)):
                new_arr.append(l[n])
            
            new_arr.append(l[0])
            new_arr.append('a')
            new_arr.append('y')

            s = "".join(new_arr)

        if is_first_iteration == True:
            result_s += s
            is_first_iteration = False
        else:
            result_s += " " + s

    return result_s
