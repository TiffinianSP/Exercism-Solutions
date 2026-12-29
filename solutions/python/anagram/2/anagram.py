from collections import Counter
def find_anagrams(word, candidates):
    word = word.lower()
    letter_counts_in_word = Counter(word)
    anagrams = []
    og_candidate = ""
    for candidate in candidates:
        og_candidate = candidate
        candidate_lowered = candidate.lower()
        letter_counts_in_candidate = Counter(candidate_lowered)
        if letter_counts_in_candidate == letter_counts_in_word and word != candidate_lowered:
            anagrams.append(og_candidate)
    return anagrams
            