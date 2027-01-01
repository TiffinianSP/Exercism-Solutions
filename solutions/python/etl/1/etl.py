def transform(legacy_data):
    letter_points = {}
    for points, letters in legacy_data.items():
        for letter in letters:
            lowered_letter = letter.lower()
            letter_points[lowered_letter] = points
    return dict(sorted(letter_points.items()))