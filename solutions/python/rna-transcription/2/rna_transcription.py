"""Module to find out the transcribed RNA strand"""
dict_of_proteins = {"G": "C", "C": "G", "T": "A", "A": "U"}
def to_rna(dna_strand):
    """Function to find out the transcribed RNA strand"""
    altered_strand = ""
    for char in dna_strand:
        altered_strand += dict_of_proteins.get(char)
    return altered_strand