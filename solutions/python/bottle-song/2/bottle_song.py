numbers = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
def bottle_phrase(count):
    noun = "bottles" if count != 1 else "bottle"
    return f"{numbers[count]} green {noun} hanging on the wall"
def recite(start, take=1):
    result = []
    for count in range(start, start-take, -1):
        if result:
            result.append("")
        current_line = f"{bottle_phrase(count).capitalize()},"
        next_line = f"There'll be {bottle_phrase(count-1)}."
        result.extend((current_line, current_line, "And if one green bottle should accidentally fall,", next_line))
    return result