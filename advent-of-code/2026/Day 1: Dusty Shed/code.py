from math import prod

with open("input") as input_file:
    ids = input_file.read().splitlines()

    counts: dict[int, int] = {}

    for id in ids:
        idInt = int(id)
        if idInt in counts:
            counts[idInt] += 1
        else:
            counts[idInt] = 1

    sorted_counts = dict(sorted(counts.items(), key= lambda x: x[1], reverse=False))


    top_keys = list(sorted_counts.keys())[:3]

    total = prod(top_keys)

    print(f"final value: {total}")
