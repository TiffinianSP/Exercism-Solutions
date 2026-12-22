"""Functions for encoding and decoding text using the Atbash cipher."""

import string

ALPHABET = string.ascii_lowercase
REVERSED_ALPHABET = ALPHABET[::-1]
TO_DELETE = string.punctuation + " "

TRANS_TABLE = str.maketrans(
    ALPHABET + ALPHABET.upper(),
    REVERSED_ALPHABET * 2,
    TO_DELETE,
)


def encode(plain_text):
    """Encode plain text into 5-character chunks using the Atbash cipher."""
    encoded = plain_text.translate(TRANS_TABLE)
    return " ".join(encoded[index : index + 5] for index in range(0, len(encoded), 5))


def decode(ciphered_text):
    """Decode Atbash-ciphered text back into a continuous string."""
    return ciphered_text.translate(TRANS_TABLE)
