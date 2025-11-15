def ombor_info(ombor):
    total = 0
    for item in ombor:
        total += item["miqdor"]
    sorted_items = sorted(ombor, key=lambda x: x["miqdor"])
    eng_kam = [i["mahsulot"] for i in sorted_items[:3]]
    return total, eng_kam
