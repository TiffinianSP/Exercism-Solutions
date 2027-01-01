verses = {"fly": "I don't know why she swallowed the fly. Perhaps she'll die.", "spider": "It wriggled and jiggled and tickled inside her.", "bird":"How absurd to swallow a bird!" , "cat": "Imagine that, to swallow a cat!", "dog": "What a hog, to swallow a dog!", "goat": "Just opened her throat and swallowed a goat!", "cow": "I don't know how she swallowed a cow!", "horse": "She's dead, of course!"}
verse_animals = ["fly", "spider", "bird", "cat", "dog", "goat", "cow", "horse"]
def recite(start_verse, end_verse):
    animals = verse_animals[start_verse-1:end_verse]
    result = []
    for animal in animals:
        current_verse = f"I know an old lady who swallowed a {animal}.\n{verses[animal]}\n"
        current_animal = animal
        while current_animal not in ("fly", "horse"):
            previous_animal = verse_animals[verse_animals.index(current_animal) - 1]
            if previous_animal == "spider":
                current_verse += f"She swallowed the {current_animal} to catch the {previous_animal} that wriggled and jiggled and tickled inside her.\n"
            else:
                current_verse += f"She swallowed the {current_animal} to catch the {previous_animal}.\n"
            current_animal = previous_animal
        if current_animal == "fly" and animal != "fly":
            current_verse += verses["fly"]
        result.extend(current_verse.rstrip("\n").split("\n"))
        current_verse = ""
        result.append(current_verse)
    if result and result[-1] == "":
        result.pop()
    return result
    