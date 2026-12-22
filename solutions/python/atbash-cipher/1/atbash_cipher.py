import string 
alphabet = string.ascii_lowercase
reversed = alphabet[::-1]
to_delete = string.punctuation + " "
trans_table = str.maketrans(alphabet + alphabet.upper(), reversed * 2, to_delete)
def encode(plain_text):
    encoded = plain_text.translate(trans_table)
    return " ".join(encoded[i:i+5] for i in range(0, len(encoded), 5))


def decode(ciphered_text):
    return ciphered_text.translate(trans_table)
