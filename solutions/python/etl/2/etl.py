def transform(legacy_data):
    letter_points = {}
    for points, letters in legacy_data.items():
        for letter in letters:
            letter_points[letter.lower()] = points
    return dict(sorted(letter_points.items()))