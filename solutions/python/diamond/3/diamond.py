"""Module to show a diamond shape made of letters of the alphabet based on a letter maximum."""
import string
def rows(letter):
    """Function to output the diamond shape, with characters and spaces"""
    list_of_alphabet = list(string.ascii_uppercase)
    len_of_row = (2 * (list_of_alphabet.index(letter))) + 1
    result = []
    current_row = ""
    current_letter = list_of_alphabet[0]
    reverse = False
    spaces_in_between = " "
    spaces_on_side = " "
    dict_of_spaces = {}
    for index, character in enumerate(list_of_alphabet):
        dict_of_spaces[character] = (index * 2) - 1
    for _ in range(len_of_row):
        spaces_in_between = " "
        spaces_on_side = " "
        if current_letter == letter:
            reverse = True
        spaces_in_between *= dict_of_spaces[current_letter]
        if current_letter != "A":
            spaces_on_side *= ((len_of_row - (2 + len(spaces_in_between))) // 2)
            current_row = f"{spaces_on_side}{current_letter}{spaces_in_between}{current_letter}{spaces_on_side}"
        else:
            spaces_on_side *= ((len_of_row - 1 ) // 2)
            current_row = f"{spaces_on_side}{current_letter}{spaces_on_side}"
        result.append(current_row)
            
        if reverse:
            current_letter = list_of_alphabet[list_of_alphabet.index(current_letter) - 1]
        else:
            current_letter = list_of_alphabet[list_of_alphabet.index(current_letter) + 1]
    return result