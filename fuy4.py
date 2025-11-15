def sort_keys_by_value(my_dict):
    items = sorted(my_dict.items(), key=lambda x: x[1])
    return [k for k, v in items]
