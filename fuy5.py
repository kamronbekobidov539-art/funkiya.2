def clean_list(mylist):
    result = []
    for w in mylist:
        if w and w not in result:
            result.append(w)
    return result
