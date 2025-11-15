def top3_words(text):
    words = text.split()
    counter = {}
    for w in words:
        counter[w] = counter.get(w, 0) + 1
    sorted_words = sorted(counter.items(), key=lambda x: x[1], reverse=True)
    return [w for w, _ in sorted_words[:3]]
