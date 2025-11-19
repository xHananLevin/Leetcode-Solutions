def create_phone_number(n):

    
    
    first_3 = ""
    second_3 = ""
    rest = ""

    nl = len(n)
    
    for i in range(3):
        first_3+= str(n[i])
        
    for i in range(3, 6):
        second_3+= str(n[i])
        
    for i in range(nl-4, nl):
        rest+= str(n[i])

    result = f"({first_3}) {second_3}-{rest}"
    
    
    

    return result
