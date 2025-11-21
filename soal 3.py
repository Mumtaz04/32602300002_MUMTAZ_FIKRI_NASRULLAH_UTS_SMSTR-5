def triangle(x, a, b, c):
    if x <= a or x >= c:
        return 0
    elif x == b:
        return 1
    elif x < b:
        return (x - a) / (b - a)
    else:
        return (c - x) / (c - b)


def fuzzy_tip(food, service):

    # FUZZIFIKASI
    food_bad = triangle(food, 0, 0, 5)
    food_good = triangle(food, 5, 10, 10)

    service_poor = triangle(service, 0, 0, 5)
    service_excellent = triangle(service, 5, 10, 10)

    # RULE 1: Poor OR Bad → Low
    tip_low = max(service_poor, food_bad)

    # RULE 2: Excellent AND Good → High
    tip_high = min(service_excellent, food_good)

    # DEFUZZIFIKASI (centroid sederhana)
    result = (tip_low * 4 + tip_high * 16)
    return result


print("Tip =", fuzzy_tip(7, 3), "%")