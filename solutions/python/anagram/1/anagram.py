from collections import Counter
def find_anagrams(word, candidates):
    word = word.lower()
    letter_counts_in_word = Counter(word)
    anagrams = []
    og_candidate = ""
    for candidate in candidates:
        og_candidate = candidate
        candidate = candidate.lower()
        letter_counts_in_candidate = Counter(candidate)
        if letter_counts_in_candidate == letter_counts_in_word and word != candidate:
            anagrams.append(og_candidate)
    return anagrams
            